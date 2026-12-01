"""Shared paths, machine config and keys for every phong-studio script (Python side).

Plugin root : env CLAUDE_PLUGIN_ROOT, else two folders up from this file (scripts/common/ -> plugin root).
Workspace   : env PHONG_HOME, else the nearest folder at or above the current directory that has .phong/,
              else the current directory. Layout: scripts/WORKSPACE.md.
Config      : <workspace>/.phong/config.json (optional; every key has a default, see CONFIG_DEFAULTS).
Keys        : key("elevenlabs" | "higgsfield" | "gemini" | "scrapecreators"); values are never printed.

Importing this module also exports PHONG_HOME and CLAUDE_PLUGIN_ROOT to os.environ (so child scripts resolve the same
folders) and puts the configured ffmpeg folder first on PATH.

usage from a script:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))  # adjust the depth
    import phong_paths as PP
    PP.ws("kol", nv, "nhan-vat.json"); PP.plug("templates", "template-ugc"); PP.key("elevenlabs")
"""
import json, os, shutil

_HERE = os.path.dirname(os.path.abspath(__file__))

CONFIG_DEFAULTS = {
    "keys": {"elevenlabs_file": "~/.elevenlabs-key", "higgsfield_file": "~/.higgsfield-key"},
    "ffmpeg": "",                  # folder (or ffmpeg.exe) to put first on PATH; empty = ffmpeg already on PATH
    "downloads_dir": "~/Downloads",  # where Chrome saves Flow downloads
    "opencv_models": "~/.cache/opencv-face",  # yunet.onnx + sface.onnx
    "bo_cong_cu": "",              # edit toolkit; empty = <plugin>/templates/bo-cong-cu
    "carve": "",                   # hyperframes-audio carve.mjs; empty = <plugin>/skills/hyperframes-audio/scripts/carve.mjs
    "font_dong_ho": "",            # monospace TTF for the vlog clock / stopwatch; empty = first system font found
    "phone_page_url": "",
    "board_url": "",
    "buffer_connected": False,
    "chrome_profile_note": "",
    # weekly schedule (scripts/lich_tuan.py, skills/phong/references/lich-tuan.md)
    "lich_khung_gio": ["12:00", "19:30", "21:15"],  # default posting times (skills/dang-bai/references/nen-tang/lich-dang.md)
    "bai_moi_ngay": 3,             # posts per day in a new week (the first N times above)
    "lich_han_gio": "18:00",       # a slot's video must be ready by this time the evening before it posts
    "lich_gio_cong4": "20:00",     # the nightly Cổng 4 batch: tomorrow's videos go to the owner at this time
    "duyet_hang_ngay": True,       # True: the owner approves tomorrow's videos each evening (Cổng 4) before scheduling;
                                   # False: the week approval counts as Cổng 4, schedule once kiem-duyet passes the final check
    "lich_url": "",                # the weekly-schedule phone page (templates/phone-board/lich-tuan.html)
    # mode review (scripts/tai_nguyen.py, skills/phong/references/review.md)
    "nhac_tai_nguyen_sau_gio": 12, # hours after the resource ask (or the last reminder) before one reminder push
    "nhac_tai_nguyen_toi_da": 2,   # reminders per ask; then the gate just waits at "Chờ bạn"
    "gio_yen_lang": "22-7",        # no reminder push from 22:00 to 07:00 ("" = any time)
    "gia_credit": {},              # override the Cổng 0 estimates: flow_clip, flow_anh, higgs_anh, higgs_giay, lam_lai
    "review_giong": "ai",          # the review voice: "ai" = the approved ElevenLabs voice (giong-doc.md); "tu-thu" = he records it
    "review_ty_le_toi_thieu": 0.5, # below this share of his own footage, khop warns: offer "Tôi quay thêm" or the Gọn mode
    # platforms a new week (and a plan without platforms) uses; add "youtube" to switch YouTube Shorts on
    "nen_tang_mac_dinh": ["tiktok", "facebook", "instagram", "threads"],
}


def plugin_root():
    p = os.environ.get("CLAUDE_PLUGIN_ROOT", "").strip()
    if p and os.path.isdir(p):
        return os.path.abspath(p)
    return os.path.abspath(os.path.join(_HERE, "..", ".."))


def workspace():
    p = os.environ.get("PHONG_HOME", "").strip()
    if p:
        return os.path.abspath(os.path.expanduser(p))
    d = os.path.abspath(os.getcwd())
    while True:
        if os.path.isdir(os.path.join(d, ".phong")):
            return d
        up = os.path.dirname(d)
        if up == d:
            return os.path.abspath(os.getcwd())
        d = up


def ws(*p):
    """A path inside the workspace."""
    return os.path.join(workspace(), *p)


def plug(*p):
    """A path inside the plugin."""
    return os.path.join(plugin_root(), *p)


def script(*p):
    """A plugin script: script("edit", "kiem-tra-video.sh")."""
    return plug("scripts", *p)


def R(p):
    """Resolve a path written in a data file: absolute stays, relative is workspace-relative."""
    p = os.path.expanduser(p)
    return os.path.normpath(p if os.path.isabs(p) else ws(p))


def rel(p):
    """Workspace-relative form of a path, with forward slashes (for data files and reports)."""
    try:
        return os.path.relpath(p, workspace()).replace("\\", "/")
    except ValueError:  # another drive on Windows
        return p.replace("\\", "/")


_cfg = None


def config():
    """<workspace>/.phong/config.json merged over CONFIG_DEFAULTS (a missing or broken file gives the defaults)."""
    global _cfg
    if _cfg is None:
        c = json.loads(json.dumps(CONFIG_DEFAULTS))
        f = ws(".phong", "config.json")
        if os.path.isfile(f):
            try:
                with open(f, encoding="utf-8") as fh:
                    u = json.load(fh)
                for k, v in u.items():
                    if isinstance(v, dict) and isinstance(c.get(k), dict):
                        c[k].update(v)
                    else:
                        c[k] = v
            except (ValueError, OSError) as e:
                print(f"!! .phong/config.json unreadable ({e.__class__.__name__}); using defaults")
        _cfg = c
    return _cfg


def cfg_path(name):
    """A path-valued config entry, expanded (empty string when unset)."""
    v = config().get(name) or ""
    return os.path.expanduser(v) if v else ""


def downloads_dir():
    return cfg_path("downloads_dir") or os.path.expanduser("~/Downloads")


def opencv_models():
    return cfg_path("opencv_models") or os.path.expanduser(os.path.join("~", ".cache", "opencv-face"))


def bo_cong_cu(*p):
    return os.path.join(cfg_path("bo_cong_cu") or plug("templates", "bo-cong-cu"), *p)


def template_ugc(*p):
    return plug("templates", "template-ugc", *p)


def carve_mjs():
    return cfg_path("carve") or plug("skills", "hyperframes-audio", "scripts", "carve.mjs")


def tracker(platform):
    """The creative tracker of one platform (one CSV row per delivered video)."""
    return ws("results", "creative-tracker", f"{platform}.csv")


# ---------- keys: read from files / env, never printed ----------
_KEY_ENV = {"gemini": "GEMINI_API_KEY", "scrapecreators": "SCRAPECREATORS_API_KEY",
            "elevenlabs": "ELEVENLABS_API_KEY", "higgsfield": "HIGGSFIELD_API_KEY"}
_KEY_FILE = {"elevenlabs": "elevenlabs_file", "higgsfield": "higgsfield_file", "gemini": "gemini_file",
             "scrapecreators": "scrapecreators_file"}


def _key_file(name):
    f = (config().get("keys") or {}).get(_KEY_FILE.get(name, ""), "")
    return os.path.expanduser(f) if f else ""


def has_key(name):
    try:
        return bool(key(name))
    except KeyError:
        return False


def key(name):
    """The key value for name. Order: the key file (ElevenLabs, Higgsfield: ~/.<name>-key), then the env var
    (GEMINI_API_KEY, SCRAPECREATORS_API_KEY; ELEVENLABS_API_KEY / HIGGSFIELD_API_KEY also work). Raises KeyError
    naming where it looked, never the value."""
    if name not in _KEY_ENV:
        raise KeyError(f"unknown key name {name!r}")
    f = _key_file(name)
    if f and os.path.isfile(f):
        with open(f, encoding="utf-8") as fh:
            v = fh.read().strip()
        if v:
            return v
    v = os.environ.get(_KEY_ENV[name], "").strip()
    if v:
        return v
    where = " or ".join(x for x in (f, "env " + _KEY_ENV[name]) if x)
    raise KeyError(f"no {name} key: put it in {where} (run /phong-setup)")


# ---------- characters and products ----------
def J(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def nhan_vat(nv):
    """kol/<nv>/nhan-vat.json as a dict."""
    return J(ws("kol", nv, "nhan-vat.json"))


def chan_dung(nv):
    """The character's reference portrait (nhan-vat.json "chan_dung", workspace-relative), used by every face scorer."""
    d = nhan_vat(nv)
    p = d.get("chan_dung") or (d.get("ho_so") or {}).get("chan_dung")
    if not p:
        raise KeyError(f"kol/{nv}/nhan-vat.json has no \"chan_dung\" (the reference portrait path)")
    return R(p)


def find_run(start):
    """The run folder (the one holding kich-ban.json) at or above start, or None."""
    d = os.path.abspath(start if os.path.isdir(start) else os.path.dirname(start))
    while True:
        if os.path.isfile(os.path.join(d, "kich-ban.json")):
            return d
        up = os.path.dirname(d)
        if up == d:
            return None
        d = up


def nv_of(start):
    """The character name of the run at or above start (env PHONG_NV wins)."""
    if os.environ.get("PHONG_NV"):
        return os.environ["PHONG_NV"]
    rd = find_run(start)
    if not rd:
        raise KeyError(f"no kich-ban.json at or above {start}: pass --nv <name> or set PHONG_NV")
    return J(os.path.join(rd, "kich-ban.json"))["nhan_vat"]


def san_pham_slug(kb, lo=None):
    """The product folder name (san-pham/<slug>/) of a run: kich-ban.json "san_pham_slug", else the batch's."""
    return (kb or {}).get("san_pham_slug") or (lo or {}).get("san_pham_slug") or ""


def san_pham(slug):
    """san-pham/<slug>/san-pham.json as a dict ({} when there is no slug)."""
    if not slug:
        return {}
    f = ws("san-pham", slug, "san-pham.json")
    if not os.path.isfile(f):
        raise KeyError(f"missing {rel(f)} (product states, references and cutaways)")
    return J(f)


def kho_xen(slug, sp=None):
    """The product's cutaway library folder (san-pham.json kho_xen.thu_muc, else san-pham/<slug>/kho-xen)."""
    sp = sp if sp is not None else san_pham(slug)
    d = (sp.get("kho_xen") or {}).get("thu_muc")
    return R(d) if d else ws("san-pham", slug, "kho-xen")


# ---------- tools ----------
def _tools_on_path():
    f = cfg_path("ffmpeg")
    if f:
        d = f if os.path.isdir(f) else os.path.dirname(f)
        if d and d not in os.environ.get("PATH", "").split(os.pathsep):
            os.environ["PATH"] = d + os.pathsep + os.environ.get("PATH", "")


def font_dong_ho():
    f = cfg_path("font_dong_ho")
    if f and os.path.isfile(f):
        return f
    for c in (os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "consolab.ttf"),
              os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "consola.ttf"),
              "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", "/System/Library/Fonts/Menlo.ttc",
              "/Library/Fonts/Courier New Bold.ttf"):
        if os.path.isfile(c):
            return c
    raise FileNotFoundError("no monospace font for the clock: set font_dong_ho in .phong/config.json")


def claude_exe():
    return shutil.which("claude.cmd") or shutil.which("claude") or "claude"


def child_env(**extra):
    """os.environ for a child process, with the workspace and plugin pinned."""
    return dict(os.environ, PHONG_HOME=workspace(), CLAUDE_PLUGIN_ROOT=plugin_root(), **extra)


os.environ.setdefault("PHONG_HOME", workspace())
os.environ.setdefault("CLAUDE_PLUGIN_ROOT", plugin_root())
_tools_on_path()
