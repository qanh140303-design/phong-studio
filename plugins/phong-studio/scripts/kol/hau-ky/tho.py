"""Raw cut of one KOL run: speed each Flow clip to the target pace (picture + voice), join, write out/<label> - tho.mp4.
usage: python -X utf8 tho.py <run dir> [target syllables/s, default 4.45]"""
import json, os, re, subprocess, sys, unicodedata
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kol import stt  # ElevenLabs Scribe, key from ~/.elevenlabs-key (never printed)
from xoa_wm import xoa  # Flow-mark removal per clip at native size (env XOA_WM forces a method)

rd = os.path.abspath(sys.argv[1])
target = float(sys.argv[2]) if len(sys.argv) > 2 else 4.45
kb = json.load(open(os.path.join(rd, "kich-ban.json"), encoding="utf-8"))
qa = os.path.join(rd, "qa", "tho"); os.makedirs(qa, exist_ok=True)
out = os.path.join(rd, "out"); os.makedirs(out, exist_ok=True)


def syl(s):
    s = unicodedata.normalize("NFC", s.lower())
    return re.findall(r"[0-9a-zà-ỹđ]+", s)


facs, rep = [], []
for i, c in enumerate(kb["canh"], 1):
    clip = os.path.join(rd, "flow", "clips", f"canh-{i}.mp4")
    wav = os.path.join(qa, f"canh-{i}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    d = stt(wav, os.path.join(qa, f"stt-{i}.json"))
    w = [x for x in d.get("words", []) if x.get("type") == "word" and x.get("text", "").strip()]
    heard = syl(" ".join(x["text"] for x in w))
    want = syl(c["noi"])
    miss = list((Counter(want) - Counter(heard)).elements())
    t = (w[-1]["end"] - w[0]["start"]) if w else 0
    rate = len(heard) / t if t else 0
    f = float(os.environ["HE_SO"]) if os.environ.get("HE_SO") else (min(1.3, max(1.0, target / rate)) if rate else 1.2)  # HE_SO: fixed speed (owner 01/12: x1.3)
    facs.append(f)
    rep.append(f"cảnh {i}: {len(heard)} tiếng / {t:.2f} s = {rate:.2f} tiếng/s → x{f:.2f} | nghe: {' '.join(x['text'] for x in w)} | thiếu: {' '.join(miss) or '-'}")
    print(rep[-1], flush=True)

ins, fl = [], []
for i, f in enumerate(facs):
    # owner 28/11/2026: remove Flow's visible sparkle + "AI" pill (the owner turns on the platform AI label; SynthID stays).
    # 02/12: xoa_wm.py inverts the mark's blend at the clip's own size (no blur); clean copies go to flow/sach/.
    ins += ["-i", xoa(os.path.join(rd, "flow", "clips", f"canh-{i + 1}.mp4"), os.path.join(rd, "flow", "sach", f"canh-{i + 1}.mp4"),
                      os.environ.get("XOA_WM") or "auto")]
    fl.append(f"[{i}:v]scale=720:1280,setpts=PTS/{f:.4f},fps=24,setsar=1[v{i}];[{i}:a]atempo={f:.4f},aresample=48000,aformat=channel_layouts=mono[a{i}]")
n = len(facs)
fl.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
name = os.path.join(out, f"{kb.get('nhan_giao', 'kol')} - tho.mp4")
scene = os.path.join(rd, "flow", "scene.mp4")  # the sped-up joined footage is what kol.py edits from
subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16",
                "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", scene], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", scene, "-c", "copy", "-movflags", "+faststart", name], check=True)
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", name], capture_output=True, text=True).stdout.strip()
open(os.path.join(qa, "bao-cao.txt"), "w", encoding="utf-8").write("\n".join(rep) + f"\n{name} · {float(dur):.1f} s\n")
print(name, f"{float(dur):.1f} s", f"{os.path.getsize(name) / 1e6:.1f} MB")
