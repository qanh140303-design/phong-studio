"""Raw-clip gate the moment a Flow clip lands (owner 02/12/2026, speed-up item 5). Machine checks only, no Gemini: the
video judge still runs once on the finished video.

Every 0.25 s: YuNet finds faces, SFace scores the face against the bible face set (A1 + the scene's angle + the start frame).
  - scenes where her face is seen (goc truoc/nghieng): FAIL when the median is under 0.363 (another person), or when two
    neighbouring samples jump apart (cosine < 0.50: the face changes between adjacent frames);
    YEU when the lowest sample is under 0.363 (a moment of drift: the edit can often cut or cover it)
  - hands-only / POV scenes: FAIL when a clear face (YuNet >= 0.88) shows up
  - every clip: FAIL when it is shorter than 7 s or has no audio stream (Flow sometimes returns a silent clip)
usage: python -X utf8 $S/kol/qa/soat_clip.py <clip.mp4> <RUN> <scene n>   ($S = <plugin>/scripts)
prints "PASS|YEU|FAIL canh N: ..." and, on FAIL, a "SỬA:" line of English sentences to add to the clip prompt for one remake.
exit 1 on FAIL.
"""
import json, os, subprocess, sys
import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402
from trang_thai import GOC_EN, tt  # noqa: E402

TEAM = PP.workspace()

CLIP, RD, N = sys.argv[1], os.path.abspath(sys.argv[2]), int(sys.argv[3])
M = PP.opencv_models()
det = cv2.FaceDetectorYN.create(os.path.join(M, "yunet.onnx"), "", (320, 320), 0.6)
rec = cv2.FaceRecognizerSF.create(os.path.join(M, "sface.onnx"), "")


def P(p):
    return PP.R(p)


def faces(img):
    if img.shape[1] > 720:
        img = cv2.resize(img, (720, int(img.shape[0] * 720 / img.shape[1])))
    det.setInputSize((img.shape[1], img.shape[0]))
    _, f = det.detect(img)
    return img, ([] if f is None else list(f))


def feat_img(img):
    img, f = faces(img)
    if not f:
        return None
    f = max(f, key=lambda r: r[2] * r[3])
    return rec.feature(rec.alignCrop(img, f))


kb = json.load(open(os.path.join(RD, "kich-ban.json"), encoding="utf-8"))
c = kb["canh"][N - 1]
t = tt(c)
HS = os.path.join(TEAM, "kol", kb["nhan_vat"], "ho-so", "mat-360")
loi, fix, yeu = [], [], []

pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type", "-of", "json", CLIP],
                    capture_output=True, text=True)
info = json.loads(pr.stdout or "{}")
dur = float(info.get("format", {}).get("duration", 0))
if dur < 7:
    loi.append(f"clip chỉ dài {dur:.1f} s")
if not any(s.get("codec_type") == "audio" for s in info.get("streams", [])):
    loi.append("clip không có tiếng")

cap = cv2.VideoCapture(CLIP)
fps = cap.get(cv2.CAP_PROP_FPS) or 24
n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
step = max(1, int(round(fps * 0.25)))
if t.get("goc") in ("tay", "pov"):
    hits = []
    for k in range(0, n, step):
        cap.set(cv2.CAP_PROP_POS_FRAMES, k)
        ok, fr = cap.read()
        if not ok:
            break
        _, f = faces(fr)
        if any(x[-1] >= 0.88 for x in f):
            hits.append(round(k / fps, 2))
    if hits:
        loi.append(f"lộ mặt ở {hits[0]}–{hits[-1]} s trong cảnh chỉ tay / góc nhìn thứ nhất")
        fix.append(GOC_EN[t["goc"]])
else:
    refs = []
    for name in ["A1"] + ([t["mat"]] if t.get("mat") and t["mat"] != "A1" else []):
        im = cv2.imread(os.path.join(HS, name + ".png"))
        if im is not None and (f := feat_img(im)) is not None:
            refs.append(f)
    if c.get("khung") and os.path.isfile(P(c["khung"])):
        f = feat_img(cv2.imread(P(c["khung"])))
        if f is not None:
            refs.append(f)
    sc, prev, jumps = [], None, []
    for k in range(0, n, step):
        cap.set(cv2.CAP_PROP_POS_FRAMES, k)
        ok, fr = cap.read()
        if not ok:
            break
        f = feat_img(fr)
        if f is None:
            prev = None
            continue
        s = max(float(rec.match(r, f, cv2.FaceRecognizerSF_FR_COSINE)) for r in refs) if refs else 0
        sc.append((round(k / fps, 2), s))
        if prev is not None:
            j = float(rec.match(prev, f, cv2.FaceRecognizerSF_FR_COSINE))
            if j < 0.50:
                jumps.append(round(k / fps, 2))
        prev = f
    if not sc:
        loi.append("không thấy mặt dù cảnh phải thấy mặt")
    else:
        v = np.array([s for _, s in sc])
        med, lo = float(np.median(v)), float(v.min())
        t_lo = sc[int(v.argmin())][0]
        print(f"mặt: trung vị {med:.2f}, thấp nhất {lo:.2f} ở {t_lo} s, {len(sc)} mẫu")
        if med < 0.363:
            loi.append(f"mặt khác người (trung vị {med:.2f})")
        tail = [j for j in jumps if j > dur - 0.5]  # the clip tail after the last word is cut in the edit anyway
        jumps = [j for j in jumps if j <= dur - 0.5]
        if jumps:
            loi.append(f"mặt nhảy giữa 2 khung sát nhau ở {', '.join(map(str, jumps[:4]))} s")
        if tail:
            yeu.append(f"mặt nhảy ở đuôi clip {tail[0]} s (thường bị cắt khi dựng)")
        if loi:
            fix.append("Keep exactly her face from the start image in every frame; the face never changes shape. "
                       "Slow, small head movements only; she stays facing the camera.")
        elif lo < 0.363 and not yeu:
            yeu.append(f"mặt lệch thoáng qua ở {t_lo} s (điểm {lo:.2f}): xem có cắt hoặc che được không")

kq = "FAIL" if loi else "YEU" if yeu else "PASS"
print(f"{kq} canh {N}: " + ("; ".join(loi + yeu) or "ổn"))
mk = os.path.join(RD, "qa", "soat-clip")  # marker for lo.py theo-doi: a run starts its edit only when every clip has passed
os.makedirs(mk, exist_ok=True)
if os.path.basename(CLIP) == f"canh-{N}.mp4":
    open(os.path.join(mk, f"canh-{N}.txt"), "w", encoding="utf-8").write(kq + " " + "; ".join(loi + yeu) + "\n")
if fix:
    print("SỬA: " + " ".join(fix))
sys.exit(1 if loi else 0)
