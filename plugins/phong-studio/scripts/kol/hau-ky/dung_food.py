"""Food-reviewer pass on a KOL run's sped, joined scene (flow/scene.mp4 from tho.py with HE_SO):
warm appetising grade, real-food B-roll cut in under her voice at the matching words, soft ASMR SFX.
Keeps the tho.py scene as flow/scene-tho.mp4 and writes the new flow/scene.mp4 (kol.py nhanh then adds captions + music).
usage: python -X utf8 dung_food.py <run dir> <speed factor used in tho.py>

The cutaway library and its word-anchored cuts belong to the product: san-pham/<slug>/san-pham.json "kho_xen"
(slug = kich-ban.json "san_pham_slug"). Library folder: kho_xen.thu_muc (default san-pham/<slug>/kho-xen), with
flow/clips/ (real clips), ref-that/ (real stills) and sfx/. kich-ban.json "kho_xen" (a workspace path) overrides the folder.
kho_xen.cat (cuts, in order; BROLL=name,name picks them, default kho_xen.broll_mac_dinh):
  {"ten": "rot", "canh": 3, "tu": "nước",          anchor word in that scene (t = its start); no "tu" = the scene start
   "kieu": "clip|still", "file": "flow/clips/that-1.mp4" (library-relative), "src": 0.3 (clip in-point) | "zoom": [1.0, 1.12]
   "bat_dau": -0.1,                                 start = t + bat_dau
   end: "dai": 1.9 (t + dai) | "het_canh": 0.1 (last word of the scene + x) | "den_tu": ["này", "rồi"] + "den_tai": 0.2
        (end of the first word found + den_tai; not found = t + dai + den_tai); "toi_thieu": 1.1 (at least t + x);
        "toi_da_het_canh": 0.15 (at most the last word of the scene + x)
   "ca_canh": true + "doan": [{"kieu", "file", "src", "phan": [0, 0.55], "som": 0.06}]   cover the whole scene in parts
   "sfx": [{"file": "rot-nuoc-soi.mp3", "tai": -0.1, "tai_phan": 0, "g": 0.4, "dai": 1.8, "dai_phan": 0}],
   "luon": true                                     always on, whatever BROLL says}
kho_xen.delogo overrides the Flow-mark removal on cutaway clips: a method name for xoa_wm.py (auto|unblend|inpaint|delogo|tat),
or an ffmpeg filter string (e.g. the old "delogo=x=570:y=1128:w=62:h=64,...") applied in the graph after scale=720:1280 as before.
Env XOA_WM forces the method too. kho_xen.grade overrides the colour grade."""
import hashlib, json, os, re, shutil, subprocess, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402
from xoa_wm import xoa  # noqa: E402  Flow-mark removal per clip at native size
rd = os.path.abspath(sys.argv[1]); F = float(sys.argv[2])
XOA = os.environ.get("XOA_WM") or "auto"
WM = ""  # an ffmpeg filter here (kho_xen.delogo) replaces xoa_wm.py with the old in-graph filter
GRADE = "eq=contrast=1.07:saturation=1.16:gamma=0.98,colorbalance=rs=0.03:gs=0.01:bs=-0.04:rm=0.02:bm=-0.03,unsharp=5:5:0.55"
scene, keep = os.path.join(rd, "flow", "scene.mp4"), os.path.join(rd, "flow", "scene-tho.mp4")
_kb = json.load(open(os.path.join(rd, "kich-ban.json"), encoding="utf-8"))
_slug = PP.san_pham_slug(_kb)
_sp = PP.san_pham(_slug)
KX = _sp.get("kho_xen") or {}
GRADE = KX.get("grade", GRADE)
if KX.get("delogo") and not os.environ.get("XOA_WM"):  # forced Flow-mark method: a filter string keeps the old in-graph delogo, a name picks the xoa_wm method
    WM, XOA = (KX["delogo"], XOA) if "=" in KX["delogo"] else ("", KX["delogo"])
ANIM = PP.R(_kb["kho_xen"]) if _kb.get("kho_xen") else (PP.kho_xen(_slug, _sp) if _slug else "")
CL, REF, SFX = os.path.join(ANIM, "flow", "clips"), os.path.join(ANIM, "ref-that"), os.path.join(ANIM, "sfx")
shutil.copy(os.path.join(rd, "out", f"{_kb.get('nhan_giao', 'kol')} - tho.mp4"), keep)  # always start from tho.py's latest raw cut

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def norm(s):
    return unicodedata.normalize("NFC", s.lower()).strip(" .,!?…")

# word times on the joined scene: clip-local Scribe times / F + offset of that clip
off, words = 0.0, []
NC = len(_kb["canh"])
starts = []
for i in range(1, NC + 1):
    starts.append(off)
    d = json.load(open(os.path.join(rd, "qa", "tho", f"stt-{i}.json"), encoding="utf-8"))
    for w in d.get("words", []):
        if w.get("type") == "word" and w.get("text", "").strip():
            words.append((i, norm(w["text"]), off + w["start"] / F, off + w["end"] / F))
    off += dur(os.path.join(rd, "flow", "clips", f"canh-{i}.mp4")) / F
TOT = dur(keep)

def at(scene_no, word, which="start", nth=0):
    hits = [w for w in words if w[0] == scene_no and w[1] == word]
    if not hits:
        return None
    return hits[nth][2] if which == "start" else hits[nth][3]

def scene_end(i):
    return max(w[3] for w in words if w[0] == i)

ON = set(os.environ.get("BROLL", KX.get("broll_mac_dinh", "")).split(","))  # which cutaways to use (owner 01/12: fewer cuts -> BROLL=rot,cho)
broll, cues = [], []  # broll: (kind, path, src start or zoom, t0, t1); cues: (sfx, t0, gain, len)


def _lib(f):
    return f if os.path.isabs(f) else os.path.join(ANIM, f)


def _seg(d, a, b):
    if d.get("kieu") == "still":
        broll.append(("still", _lib(d["file"]), tuple(d.get("zoom", (1.0, 1.0))), a, b))
    elif d.get("kieu") == "clip":
        broll.append(("clip", _lib(d["file"]), d.get("src", 0.3), a, b))


for x in KX.get("cat", []):  # the product's word-anchored cutaways (see the docstring); order = overlay order
    if not (x.get("luon") or x.get("ten") in ON):
        continue
    n = x["canh"]
    if x.get("ca_canh"):  # cover the whole scene (e.g. hide a drifted face): parts by fraction of the scene
        a3, b3 = starts[n - 1], (starts[n] if len(starts) > n else TOT)
        for d in x.get("doan", []):
            p0, p1 = d.get("phan", (0, 1))
            _seg(d, a3 + (b3 - a3) * p0 - d.get("som", 0.0), a3 + (b3 - a3) * p1)
        for s in x.get("sfx", []):
            ln = (b3 - a3) * s["dai_phan"] if s.get("dai_phan") else s.get("dai", 1.0)
            cues.append((s["file"], a3 + (b3 - a3) * s.get("tai_phan", 0.0) + s.get("tai", 0.0), s.get("g", 0.35), ln))
        continue
    t = at(n, norm(x["tu"])) if x.get("tu") else starts[n - 1]
    if t is None:
        continue
    a = t + x.get("bat_dau", 0.0)
    if x.get("het_canh") is not None:
        b = scene_end(n) + x["het_canh"]
    elif x.get("den_tu"):
        t1 = next((v for v in (at(n, norm(w), "end") for w in x["den_tu"]) if v), None)
        b = (t1 if t1 is not None else t + x.get("dai", 1.5)) + x.get("den_tai", 0.0)
    else:
        b = t + x.get("dai", 1.5)
    if x.get("toi_thieu") is not None:
        b = max(b, t + x["toi_thieu"])
    if x.get("toi_da_het_canh") is not None:
        b = min(b, scene_end(n) + x["toi_da_het_canh"])
    _seg(x, a, b)
    for s in x.get("sfx", []):
        cues.append((s["file"], t + s.get("tai", 0.0), s.get("g", 0.35), s.get("dai", 1.0)))

ROOT = PP.workspace()
for x in _kb.get("xen", []):  # any cutaway clip: {"file" (workspace path), "canh", "tu" (anchor word, else scene start), "tai", "dai" or "den_tu"+"den_tai", "src"}
    a0 = at(x["canh"], x["tu"]) if x.get("tu") else None
    a = (a0 if a0 is not None else starts[x["canh"] - 1]) + x.get("tai", 0.0)
    b0 = at(x["canh"], x["den_tu"]) if x.get("den_tu") else None
    b = b0 + x.get("den_tai", 0.0) if b0 is not None else a + x.get("dai", 1.5)
    if x.get("den_canh"):  # run to the end of this scene, so the story never cuts back to an earlier state (01/12: lid peeled, then closed again)
        b = (starts[x["canh"]] if x["canh"] < len(starts) else TOT) + x.get("den_tai", 0.0)
    src_file = x.get("file") or x.get("anh")  # "anh": a still image (no zoom), e.g. a clean frame of the same clip
    if not os.path.exists(os.path.join(ROOT, src_file)):
        print("!! thiếu cảnh xen", src_file); continue
    if b > a + 0.2:
        if x.get("anh"):
            broll.append(("still", os.path.join(ROOT, src_file), tuple(x.get("zoom", (1.0, 1.0))), max(0.0, a), min(b, TOT)))  # library stills: "zoom": [1.0, 1.08]
        else:
            broll.append(("clip", os.path.join(ROOT, src_file), x.get("src", 0.3), max(0.0, a), min(b, TOT)))
THEM = PP.R(_kb.get("sfx_them_dir") or f"kol/{_kb['nhan_vat']}/sfx-them")  # the character's extra action sounds
for x in _kb.get("sfx_them", []):  # extra action sounds: {"file", "canh", "tai" (s after the scene starts), "g", "dai"}
    w0 = at(x["canh"], x["tu"]) if x.get("tu") else None  # optional anchor word ("tu"): the sound sits on that word
    cues.append((os.path.join(THEM, x["file"]), (w0 if w0 is not None else starts[x["canh"] - 1]) + x.get("tai", 0.0), x.get("g", 0.4), x.get("dai", 1.0)))
ins = ["-i", keep]
f = [f"[0:v]scale=720:1280,{GRADE},fps=24,setsar=1[base]"]
cur = "base"
for k, (kind, path, p, a, b) in enumerate(broll, 1):
    ln = b - a
    if kind == "clip":
        if not WM:  # clean copy at native size in flow/sach/ (cached), then cut from it as before
            tag = hashlib.md5(os.path.abspath(path).encode("utf-8")).hexdigest()[:6]
            path = xoa(path, os.path.join(rd, "flow", "sach", f"xen-{os.path.splitext(os.path.basename(path))[0]}-{tag}.mp4"), XOA)
        ins += ["-ss", f"{p:.2f}", "-t", f"{ln:.3f}", "-i", path]
        f.append(f"[{k}:v]scale=720:1280,{WM + ',' if WM else ''}{GRADE},fps=24,setsar=1,setpts=PTS-STARTPTS+{a:.3f}/TB[b{k}]")
    else:
        z0, z1 = p; n = max(2, int(round(ln * 24)))
        ins += ["-loop", "1", "-t", f"{ln:.3f}", "-i", path]
        f.append(f"[{k}:v]scale=1440:2560,zoompan=z='{z0}+({z1}-{z0})*on/{n - 1}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=720x1280:fps=24,"
                 f"{GRADE},setsar=1,setpts=PTS-STARTPTS+{a:.3f}/TB[b{k}]")
    f.append(f"[{cur}][b{k}]overlay=eof_action=pass:enable='between(t,{a:.3f},{b:.3f})'[o{k}]")
    cur = f"o{k}"
k = len(broll) + 1
mix = ["[v0a]"]
f.append("[0:a]aresample=48000,aformat=channel_layouts=mono[v0a]")
for j, (name, a, g, ln) in enumerate(cues):
    ins += ["-i", name if os.path.isabs(name) else os.path.join(SFX, name)]
    f.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=mono,atrim=0:{ln:.3f},afade=t=out:st={max(0, ln - 0.25):.3f}:d=0.25,volume={g},adelay={int(max(0, a) * 1000)}[s{j}]")
    mix.append(f"[s{j}]"); k += 1
f.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{TOT:.3f}[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(f), "-map", f"[{cur}]", "-map", "[a]", "-t", f"{TOT:.3f}",
                "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", scene], check=True)
print(f"scene {TOT:.2f} s · B-roll:", [(os.path.basename(x[1]), round(x[3], 2), round(x[4], 2)) for x in broll], "· sfx:", [(c[0], round(c[1], 2)) for c in cues])
