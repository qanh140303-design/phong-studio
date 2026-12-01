"""Split-screen duet (trend "một 9 một 10"): nam.mp4 left, nu.mp4 right, each a full-height centre strip of its 9:16 clip,
1080x1920, Flow watermark removed, Flow audio muted (owner adds the trending sound in the TikTok app), silent AAC track kept.
usage: python ghep_trend.py <run> [x_nam] [x_nu] [start] [len] [kieu]
  x_nam/x_nu: face centre as a fraction of the clip width (default 0.5)
  kieu: dai (full-height strips, default) | hop (two 540x960 halves letterboxed like the sample)"""
import os, subprocess, sys
from xoa_wm import xoa  # Flow-mark removal at native size, before the strips are scaled (env XOA_WM forces a method)
R = sys.argv[1]
xn = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
xu = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
ln = float(sys.argv[5]) if len(sys.argv) > 5 else 8.0
kieu = sys.argv[6] if len(sys.argv) > 6 else "dai"
C = os.path.join(R, "flow", "clips")
SACH = {k: xoa(os.path.join(C, f"{k}.mp4"), os.path.join(R, "flow", "sach", f"{k}.mp4"), os.environ.get("XOA_WM") or "auto") for k in ("nam", "nu")}
GRADE = "eq=contrast=1.04:saturation=1.05,unsharp=5:5:0.45"

def strip(i, xc):
    if kieu == "hop":
        return f"[{i}:v]scale=720:1280,scale=540:960:flags=lanczos,{GRADE},fps=30,setsar=1[s{i}]"
    x = int(max(0, min(540, 1080 * xc - 270)))
    return f"[{i}:v]scale=720:1280,scale=1080:1920:flags=lanczos,crop=540:1920:{x}:0,{GRADE},fps=30,setsar=1[s{i}]"

f = [strip(0, xn), strip(1, xu), "[s0][s1]hstack=inputs=2[h]"]
f.append("[h]pad=1080:1920:0:480:black[v]" if kieu == "hop" else "[h]null[v]")
os.makedirs(os.path.join(R, "out"), exist_ok=True)
o = os.path.join(R, "out", f"trend {kieu}{' nhac' if os.environ.get('NHAC') else ''}.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y",
                "-ss", f"{t0}", "-t", f"{ln}", "-i", SACH["nam"],
                "-ss", f"{t0}", "-t", f"{ln}", "-i", SACH["nu"],
                *(["-ss", os.environ.get("NHAC_TU", "0"), "-t", f"{ln}", "-i", os.environ["NHAC"]] if os.environ.get("NHAC")
                  else ["-f", "lavfi", "-t", f"{ln}", "-i", "anullsrc=r=48000:cl=stereo"]),
                "-filter_complex", ";".join(f + ([f"[2:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,"
                                                   f"afade=t=out:st={ln - 0.3:.2f}:d=0.3[a]"] if os.environ.get("NHAC") else ["[2:a]anull[a]"])),
                "-map", "[v]", "-map", "[a]", "-t", f"{ln}",
                "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", o], check=True)
sheet = os.path.join(R, "qa", f"sheet-{kieu}.jpg")
os.makedirs(os.path.dirname(sheet), exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", o, "-vf", "fps=1,scale=216:-1,tile=8x1", "-frames:v", "1", sheet], check=True)
print("ok", o, sheet)
