"""Cut a product packshot out of a plain white background, locally and for free (owner 26/10/2026).

Usage:
  python -X utf8 $S/edit/tach-nen-trang.py <input.jpg|png> <output.png> [--crop W:H:X:Y] [--scale 2] [--t 238]

For manufacturer packshots on white (press photos, shop listings). Removes only the white that touches the image border
(flood fill), so white parts inside the pack (a cap, a label) stay. The 2-px rim gets soft alpha with the white taken out.
The output is trimmed to the pack. Needs ffmpeg and numpy (no Pillow). A model-based cutter (hyperframes
remove-background) is made for people and breaks packs; Higgsfield remove_background costs 1 credit per image.
"""
import argparse
import os
import subprocess
import sys

import numpy as np


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout.strip()
    w, h = out.split(",")[:2]
    return int(w), int(h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--crop", default="")
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--t", type=int, default=238, help="a pixel is background white when all channels are above this")
    ap.add_argument("--body", default="", help="X0:Y0:X1:Y1[:R] in the cropped image: the pack body as a rounded box, kept whole even where "
                                                "white art (clouds) touches its edge")
    a = ap.parse_args()

    vf = []
    if a.crop:
        vf.append(f"crop={a.crop}")
    if a.scale != 1:
        vf.append(f"scale=iw*{a.scale}:ih*{a.scale}:flags=lanczos")
    tmp = a.dst + ".tmp.png"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", a.src] + (["-vf", ",".join(vf)] if vf else []) + [tmp], check=True)
    w, h = probe(tmp)
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", tmp, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    img = np.frombuffer(raw, np.uint8).reshape(h, w, 3).astype(np.float32)
    lo, hi = img.min(axis=2), img.max(axis=2)
    cand = (lo > a.t) & (hi - lo < 14)

    bg = np.zeros_like(cand)
    bg[0, :], bg[-1, :], bg[:, 0], bg[:, -1] = cand[0, :], cand[-1, :], cand[:, 0], cand[:, -1]
    while True:
        grow = bg.copy()
        grow[1:, :] |= bg[:-1, :]
        grow[:-1, :] |= bg[1:, :]
        grow[:, 1:] |= bg[:, :-1]
        grow[:, :-1] |= bg[:, 1:]
        grow &= cand
        if (grow == bg).all():
            break
        bg = grow

    near = bg.copy()
    for _ in range(2):
        d = near.copy()
        d[1:, :] |= near[:-1, :]
        d[:-1, :] |= near[1:, :]
        d[:, 1:] |= near[:, :-1]
        d[:, :-1] |= near[:, 1:]
        near = d
    alpha = np.where(bg, 0.0, 1.0)
    rim = near & ~bg
    soft = np.clip((255.0 - lo) / (255.0 - 150.0), 0.0, 1.0)
    alpha[rim] = soft[rim]
    if a.body:
        v = [float(x) * a.scale for x in a.body.split(":")]
        x0, y0, x1, y1 = v[:4]
        r = v[4] if len(v) > 4 else 12 * a.scale
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) + 0.5
        cx, cy, hx, hy = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 - r, (y1 - y0) / 2 - r
        qx, qy = np.abs(xx - cx) - hx, np.abs(yy - cy) - hy
        sd = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
        alpha = np.maximum(alpha, np.clip(0.5 - sd, 0.0, 1.0))
    a3 = alpha[..., None]
    rgb = np.where(a3 > 0.02, (img - (1 - a3) * 255.0) / np.maximum(a3, 0.02), 0)
    out = np.dstack([np.clip(rgb, 0, 255), alpha * 255.0]).astype(np.uint8)

    ys, xs = np.nonzero(alpha > 0.05)
    if not len(ys):
        raise SystemExit("nothing left after removing the white background")
    out = np.ascontiguousarray(out[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    oh, ow = out.shape[:2]
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{ow}x{oh}", "-i", "-", a.dst],
                   input=out.tobytes(), check=True)
    os.remove(tmp)
    print(f"OK {a.dst} {ow}x{oh} (background {bg.mean() * 100:.0f}% of the crop)")


if __name__ == "__main__":
    sys.exit(main())
