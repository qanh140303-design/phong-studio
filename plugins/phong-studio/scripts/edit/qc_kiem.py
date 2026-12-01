#!/usr/bin/env python3
"""House QC with the vendored qc-skill (02/12/2026): one read-only run against the house numbers.

Builds one qc-skill request from skills/kiem-duyet/references/qc-rules.json ('chung' + the platform, + 'kol' with
--kol), runs `python -m qc_skill.cli` from skills/qc-skill/src, and prints one line per check that is not PASS.
It checks what qa-tu-dong.sh doesn't: frozen picture, long silences, text contrast at the hook/CTA/caption boxes
you name, captions vs the Scribe words (early captions), caption length and duration; plus loudness and true peak.

Usage:
  python -X utf8 qc_kiem.py <video.mp4> <tiktok|facebook|instagram|threads|youtube-shorts> [--kol]
         [--captions <captions.html|.srt|.vtt|.ass>] [--stt <scribe.json>] [--vung ROLE@T=X,Y,W,H ...] [--json OUT]
  --captions  a HyperFrames captions composition (cap divs with data-start/data-duration, e.g. hf-tiktok/compositions/
              captions.html) or a subtitle file; needed for every caption check
  --stt       a word-timed Scribe JSON of the same final video (KOL: <RUN>/qa/final-stt.json); with --captions it
              checks that no caption leads its words by more than the house limit
  --vung      a text box to measure (role hook|cta|caption|term, time in s, box in px on 1080x1920), repeatable:
              contrast (WCAG) and ink height from qc-skill, and our own check that the box sits in the platform's area
  --json      also write qc-skill's full response there
Exit 0 = no FAIL (WARN lines may remain), 1 = a FAIL, 2 = bad usage or qc-skill could not run.
Writes nothing next to the video: the caption conversion goes to a temp folder that is removed, and the cache is off.
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[2]
QC_SRC = PLUGIN / "skills" / "qc-skill" / "src"
RULES = PLUGIN / "skills" / "kiem-duyet" / "references" / "qc-rules.json"
PLATFORMS = ("tiktok", "facebook", "instagram", "threads", "youtube-shorts")
ROLES = ("hook", "cta", "caption", "term")


def strip_notes(x):
    if isinstance(x, dict):
        return {k: strip_notes(v) for k, v in x.items() if not k.startswith("_")}
    if isinstance(x, list):
        return [strip_notes(v) for v in x]
    return x


def merge(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def srt_time(t):
    ms = int(round(max(t, 0) * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def html_to_srt(src, dst):
    """HyperFrames caption divs (data-start + data-duration, composition time) -> SRT. Returns the cue count."""
    text = Path(src).read_text(encoding="utf-8")
    cues = []
    for m in re.finditer(r'<div\b[^>]*\bdata-start="([\d.]+)"[^>]*\bdata-duration="([\d.]+)"[^>]*>(.*?)</div>', text, re.S):
        words = html.unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip()
        if words:
            a = float(m.group(1))
            cues.append((a, a + float(m.group(2)), words))
    Path(dst).write_text("".join(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{w}\n\n" for i, (a, b, w) in enumerate(cues, 1)),
                         encoding="utf-8")
    return len(cues)


def parse_box(spec):
    m = re.fullmatch(r"(hook|cta|caption|term)@([\d.]+)=(\d+),(\d+),(\d+),(\d+)", spec.strip())
    if not m:
        raise ValueError(f"--vung {spec!r}: want ROLE@T=X,Y,W,H with ROLE one of {', '.join(ROLES)}")
    return {"t": float(m.group(2)), "box": [int(m.group(i)) for i in range(3, 7)], "role": m.group(1)}


def inside(box, rect):
    x, y, w, h = box
    return x >= rect[0] and y >= rect[1] and x + w <= rect[2] and y + h <= rect[3]


def short(ev):
    s = json.dumps(ev, ensure_ascii=False, separators=(",", ":"))
    return s if len(s) <= 300 else s[:297] + "..."


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("video")
    ap.add_argument("platform", choices=PLATFORMS)
    ap.add_argument("--kol", action="store_true")
    ap.add_argument("--captions")
    ap.add_argument("--stt")
    ap.add_argument("--vung", action="append", default=[])
    ap.add_argument("--json", dest="json_out")
    a = ap.parse_args()
    if not os.path.isfile(a.video):
        sys.exit(f"no video: {a.video}")

    raw = json.loads(RULES.read_text(encoding="utf-8"))
    r = merge(raw["chung"], raw["nen_tang"][a.platform])
    if a.kol:
        r = merge(r, raw.get("kol", {}).get(a.platform, {}))
    r = strip_notes(r)
    areas = r.pop("vung_chu", {})
    params = r.pop("tham_so", {})
    try:
        regions = [parse_box(s) for s in a.vung]
    except ValueError as e:
        print(e); return 2

    fails = 0
    for g in regions:  # our own check: the box sits inside the platform's area for its role
        if not any(inside(g["box"], rect) for rect in areas.get(g["role"], [])):
            print(f"FAIL  house.text_area: {g['role']} box {g['box']} at {g['t']} s is outside {areas.get(g['role'])} ({a.platform})")
            fails += 1

    with tempfile.TemporaryDirectory(prefix="qc-kiem-") as tmp:
        delivery = {"require_video": True, "require_audio": True, "video": dict(r["video"]), "audio": r["audio"]}
        if regions:
            delivery["video"]["text_regions"] = regions
        req = {"operation": "check", "kind": "delivery", "input": os.path.abspath(a.video),
               "parameters": params, "rules": {"delivery": delivery}}
        sub = None
        if a.captions:
            sub = a.captions
            if a.captions.lower().endswith((".html", ".htm")):
                sub = os.path.join(tmp, "captions.srt")
                if html_to_srt(a.captions, sub) == 0:
                    print(f"no caption divs with data-start/data-duration in {a.captions}"); return 2
            req["subtitle"] = os.path.abspath(sub)
            st = dict(r["subtitle"])
            if a.stt:
                st["transcript"] = os.path.abspath(a.stt)
            else:
                st.pop("max_cue_lead_sec", None)  # needs the word timings
            delivery["subtitle"] = st
        env = dict(os.environ, PYTHONPATH=str(QC_SRC))
        p = subprocess.run([sys.executable, "-m", "qc_skill.cli", "run", "-", "--json", "--no-cache", "--workspace", tmp],
                           input=json.dumps(req), capture_output=True, text=True, encoding="utf-8", env=env, cwd=tmp)
    try:
        res = json.loads(p.stdout)
    except ValueError:
        print(f"qc-skill gave no JSON (exit {p.returncode}): {(p.stderr or p.stdout)[:500]}"); return 2
    if a.json_out:
        Path(a.json_out).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    if res.get("status") != "completed":
        print(f"qc-skill failed: {short(res.get('error'))}"); return 2

    rep = res["report"]
    for c in rep["checks"]:
        if c["status"] != "PASS":
            print(f"{c['status']:5} {c['check_id']}: {short(c.get('evidence', {}))}")
            fails += c["status"] == "FAIL"
    for f in rep.get("findings", []):
        if f.get("severity", "").upper() in ("FAIL", "ERROR") or f.get("status") == "FAIL":
            print(f"      {f.get('code')}: {f.get('message', '')[:200]}")
    for m in rep["measurements"]:  # facts worth a line even on PASS
        if m["id"] in ("audio.integrated_loudness_lufs", "audio.true_peak_dbfs"):
            print(f"INFO  {m['id']} = {m['value']} {m.get('unit', '')}".rstrip())
        elif m["id"] == "video.text_regions":  # compare a warning card's height with the captions' (Art. 19.2)
            for g in m.get("value") or []:
                if g.get("measured"):
                    print(f"INFO  text {g['role']} @{g['t']} s: contrast {g['contrast_ratio']:.1f}:1, "
                          f"ink height {g['text_height_px_at_1080']:.0f} px")
                else:
                    print(f"INFO  text {g.get('role')} @{g.get('t')} s: not measured ({g.get('reason')})")
    n = sum(1 for c in rep["checks"] if c["status"] == "PASS")
    overall = "FAIL" if fails else rep["overall_status"]
    print(f"RESULT {overall}  {n}/{len(rep['checks'])} qc checks PASS  {a.video}  [{a.platform}{' kol' if a.kol else ''}]"
          f"  (qc-skill {res.get('skill', {}).get('version', '?')})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
