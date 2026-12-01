"""Bake a clock into a KOL run's flow/scene.mp4 (after tho.py + dung_food.py, before kol.py nhanh). Owner 01/12/2026.
  vlog   : small wall-clock HH:MM:SS ticking each second at the lower right (above the TikTok rail's reach), jumping per scene (kb["dong_ho"][i][0])
  bamgio : large stopwatch mm:ss at the top: 00:00 until she says the start word, real time until the lid word, fast-forward to
           the end of that scene, real time in the next one, stops on the stop word at the product's steep time.
           The anchors come from san-pham.json "bam_gio" (example, miến gà: start "bấm" in scene 1, lid "nắp" in scene 3,
           stop "xong" in scene 4, 330 s = 05:30 for a 4-5 min steep + opening and pouring); kich-ban.json "bam_gio_moc" overrides.
usage: python -X utf8 dong_ho.py <run> <vlog|bamgio> <speed factor used in tho.py>
Font: .phong/config.json "font_dong_ho", else a system monospace font (Consolas bold on Windows)."""
import json, os, shutil, subprocess, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402
rd, mode, F = os.path.abspath(sys.argv[1]), sys.argv[2], float(sys.argv[3])
kb = json.load(open(os.path.join(rd, "kich-ban.json"), encoding="utf-8"))
scene = os.path.join(rd, "flow", "scene.mp4")
src = os.path.join(rd, "flow", "scene-truoc-dong-ho.mp4")
shutil.copy(scene, src)
font = os.path.join(rd, "flow", "dong-ho.ttf")
shutil.copy(PP.font_dong_ho(), font)
BG = {"bat": [1, "bấm"], "nap": [3, "nắp"], "dung": [4, "xong"], "giay": 330}  # example values (miến gà); see the docstring
if mode == "bamgio":
    BG.update(PP.san_pham(PP.san_pham_slug(kb)).get("bam_gio") or {})
    BG.update(kb.get("bam_gio_moc") or {})

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def norm(s):
    return unicodedata.normalize("NFC", s.lower()).strip(" .,!?…")

n = len(kb["canh"])
starts, words, off = [], [], 0.0
for i in range(1, n + 1):
    starts.append(off)
    d = json.load(open(os.path.join(rd, "qa", "tho", f"stt-{i}.json"), encoding="utf-8"))
    for w in d.get("words", []):
        if w.get("type") == "word" and w.get("text", "").strip():
            words.append((i, norm(w["text"]), off + w["start"] / F, off + w["end"] / F))
    off += dur(os.path.join(rd, "flow", "clips", f"canh-{i}.mp4")) / F
TOT = dur(src)
starts.append(TOT)

def at(i, word, end=False):
    h = [w for w in words if w[0] == i and w[1] == word]
    return (h[0][3] if end else h[0][2]) if h else None

segs = []  # (t0, t1, text)
if mode == "vlog":
    for i in range(n):
        hh, mm, ss = map(int, kb["dong_ho"][i][0].split(":"))
        base = hh * 3600 + mm * 60 + ss
        t = starts[i]
        while t < starts[i + 1] - 1e-3:
            v = (base + int(t - starts[i])) % 86400
            t1 = min(starts[i] + int(t - starts[i]) + 1, starts[i + 1])
            segs.append((t, t1, f"{v // 3600:02d}\\:{v % 3600 // 60:02d}\\:{v % 60:02d}"))
            t = t1
    style = "fontsize=30:fontcolor=white@0.92:shadowcolor=black@0.7:shadowx=2:shadowy=2:x=600-tw:y=968"
else:
    (cg, wg), (cl, wl), (cs, wst), TOP = BG["bat"], BG["nap"], BG["dung"], float(BG["giay"])
    t_go = at(cg, wg) or starts[cg - 1] + 0.5
    t_lid = at(cl, wl, True) or starts[cl - 1] + 2.0
    t_stop = at(cs, wst) or starts[cs - 1] + 0.3
    S4 = starts[cs - 1]  # the stop scene starts in real time
    v_s4 = TOP - (t_stop - S4)  # value at the start of the stop scene so that it stops near TOP seconds

    def val(t):
        if t < t_go:
            return 0.0
        if t < t_lid:
            return t - t_go
        if t < S4:
            a = t_lid - t_go
            return a + (v_s4 - a) * (t - t_lid) / max(0.01, S4 - t_lid)
        return min(v_s4 + (t - S4), TOP) if t < t_stop else val_stop

    val_stop = v_s4 + (t_stop - S4)
    t, step = 0.0, 0.1
    while t < TOT - 1e-3:
        t1 = min(t + step, TOT)
        v = int(val(t))
        txt = f"{v // 60:02d}\\:{v % 60:02d}"
        if segs and segs[-1][2] == txt:
            segs[-1] = (segs[-1][0], t1, txt)
        else:
            segs.append((t, t1, txt))
        t = t1
    style = ("fontsize=72:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=18:x=(w-tw)/2:y=205")
f = ",".join(f"drawtext=fontfile=dong-ho.ttf:text='{x}':{style}:enable='between(t,{a:.3f},{b - 0.001:.3f})'" for a, b, x in segs)
script = os.path.join(rd, "flow", "dong-ho-filter.txt")
open(script, "w", encoding="utf-8").write(f"[0:v]{f}[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "scene-truoc-dong-ho.mp4", "-/filter_complex", "dong-ho-filter.txt", "-map", "[v]", "-map", "0:a",
                "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", "scene.mp4"],
               check=True, cwd=os.path.join(rd, "flow"))
print(mode, len(segs), "đoạn chữ ·", segs[0][2], "→", segs[-1][2], f"· {TOT:.2f} s")
