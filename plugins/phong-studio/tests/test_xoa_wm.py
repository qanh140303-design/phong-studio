"""xoa_wm.py on synthetic clips: a moving textured background with a semi-transparent white sparkle blended on with
the real Flow opacity map (scripts/kol/hau-ky/wm/), so the clean frames are known exactly.

    python -X utf8 -m unittest discover -s plugins/phong-studio/tests -p "test_xoa_wm.py" -v

Needs ffmpeg and OpenCV; skips otherwise. No network, no credits.
"""
from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
PLUGIN = Path(__file__).resolve().parent.parent
HK = PLUGIN / "scripts" / "kol" / "hau-ky"
FPS, N = 24, 36  # 1.5 s


def _load():
    spec = importlib.util.spec_from_file_location("xoa_wm_t", HK / "xoa_wm.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _background(W, H, n, seed=1):
    """Smooth colour gradient + diagonal stripes drifting 1 px/frame + light noise (BGR uint8)."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    out = []
    for t in range(n):
        base = 70 + 90 * (xx / W) + 40 * (yy / H)
        stripes = 18 * np.sin((xx + yy + t) / 7.0)
        g = base + stripes + rng.normal(0, 1.5, (H, W))
        f = np.stack([g * 0.8 + 20, g, g * 0.9 + 10], 2)
        out.append(np.clip(f, 0, 255).astype(np.uint8))
    return np.array(out)


def _mark(cv2, W, H):
    """Flow's sparkle opacity on a W x H canvas, placed like xoa_wm expects (scaled from 720x1280, bottom-right anchor)."""
    meta = json.loads((HK / "wm" / "wm.json").read_text(encoding="utf-8"))["sao"]
    p = cv2.imread(str(HK / "wm" / meta["file"]), cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535
    s = W / 720
    M = np.float32([[s, 0, W - (720 - meta["x"]) * s], [0, s, H - (1280 - meta["y"]) * s]])
    return cv2.warpAffine(p[..., 3], M, (W, H), flags=cv2.INTER_LINEAR)


def _write(path, frames):
    n, H, W, _ = frames.shape
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate", str(FPS),
                    "-i", "pipe:0", "-f", "lavfi", "-i", f"sine=frequency=440:sample_rate=48000:duration={n / FPS}",
                    "-c:v", "libx264", "-qp", "4", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", path],
                   input=frames.tobytes(), check=True)


def _read(cv2, path):
    cap = cv2.VideoCapture(path)
    fr = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        fr.append(f)
    return np.array(fr)


def _streams(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=codec_type,nb_read_packets",
                        "-of", "json", path], capture_output=True, text=True, check=True)
    return {s["codec_type"]: int(s["nb_read_packets"]) for s in json.loads(r.stdout)["streams"]}


class XoaWm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            raise unittest.SkipTest("ffmpeg/ffprobe not on PATH")
        try:
            import cv2
        except ImportError:
            raise unittest.SkipTest("OpenCV missing")
        cls.cv2 = cv2
        os.environ["XOA_WM_LAMA"] = "0"  # the optional LaMa engine is not under test here
        cls.X = _load()
        cls.td = tempfile.mkdtemp(prefix="xoa-wm-test-")
        cls.clips = {}
        for W, H in ((720, 1280), (1080, 1920)):
            clean = _background(W, H, N)
            a = _mark(cv2, W, H)[None, ..., None]
            marked = np.clip(np.round(clean * (1 - a) + 255 * a), 0, 255).astype(np.uint8)
            p, ref = os.path.join(cls.td, f"canh-{W}.mp4"), os.path.join(cls.td, f"that-{W}.mp4")
            _write(p, marked)
            _write(ref, clean)  # the truth goes through the same encoder, so codec error is not counted as mark error
            cls.clips[W] = (p, _read(cv2, ref), a[0, ..., 0] > 0.01)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.td, ignore_errors=True)

    def err(self, path, W):
        """mean abs error against the clean frames: inside the mark, and in the rest of the corner."""
        _, clean, m = self.clips[W]
        got = _read(self.cv2, path).astype(np.float32)
        self.assertEqual(len(got), N)
        H = clean.shape[1]
        corner = np.zeros_like(m); corner[int(H * 0.85):, int(W * 0.75):] = True
        d = np.abs(got - clean.astype(np.float32)).mean(3)
        return float(d[:, m].mean()), float(d[:, corner & ~m].mean())

    def result(self, out):
        with open(os.path.join(os.path.dirname(out), "xoa-wm.json"), encoding="utf-8") as f:
            return json.load(f)[os.path.basename(out)]["ket_qua"]

    def test_auto_restores_pixels(self):
        src = self.clips[720][0]
        out = self.X.xoa(src, os.path.join(self.td, "sach", "a.mp4"), log=None)
        self.assertEqual(self.result(out)["cach"], "auto")
        e_in, _ = self.err(src, 720)
        e_out, e_rest = self.err(out, 720)
        self.assertGreater(e_in, 20)               # the mark really is there
        self.assertLess(e_out, 3.0)                # and is gone, pixel for pixel
        self.assertLess(e_rest, 2.0)               # the rest of the corner is untouched
        self.assertEqual(_streams(out), _streams(src))  # same frame and audio packet counts

    def test_beats_old_delogo(self):
        src = self.clips[720][0]
        a = self.X.xoa(src, os.path.join(self.td, "sach", "b-auto.mp4"), log=None)
        d = self.X.xoa(src, os.path.join(self.td, "sach", "b-delogo.mp4"), cach="delogo", log=None)
        self.assertLess(self.err(a, 720)[0] * 3, self.err(d, 720)[0])

    def test_forced_methods_and_cache(self):
        src = self.clips[720][0]
        for m in ("inpaint", "delogo", "tat"):
            out = self.X.xoa(src, os.path.join(self.td, "sach", f"c-{m}.mp4"), cach=m, log=None)
            self.assertEqual(self.result(out)["cach"], m)
            self.assertEqual(_streams(out)["video"], N)
        out = os.path.join(self.td, "sach", "c-inpaint.mp4")
        t = os.path.getmtime(out)
        self.X.xoa(src, out, cach="inpaint", log=None)   # cached: not rewritten
        self.assertEqual(os.path.getmtime(out), t)

    def test_falls_back_when_maps_missing(self):
        src = self.clips[720][0]
        old = self.X.WM_DIR
        try:
            self.X.WM_DIR = os.path.join(self.td, "khong-co")
            out = self.X.xoa(src, os.path.join(self.td, "sach", "d.mp4"), log=None)
        finally:
            self.X.WM_DIR = old
        r = self.result(out)
        self.assertEqual(r["cach"], "delogo")
        self.assertTrue(r.get("loi"))
        self.assertEqual(_streams(out)["video"], N)

    def test_1080_scaled_mark(self):
        src = self.clips[1080][0]
        out = self.X.xoa(src, os.path.join(self.td, "sach", "e.mp4"), log=None)
        self.assertEqual(self.result(out)["cach"], "auto")
        e_in, _ = self.err(src, 1080)
        e_out, e_rest = self.err(out, 1080)
        self.assertLess(e_out, e_in / 5)
        self.assertLess(e_rest, 2.0)


if __name__ == "__main__":
    unittest.main()
