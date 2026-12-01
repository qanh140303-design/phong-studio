"""Continuity QA on a finished video, frame by frame (owner 01/12/2026: no camera-logic errors, face drift, scene jumps, face jumps between adjacent frames).
- cuts: HSV-histogram correlation between consecutive frames (< CUT -> a cut)
- face jump: SFace cosine between consecutive frames that both have a face and no cut between them (< JUMP -> flagged)
- identity: SFace cosine vs the character's reference portrait (nhan-vat.json "chan_dung") per frame; a shot whose median is below ID_TH is flagged
Writes <out>/lien-mach.txt, <out>/cat-canh.jpg (frame before | after every cut, for the camera/POV logic check by eye),
<out>/nhay-mat.jpg (flagged adjacent pairs), <out>/day-4fps.jpg (dense sheet).
usage: python -X utf8 kiem_lien_mach.py <video> <out dir> [--no-face] [--nv <name>]
(the character comes from the run's kich-ban.json at or above <out dir>, usually <run>/qa/lien-mach, unless --nv is given)"""
import os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402

V, OUT = sys.argv[1], sys.argv[2]
NOFACE = "--no-face" in sys.argv
os.makedirs(OUT, exist_ok=True)
M = PP.opencv_models()  # yunet.onnx + sface.onnx from opencv_zoo
REF = None if NOFACE else PP.chan_dung(sys.argv[sys.argv.index("--nv") + 1] if "--nv" in sys.argv else PP.nv_of(OUT))
CUT, JUMP, ID_TH = 0.55, 0.50, 0.363
det = cv2.FaceDetectorYN.create(os.path.join(M, "yunet.onnx"), "", (320, 320), 0.88)  # high: patterns on bags and tiles were read as faces at 0.7
rec = cv2.FaceRecognizerSF.create(os.path.join(M, "sface.onnx"), "")

def small(img, w=480):
    return cv2.resize(img, (w, int(img.shape[0] * w / img.shape[1])))

def face(img):
    det.setInputSize((img.shape[1], img.shape[0]))
    _, f = det.detect(img)
    if f is None or len(f) == 0:
        return None
    f = max(f, key=lambda r: r[2] * r[3])
    if f[2] < img.shape[1] * 0.08:  # tiny faces (posters, the chef photo on the lid) are ignored
        return None
    return rec.feature(rec.alignCrop(img, f))

def hist(img):
    h = cv2.calcHist([cv2.cvtColor(img, cv2.COLOR_BGR2HSV)], [0, 1], None, [32, 32], [0, 180, 0, 256])
    return cv2.normalize(h, h).flatten()

ref = face(small(cv2.imread(REF), 720)) if REF else None
cap = cv2.VideoCapture(V)
fps = cap.get(cv2.CAP_PROP_FPS) or 30
frames, H, F = [], [], []
i = 0
while True:
    ok, fr = cap.read()
    if not ok:
        break
    s = small(fr)
    frames.append(cv2.resize(fr, (160, int(fr.shape[0] * 160 / fr.shape[1]))))
    H.append(hist(s))
    F.append(None if NOFACE else face(s))
    i += 1
cap.release()
n = len(frames)
import re, subprocess
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", V, "-vf", "scdet=threshold=3", "-f", "null", "-"], capture_output=True, text=True, errors="replace")
SCD = {}
for m in re.finditer(r"lavfi\.scd\.score:\s*([0-9.]+).*?lavfi\.scd\.time:\s*([0-9.]+)", r.stderr):
    k = int(round(float(m.group(2)) * fps))
    if 2 <= k < n:  # the first 2 frames always score high
        SCD[k] = float(m.group(1))
cuts = sorted(set(k for k in range(1, n) if cv2.compareHist(H[k - 1], H[k], cv2.HISTCMP_CORREL) < CUT) | set(k for k, v in SCD.items() if v >= 10))
jolts = sorted(k for k, v in SCD.items() if 3 <= v < 10 and k not in cuts)  # a jump inside a shot (object teleports, light change): look by eye
cutset = set(cuts)
jumps = []
for k in range(1, n):
    if k in cutset or F[k] is None or F[k - 1] is None:
        continue
    s = rec.match(F[k - 1], F[k], cv2.FaceRecognizerSF_FR_COSINE)
    if s < JUMP:
        jumps.append((k, s))
shots = [0] + cuts + [n]
lines = [f"{os.path.basename(V)} · {n} khung · {n / fps:.1f} s · {len(cuts)} chỗ cắt cảnh · {len(jumps)} chỗ mặt đổi giữa 2 khung sát nhau"]
bad = []
for a, b in zip(shots[:-1], shots[1:]):
    sc = [rec.match(ref, F[k], cv2.FaceRecognizerSF_FR_COSINE) for k in range(a, b) if F[k] is not None]
    if sc:
        med = float(np.median(sc))
        flag = med < ID_TH
        lines.append(f"  cảnh {a / fps:5.2f}-{b / fps:5.2f} s: mặt ở {len(sc)}/{b - a} khung, giống ảnh gốc trung vị {med:.2f}, thấp nhất {min(sc):.2f}{'  << LỆCH MẶT' if flag else ''}")
        if flag:
            bad.append((a, b, med))
    else:
        lines.append(f"  cảnh {a / fps:5.2f}-{b / fps:5.2f} s: không có mặt")
for k, s in jumps:
    lines.append(f"  NHẢY MẶT {(k - 1) / fps:.2f}->{k / fps:.2f} s: giống nhau {s:.2f}")
shot_feat = []
for a, b in zip(shots[:-1], shots[1:]):
    fs = [F[k] for k in range(a, b) if F[k] is not None]
    shot_feat.append((a, np.median(np.vstack(fs), axis=0, keepdims=True).astype(np.float32) if len(fs) >= 3 else None))
cross = []
prev = None
for a, f in shot_feat:
    if f is not None:
        if prev is not None:
            s2 = rec.match(prev[1], f, cv2.FaceRecognizerSF_FR_COSINE)
            if s2 < JUMP:
                cross.append((a, s2)); lines.append(f"  MẶT ĐỔI QUA CHỖ CẮT ở {a / fps:.2f} s: giống cảnh có mặt trước đó {s2:.2f}")
        prev = (a, f)
for k in jolts:
    lines.append(f"  NHẢY HÌNH? {(k - 1) / fps:.2f}->{k / fps:.2f} s (scdet {SCD[k]:.1f}): xem bằng mắt (đồ vật dịch chuyển, đèn bật/tắt theo kịch bản?)")
bad = bad + [(a, a, s2) for a, s2 in cross]
lines.append(f"KẾT LUẬN: {'CẦN XEM' if (jumps or bad or jolts) else 'mặt OK'} · xem cat-canh.jpg để soát góc máy / logic từng chỗ cắt")
open(os.path.join(OUT, "lien-mach.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))

def pil(img):
    return Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

def sheet(pairs, path, label):
    if not pairs:
        return
    w, h = frames[0].shape[1], frames[0].shape[0]
    cols = 4
    rows = (len(pairs) + cols - 1) // cols
    im = Image.new("RGB", (cols * (2 * w + 10), rows * (h + 16)), (25, 25, 25))
    d = ImageDraw.Draw(im)
    for j, (k, txt) in enumerate(pairs):
        x, y = (j % cols) * (2 * w + 10), (j // cols) * (h + 16)
        im.paste(pil(frames[max(0, k - 1)]), (x, y + 16)); im.paste(pil(frames[k]), (x + w, y + 16))
        d.text((x + 3, y + 2), f"{label} {(k - 1) / fps:.2f}|{k / fps:.2f}s {txt}", fill=(255, 220, 0))
    im.save(path, quality=85)

sheet([(k, "") for k in cuts] + [(k, "?") for k in jolts], os.path.join(OUT, "cat-canh.jpg"), "cut")
sheet([(k, f"{s:.2f}") for k, s in jumps], os.path.join(OUT, "nhay-mat.jpg"), "jump")
step = max(1, int(round(fps / 4)))
idx = list(range(0, n, step))
w, h = frames[0].shape[1] // 2, frames[0].shape[0] // 2
cols = 20
im = Image.new("RGB", (cols * w, ((len(idx) + cols - 1) // cols) * h), (0, 0, 0))
for j, k in enumerate(idx):
    im.paste(pil(cv2.resize(frames[k], (w, h))), ((j % cols) * w, (j // cols) * h))
im.save(os.path.join(OUT, "day-4fps.jpg"), quality=80)
