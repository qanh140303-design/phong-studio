"""Optional LaMa engine for xoa_wm.py: runs only when setup.ps1 -Lama made <workspace>/.phong/venv-lama (or env
XOA_WM_LAMA_PY names a python with torch + IOPaint 1.6.0, Apache-2.0).

Reads <dir>/fr.npy (n, h, w, 3 BGR) and <dir>/mask.npy (h, w, 255 = fill) and writes <dir>/out.npy. It fills the mask
with big-lama on a crop around the mask, 8 frames per batch on the CPU. Where the corner around the mask holds still,
it averages the fill with the previous frame's to damp flicker. The model loads through IOPaint's loader, which reads
the torch cache (TORCH_HOME, default <venv>/torch). The only network access is IOPaint's one-time, md5-checked download
of big-lama.pt from github.com/Sanster/models, made by setup.ps1 -Lama.
usage: <engine python> -I xoa_wm_lama.py <dir>
"""
import os
import sys

os.environ.setdefault("TORCH_HOME", os.path.join(sys.prefix, "torch"))  # the venv keeps its own model cache

import cv2  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402
from iopaint.helper import load_jit_model  # noqa: E402  (iopaint.model would pull in diffusers: 45 s of imports)

# the same constants as iopaint/model/lama.py in IOPaint 1.6.0
LAMA_MODEL_URL = "https://github.com/Sanster/models/releases/download/add_big_lama/big-lama.pt"
LAMA_MODEL_MD5 = "e3aa4aaa15225a33ec84f9f4bc47e500"
BATCH = 8


def main(d):
    fr = np.load(os.path.join(d, "fr.npy"))
    mk = np.load(os.path.join(d, "mask.npy")) > 0
    torch.set_num_threads(os.cpu_count() or 4)
    model = load_jit_model(LAMA_MODEL_URL, "cpu", LAMA_MODEL_MD5).eval()
    ys, xs = np.where(mk)
    m = 24
    y0, x0 = max(0, ys.min() - m), max(0, xs.min() - m)
    y1, x1 = min(mk.shape[0], ys.max() + m + 1), min(mk.shape[1], xs.max() + m + 1)
    h, w = y1 - y0, x1 - x0
    H8, W8 = (h + 7) // 8 * 8, (w + 7) // 8 * 8
    sub = mk[y0:y1, x0:x1]
    mt = np.zeros((1, 1, H8, W8), np.float32)
    mt[0, 0, :h, :w] = sub
    filled = np.empty((len(fr), h, w, 3), np.float32)
    with torch.no_grad():
        for b in range(0, len(fr), BATCH):
            chunk = fr[b:b + BATCH, y0:y1, x0:x1]
            x = np.zeros((len(chunk), 3, H8, W8), np.float32)
            x[:, :, :h, :w] = chunk[..., ::-1].transpose(0, 3, 1, 2) / 255.0          # BGR -> RGB, CHW, as IOPaint
            y = model(torch.from_numpy(x), torch.from_numpy(np.repeat(mt, len(chunk), 0)))
            filled[b:b + len(chunk)] = y.numpy()[:, :, :h, :w].transpose(0, 2, 3, 1)[..., ::-1] * 255.0
    ring = (cv2.dilate(mk.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0) & ~mk
    out, prev = fr.copy(), None
    for i in range(len(fr)):
        r = fr[i].astype(np.float32)
        r[y0:y1, x0:x1][sub] = filled[i][sub]
        if prev is not None and np.abs(fr[i][ring].astype(np.float32) - fr[i - 1][ring].astype(np.float32)).mean() < 2.0:
            r[mk] = 0.5 * r[mk] + 0.5 * prev[mk]
        out[i] = np.clip(np.round(r), 0, 255).astype(np.uint8)
        prev = r
    np.save(os.path.join(d, "out.npy"), out)


if __name__ == "__main__":
    main(sys.argv[1])
