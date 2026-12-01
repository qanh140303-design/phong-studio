#!/usr/bin/env python3
"""Shared environment checker for phong-studio (SessionStart hook, /phong-setup, setup.ps1, setup.sh).

Fast and offline: only looks at PATH, installed Python modules, files and environment names.
It never reads or prints a key value; for keys it reports only whether the file/variable exists.

  python check_env.py                 full report (Vietnamese)
  python check_env.py --json          same, as JSON (for scripts)
  python check_env.py --hook          one or two lines, only what is missing (for the SessionStart hook)
  python check_env.py --workspace DIR check this workspace instead of $PHONG_HOME / the current folder
  python check_env.py --strict        exit 1 when something required is missing
"""
from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import os
import shutil
import sys
from pathlib import Path

PLUGIN_ROOT = Path(os.environ.get("CLAUDE_PLUGIN_ROOT") or Path(__file__).resolve().parent.parent)
HYPERFRAMES_VERSION = "0.8.177"
IS_WIN = os.name == "nt"

# name on PATH, what it is, winget id, brew name
TOOLS = [
    ("ffmpeg", "ffmpeg (full)", "Gyan.FFmpeg", "ffmpeg"),
    ("ffprobe", "ffprobe (đi kèm ffmpeg)", "Gyan.FFmpeg", "ffmpeg"),
    ("node", "Node.js LTS", "OpenJS.NodeJS.LTS", "node"),
    ("npx", "npx (đi kèm Node)", "OpenJS.NodeJS.LTS", "node"),
    ("git", "Git", "Git.Git", "git"),
    ("yt-dlp", "yt-dlp", "yt-dlp.yt-dlp", "yt-dlp"),
]
# import name, pip name
PY_PACKAGES = [
    ("numpy", "numpy"),
    ("cv2", "opencv-python-headless"),
    ("PIL", "Pillow"),
    ("requests", "requests"),
    ("curl_cffi", "curl_cffi"),
    ("yaml", "PyYAML"),
    ("higgsfield_client", "higgsfield-client (git)"),
]
MODELS = ["yunet.onnx", "sface.onnx"]
KEY_FILES = {"elevenlabs": "~/.elevenlabs-key", "higgsfield": "~/.higgsfield-key"}
KEY_ENVS = {"gemini": "GEMINI_API_KEY", "scrapecreators": "SCRAPECREATORS_API_KEY"}
ALT_ENVS = {"elevenlabs": "ELEVENLABS_API_KEY", "higgsfield": "HIGGSFIELD_API_KEY"}
WORKSPACE_DIRS = ["kol", "san-pham", "results", "kho-nhac", "_nganh-hang", ".phong"]


def workspace(given: str | None = None) -> Path:
    if given:
        return Path(given).expanduser()
    env = os.environ.get("PHONG_HOME", "").strip()
    if env:
        return Path(env).expanduser()
    here = Path.cwd().resolve()
    for d in (here, *here.parents):
        if (d / ".phong").is_dir():
            return d
    return here


def read_config(ws: Path) -> dict:
    try:
        return json.loads((ws / ".phong" / "config.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}


def _user_env_has(name: str) -> bool:
    """Presence of an env var in this process, or (Windows) in the user's saved environment."""
    if os.environ.get(name, "").strip():
        return True
    if IS_WIN:
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                val, _ = winreg.QueryValueEx(k, name)
                return bool(str(val).strip())
        except OSError:
            return False
    return False


def _npm_cache() -> Path:
    env = os.environ.get("npm_config_cache") or os.environ.get("NPM_CONFIG_CACHE")
    if env:
        return Path(env)
    if IS_WIN and os.environ.get("LOCALAPPDATA"):
        return Path(os.environ["LOCALAPPDATA"]) / "npm-cache"
    return Path.home() / ".npm"


def _hyperframes_cached() -> str | None:
    for pj in glob.glob(str(_npm_cache() / "_npx" / "*" / "node_modules" / "hyperframes" / "package.json")):
        try:
            if json.loads(Path(pj).read_text(encoding="utf-8")).get("version") == HYPERFRAMES_VERSION:
                return str(Path(pj).parent)
        except (OSError, ValueError):
            continue
    return None


def _item(group, name, ok, detail="", fix="", required=True):
    return {"group": group, "name": name, "ok": bool(ok), "detail": detail, "fix": fix, "required": required}


def check(ws_dir: str | None = None) -> dict:
    ws = workspace(ws_dir)
    cfg = read_config(ws)
    items = []

    # tools
    ff_cfg = os.path.expanduser(cfg.get("ffmpeg") or "")
    for exe, label, winget, brew in TOOLS:
        path = shutil.which(exe)
        if not path and exe in ("ffmpeg", "ffprobe") and ff_cfg:
            d = ff_cfg if os.path.isdir(ff_cfg) else os.path.dirname(ff_cfg)
            cand = [os.path.join(d, exe + (".exe" if IS_WIN else ""))]
            path = next((c for c in cand if os.path.isfile(c)), None)
        detail = path or ""
        if not path and exe == "yt-dlp" and importlib.util.find_spec("yt_dlp"):
            path, detail = "python -m yt_dlp", "python -m yt_dlp"
        fix = f"winget install --id {winget} -e" if IS_WIN else f"brew install {brew}"
        items.append(_item("tools", exe, path, detail, fix))
    v = sys.version_info
    items.append(_item("tools", "python", v >= (3, 10), f"{v.major}.{v.minor}.{v.micro}",
                       "winget install --id Python.Python.3.12 -e" if IS_WIN else "brew install python@3.12"))

    # python packages (find_spec does not import, so this stays fast)
    for mod, pip_name in PY_PACKAGES:
        try:
            ok = importlib.util.find_spec(mod) is not None
        except (ImportError, ValueError):
            ok = False
        items.append(_item("python", pip_name, ok, mod, "python -m pip install -r setup/requirements.txt"))

    # HyperFrames pinned CLI in the npx cache, carve.mjs, edit toolkit core
    hf = _hyperframes_cached()
    items.append(_item("hyperframes", f"hyperframes@{HYPERFRAMES_VERSION} (npx cache)", hf, hf or "",
                       f"npx --yes hyperframes@{HYPERFRAMES_VERSION} --version"))
    carve = os.path.expanduser(cfg.get("carve") or "") or str(PLUGIN_ROOT / "skills" / "hyperframes-audio" / "scripts" / "carve.mjs")
    items.append(_item("hyperframes", "carve.mjs", os.path.isfile(carve), carve, "skill hyperframes-audio thiếu trong plugin"))
    bcc = Path(os.path.expanduser(cfg.get("bo_cong_cu") or "") or PLUGIN_ROOT / "templates" / "bo-cong-cu")
    core = bcc / "hyperframes-core" / "node_modules" / "@hyperframes" / "core"
    items.append(_item("hyperframes", "bo-cong-cu/hyperframes-core (@hyperframes/core)", core.is_dir(), str(core),
                       f"npm install --no-save --no-package-lock @hyperframes/core@{HYPERFRAMES_VERSION} (trong {bcc / 'hyperframes-core'})"))

    # face models
    mdir = Path(os.path.expanduser(cfg.get("opencv_models") or "~/.cache/opencv-face"))
    for m in MODELS:
        p = mdir / m
        items.append(_item("models", m, p.is_file() and p.stat().st_size > 0, str(p),
                           "setup tải từ github.com/opencv/opencv_zoo"))

    # keys: presence only
    keycfg = cfg.get("keys") or {}
    for name, default in KEY_FILES.items():
        f = Path(os.path.expanduser(keycfg.get(f"{name}_file") or default))
        has_file = f.is_file() and f.stat().st_size > 0
        has_env = _user_env_has(ALT_ENVS[name])
        detail = (f"có file {default}" if has_file else (f"có biến {ALT_ENVS[name]}" if has_env else f"thiếu {default}"))
        items.append(_item("keys", name, has_file or has_env, detail, f"tạo file {default} (chỉ chứa khoá)"))
    for name, env in KEY_ENVS.items():
        items.append(_item("keys", name, _user_env_has(env), env, f"đặt biến môi trường {env}",
                           required=(name == "gemini")))

    # workspace
    for d in WORKSPACE_DIRS:
        items.append(_item("workspace", d + "/", (ws / d).is_dir(), str(ws / d), "chạy /phong-setup"))
    items.append(_item("workspace", ".phong/config.json", (ws / ".phong" / "config.json").is_file(),
                       str(ws / ".phong" / "config.json"), "chạy /phong-setup"))
    items.append(_item("workspace", "buffer", bool(cfg.get("buffer_connected")),
                       "đã nối Buffer" if cfg.get("buffer_connected") else "chưa nối (tuỳ chọn)", "", required=False))

    # optional: LaMa engine for xoa_wm.py (cleaner "AI" pill removal); the default unblend path needs nothing extra
    lama = ws / ".phong" / "venv-lama"
    lama_py = lama / ("Scripts/python.exe" if IS_WIN else "bin/python")
    lama_pt = lama / "torch" / "hub" / "checkpoints" / "big-lama.pt"
    items.append(_item("tuy_chon", "lama (xoa_wm)", lama_py.is_file() and lama_pt.is_file(),
                       str(lama) if lama_py.is_file() else "chưa cài (tuỳ chọn)",
                       "setup.ps1 -Lama -Workspace <workspace>", required=False))

    missing = [i for i in items if not i["ok"] and i["required"]]
    return {"workspace": str(ws), "plugin": str(PLUGIN_ROOT), "ok": not missing,
            "missing": [f"{i['group']}:{i['name']}" for i in missing], "items": items}


GROUP_VI = {"tools": "Công cụ", "python": "Gói Python", "hyperframes": "HyperFrames", "models": "Mô hình mặt",
            "keys": "Khoá (chỉ kiểm tra có/không)", "workspace": "Workspace", "tuy_chon": "Tuỳ chọn"}


def report(res: dict) -> str:
    lines = [f"Môi trường phòng studio · workspace: {res['workspace']}"]
    for g, title in GROUP_VI.items():
        its = [i for i in res["items"] if i["group"] == g]
        parts = []
        for i in its:
            mark = "OK" if i["ok"] else ("thiếu" if i["required"] else "chưa có")
            extra = f" ({i['detail']})" if g in ("tools",) and i["ok"] and i["name"] == "python" else ""
            parts.append(f"{i['name']} {mark}{extra}")
        lines.append(f"  {title}: " + " · ".join(parts))
    miss = [i for i in res["items"] if not i["ok"] and i["required"]]
    if miss:
        lines.append("Cần làm:")
        by_fix: dict[str, list[str]] = {}
        for i in miss:
            by_fix.setdefault(i["fix"], []).append(i["name"])
        for fix, names in by_fix.items():
            lines.append(f"  - {', '.join(names)}: {fix}")
    else:
        lines.append("Đủ cả. Máy sẵn sàng.")
    return "\n".join(lines)


def hook_line(res: dict) -> str:
    if res["ok"]:
        return "Môi trường phòng studio: đủ."
    names = [m.split(":", 1)[1] for m in res["missing"]]
    short = ", ".join(names[:8]) + (f" và {len(names) - 8} thứ khác" if len(names) > 8 else "")
    return f"Môi trường phòng studio thiếu: {short}. Chạy /phong-setup để xem cách sửa."


def main(argv=None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="check_env.py")
    ap.add_argument("--workspace")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--hook", action="store_true")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args(argv)
    res = check(a.workspace)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    elif a.hook:
        print(hook_line(res))
    else:
        print(report(res))
    return 1 if (a.strict and not res["ok"]) else 0


if __name__ == "__main__":
    sys.exit(main())
