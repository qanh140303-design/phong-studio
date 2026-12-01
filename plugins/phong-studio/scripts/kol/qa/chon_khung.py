"""Score candidate start frames against the character's reference portrait (kol/<nv>/nhan-vat.json "chan_dung"; SFace cosine)
and write chon.txt with the best per scene.
usage: python -X utf8 chon_khung.py <khung dir> [--nv <name>]   (expects n1a.png n1b.png n4a.png n4b.png; the character comes
from the run's kich-ban.json at or above <khung dir> unless --nv is given)"""
import os, sys
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402
d = sys.argv[1]
M = PP.opencv_models()  # yunet.onnx + sface.onnx from opencv_zoo
REF = PP.chan_dung(sys.argv[sys.argv.index("--nv") + 1] if "--nv" in sys.argv else PP.nv_of(d))
det = cv2.FaceDetectorYN.create(os.path.join(M, "yunet.onnx"), "", (320, 320), 0.6)
rec = cv2.FaceRecognizerSF.create(os.path.join(M, "sface.onnx"), "")

def feat(p):
    img = cv2.imread(p)
    if img is None:
        return None
    if img.shape[1] > 720:
        img = cv2.resize(img, (720, int(img.shape[0] * 720 / img.shape[1])))
    det.setInputSize((img.shape[1], img.shape[0]))
    _, f = det.detect(img)
    if f is None or len(f) == 0:
        return None
    f = max(f, key=lambda r: r[2] * r[3])
    return rec.feature(rec.alignCrop(img, f))

ref = feat(REF)
out = []
for scene, names in (("canh1", ("n1a", "n1b")), ("canh3", ("n4a", "n4b"))):
    best, bs = None, -1
    for n in names:
        f = feat(os.path.join(d, n + ".png"))
        s = rec.match(ref, f, cv2.FaceRecognizerSF_FR_COSINE) if f is not None else -1
        print(f"{n}: {s:.2f}")
        if s > bs:
            best, bs = n, s
    out.append(f"{scene}={best}")
    print(f"{scene} -> {best} ({bs:.2f}{', dưới ngưỡng 0.36' if bs < 0.363 else ''})")
open(os.path.join(d, "chon.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("chon.txt:", " ".join(out))
