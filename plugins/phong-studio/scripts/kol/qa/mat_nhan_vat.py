"""Face consistency check (owner 01/12/2026): every 0.5 s of every Flow clip, find the face (YuNet), score it against the
character's reference portrait (kol/<nv>/nhan-vat.json "chan_dung"; SFace cosine; OpenCV's same-person threshold is 0.363),
and line the crops up next to the reference.
Rows = clips; each crop shows time + score, red when below the threshold. "-" = no face (turned away, or a POV clip).
usage: python -X utf8 mat_nhan_vat.py <run dir> [--nv <name>]  -> <run>/qa/mat-nhan-vat.jpg ; prints per-clip min/median score"""
import glob, os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402

rd = os.path.abspath(sys.argv[1])
NV = sys.argv[sys.argv.index("--nv") + 1] if "--nv" in sys.argv else PP.nv_of(rd)
REF = PP.chan_dung(NV)
M = PP.opencv_models()  # yunet.onnx + sface.onnx from opencv_zoo
det = cv2.FaceDetectorYN.create(os.path.join(M, "yunet.onnx"), "", (320, 320), 0.6)
rec = cv2.FaceRecognizerSF.create(os.path.join(M, "sface.onnx"), "")
TH, S = 0.363, 112

def face(img):
    if img.shape[1] > 720:  # YuNet misses very large faces: work at 720 px wide
        img = cv2.resize(img, (720, int(img.shape[0] * 720 / img.shape[1])))
    h, w = img.shape[:2]
    det.setInputSize((w, h))
    _, f = det.detect(img)
    if f is None or len(f) == 0:
        return None, None
    f = max(f, key=lambda r: r[2] * r[3])
    feat = rec.feature(rec.alignCrop(img, f))
    x, y, fw, fh = [int(v) for v in f[:4]]
    p = int(fw * 0.25)
    c = img[max(0, y - p):y + fh + p, max(0, x - p):x + fw + p]
    return Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)).resize((S, S)), feat

ref_img, ref_feat = face(cv2.imread(REF))
clips = [c for c in sorted(glob.glob(os.path.join(rd, "flow", "clips", "canh-*.mp4"))) if "-cu" not in c]
rows, report = [], []
for c in clips:
    cap = cv2.VideoCapture(c)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cells, sc = [ref_img.copy()], []
    for k in range(0, n, max(1, int(round(fps * 0.5)))):
        cap.set(cv2.CAP_PROP_POS_FRAMES, k)
        ok, fr = cap.read()
        if not ok:
            break
        im, ft = face(fr)
        if im is None:
            im = Image.new("RGB", (S, S), (40, 40, 40)); ImageDraw.Draw(im).text((S // 2 - 3, S // 2 - 6), "-", fill=(200, 200, 200))
            ImageDraw.Draw(im).text((3, 2), f"{k / fps:.1f}", fill=(255, 230, 0))
        else:
            s = rec.match(ref_feat, ft, cv2.FaceRecognizerSF_FR_COSINE); sc.append(s)
            d = ImageDraw.Draw(im)
            d.rectangle([0, S - 14, S, S], fill=(0, 0, 0))
            d.text((3, S - 13), f"{k / fps:.1f}s  {s:.2f}", fill=(255, 80, 80) if s < TH else (120, 255, 120))
        cells.append(im)
    cap.release()
    rows.append(cells)
    report.append(f"{os.path.basename(c)}: {len(sc)}/{len(cells) - 1} khung có mặt" +
                  (f" · giống ảnh gốc thấp nhất {min(sc):.2f}, trung vị {float(np.median(sc)):.2f}, dưới ngưỡng {sum(s < TH for s in sc)}" if sc else ""))
cols = max(len(r) for r in rows)
sheet = Image.new("RGB", (cols * S, len(rows) * (S + 16)), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for i, r in enumerate(rows):
    d.text((4, i * (S + 16) + 1), os.path.basename(clips[i]) + f"  (first = {NV} reference; green = same person, red = below 0.36)", fill=(255, 255, 255))
    for j, im in enumerate(r):
        sheet.paste(im, (j * S, i * (S + 16) + 16))
out = os.path.join(rd, "qa", "mat-nhan-vat.jpg")
os.makedirs(os.path.dirname(out), exist_ok=True)
sheet.save(out, quality=88)
print("\n".join(report)); print(out)
