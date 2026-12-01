#!/usr/bin/env python3
"""Lịch tuần: the room's weekly posting schedule. Stdlib only.

State: <workspace>/.phong/lich/<YYYY-Www>.json, one file per ISO week (workspace rule as board.py).
A slot is one video at one posting time: id ("T2-1" = Monday, first time of the day), date, time, platform(s),
product slug, mode gon|kol, character, angle, hook, caption idea, status, the board jobs that make it, and the
posting record per platform. A slot with "nguon" (source slot, same week) posts another platform's cut of that
slot's video: it has no production of its own; the source is made for both. Procedure: skills/phong/references/lich-tuan.md.

Status: ke-hoach (drafted) -> da-duyet (owner approved the plan) -> dang-lam (board jobs linked) ->
        cho-duyet-video (its posting job waits at Cổng 4; read from the board) -> da-len-lich (Buffer post or manual
        pack recorded for every platform) -> da-dang. Side exits: loi (failed), bo (dropped).
Mode review (faceless product review, skills/phong/references/review.md): one Cổng 0 · Tài nguyên per product per week
        (cong0), asked at the week's intake or approval for all of that product's review slots, which share
        san-pham/<product>/tai-nguyen/; a review slot starts only after its product's Cổng 0 has passed.
Deadline of a slot: the evening before it posts at lich_han_gio (18:00). Its production must start by
        deadline - safety margin - the ETA chain of its mode (eta.py seeds/history), scheduled backwards so at most
        max_products slots are made at once (den-han).
Config (.phong/config.json over scripts/common/phong_paths.py CONFIG_DEFAULTS): lich_khung_gio, bai_moi_ngay,
        lich_han_gio, lich_gio_cong4, duyet_hang_ngay, nen_tang_mac_dinh (YouTube Shorts "youtube" is off unless listed
        there or in tao --nen-tang), max_products.

Commands (slot = T2-1 or 2026-W50/T2-1; --tuan defaults to this week if it has a file, else the next week that has one):
  tao        [--nen-tang tiktok,facebook,youtube] [--tuan W | --tu-ngay D] [--gio 11:30,19:30] [--bai-moi-ngay N]
             [--ngan-sach CREDIT] [--han-gio 18:00] [--duyet-hang-ngay on|off] [--ghi-de]   skeleton week (default: next week)
  dien       FILE|- [--tuan W] [--ep]       fill or change slots from JSON (the conductor writes it; format in lich-tuan.md)
  duyet      (--tat-ca | --ngay D | SLOT…) --tra-loi "…" [--video]   plan approval (ke-hoach -> da-duyet);
             --video = Cổng 4 for slots waiting with a finished video
  den-han    [--trong GIỜ] [--du-phong PHÚT] [--json]   slots whose production must start now (+ late and missed slots)
  gan        SLOT (--slug RUN | --jobs ID,ID) [--credit N]   link the board jobs (-> dang-lam); --credit adds credits spent
  trang-thai [--tuan W] [--ngay D|mai|hom-nay] [--json]       short Vietnamese summary (or the slots of one day)
  render     [--tuan W]                     the week as a Vietnamese table
  export     [--tuan W] [--out FILE] [--artifact-doc]       JSON for the phone page (collection "lich", doc <YYYY-Www>)
  len-lich   SLOT (--buffer-id ID | --goi-dang-tay [--thu-muc DIR]) [--nen-tang p,p]   record the scheduling
  da-dang    SLOT [--nen-tang p,p] [--url URL]               record that it went out
  loi        SLOT --ly-do R                 mark failed
  huy        SLOT… [--ly-do R]              drop (prints the unfinished board jobs to drop)
  cong0      PRODUCT (--hoi | --xong --tra-loi "…") [--tuan W]   review: footage asked / Cổng 0 passed for the week
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import json
import os
import re
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import board  # noqa: E402
import eta as eta_mod  # noqa: E402

THU = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
THU_VI = {"T2": "Thứ 2", "T3": "Thứ 3", "T4": "Thứ 4", "T5": "Thứ 5", "T6": "Thứ 6", "T7": "Thứ 7", "CN": "Chủ nhật"}
STATUSES = ("ke-hoach", "da-duyet", "dang-lam", "cho-duyet-video", "da-len-lich", "da-dang", "loi", "bo")
STATUS_VI = {"ke-hoach": "Kế hoạch", "da-duyet": "Đã duyệt", "dang-lam": "Đang làm", "cho-duyet-video": "Chờ duyệt video",
             "da-len-lich": "Đã lên lịch", "da-dang": "Đã đăng", "loi": "Lỗi", "bo": "Bỏ"}
FINAL = {"da-dang", "bo"}
LOCKED = {"dang-lam", "cho-duyet-video", "da-len-lich", "da-dang"}  # content can't change without --ep
MODES = {"gon": "Gọn", "kol": "KOL", "review": "Review"}
# Stages done once per product (research, teardown) or per character (bible) before the week, not per slot.
# review: facts and trend once per product; audit and shot-plan once per product per week, at its one Cổng 0 (cong0).
WEEKLY_SKIP = {"gon": ["research", "trend", "teardown"], "kol": ["bible", "facts"],
               "review": ["facts", "trend", "audit", "shot-plan"]}
CONG0_VI = {"chua-hoi": "chưa hỏi tài nguyên", "da-hoi": "chờ bạn gửi tài nguyên", "xong": "đã có tài nguyên"}
FIELDS = ("sanPham", "tenSanPham", "link", "cheDo", "nhanVat", "goc", "hook", "yTuongCaption", "nenTang", "gio", "ngay",
          "nguon", "creditDuKien", "ghiChu")
CONTENT = ("sanPham", "tenSanPham", "link", "cheDo", "nhanVat", "goc", "hook", "yTuongCaption", "nenTang", "gio", "ngay",
           "nguon")
INHERIT = ("sanPham", "tenSanPham", "link", "cheDo", "nhanVat", "goc", "hook")  # a cut slot copies these from its source
FALLBACK = {"lich_khung_gio": ["12:00", "19:30", "21:15"], "bai_moi_ngay": 3, "lich_han_gio": "18:00",
            "lich_gio_cong4": "20:00", "duyet_hang_ngay": True,
            "nen_tang_mac_dinh": ["tiktok", "facebook", "instagram", "threads"]}
DU_PHONG_PHUT = 60  # safety margin before the deadline
PHONE = {"collection": "lich"}  # phone page contract: skills/phong/references/van-hanh.md
AI_NHAC = "Nhớ bật nhãn AI trên nền tảng"


class LichError(Exception):
    pass


# ---------------------------------------------------------------- settings, time, files

def _config_defaults() -> dict:
    """CONFIG_DEFAULTS of scripts/common/phong_paths.py, read without importing it (its import sets env vars)."""
    try:
        src = (Path(__file__).resolve().parent / "common" / "phong_paths.py").read_text(encoding="utf-8")
        for node in ast.parse(src).body:
            if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "CONFIG_DEFAULTS" for t in node.targets):
                return ast.literal_eval(node.value)
    except (OSError, SyntaxError, ValueError):
        pass
    return {}


def _bool(v) -> bool:
    if isinstance(v, str):
        return v.strip().lower() not in ("", "0", "false", "off", "khong", "không", "no")
    return bool(v)


def settings(home=None, week: dict | None = None) -> dict:
    """Weekly settings: week overrides > .phong/config.json > CONFIG_DEFAULTS > built-in fallback."""
    keys = list(FALLBACK) + ["max_products"]
    c = dict(FALLBACK, max_products=board.MAX_PRODUCTS)
    for src in (_config_defaults(), board.read_config(home), (week or {}).get("caiDat") or {}):
        c.update({k: v for k, v in src.items() if k in keys and v is not None})
    c["duyet_hang_ngay"] = _bool(c["duyet_hang_ngay"])
    c["max_products"] = int(c.get("max_products") or board.MAX_PRODUCTS)
    return c


_now = board._now
_iso = board._iso
_dt = board._dt


def _hhmm(s: str) -> str:
    m = re.fullmatch(r"\s*(\d{1,2})[:hH](\d{2})\s*", str(s))
    if not m or int(m.group(1)) > 23 or int(m.group(2)) > 59:
        raise LichError(f"Giờ '{s}' không đúng dạng HH:MM.")
    return f"{int(m.group(1)):02d}:{m.group(2)}"


def _at(d: date, hhmm: str) -> datetime:
    h, m = map(int, _hhmm(hhmm).split(":"))
    return datetime(d.year, d.month, d.day, h, m).astimezone()


def week_id(d: date) -> str:
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def norm_week(s: str) -> str:
    m = re.fullmatch(r"\s*(\d{4})-?[wW](\d{1,2})\s*", str(s))
    if not m:
        raise LichError(f"Tuần '{s}' phải có dạng 2026-W50.")
    wid = f"{m.group(1)}-W{int(m.group(2)):02d}"
    week_monday(wid)
    return wid


def week_monday(wid: str) -> date:
    y, w = wid.split("-W")
    try:
        return date.fromisocalendar(int(y), int(w), 1)
    except ValueError:
        raise LichError(f"Không có tuần {wid}.")


def lich_dir(home=None) -> Path:
    return board.phong_dir(home) / "lich"


def week_path(wid: str, home=None) -> Path:
    return lich_dir(home) / f"{wid}.json"


def load_week(wid: str, home=None) -> dict:
    p = week_path(wid, home)
    if not p.exists():
        raise LichError(f"Chưa có lịch tuần {wid} (chạy lich_tuan.py tao).")
    return json.loads(p.read_text(encoding="utf-8-sig"))


def save_week(week: dict, home=None) -> None:
    p = week_path(week["tuan"], home)
    p.parent.mkdir(parents=True, exist_ok=True)
    week["capNhat"] = _iso(_now())
    week["slots"].sort(key=lambda s: (s["luc"], s["id"]))
    tmp = p.with_name(f"{p.stem}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(week, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    for i in range(20):
        try:
            os.replace(tmp, p)
            return
        except PermissionError:  # Windows: a reader has the file open for a moment
            time.sleep(0.05 * (i + 1))
    os.replace(tmp, p)


def week_ids(home=None) -> list[str]:
    d = lich_dir(home)
    if not d.is_dir():
        return []
    out = []
    for p in d.glob("*.json"):
        with contextlib.suppress(LichError):
            out.append(norm_week(p.stem))
    return sorted(set(out))


def default_week(home=None) -> str:
    """This week if it has a file, else the nearest later week that has one, else this week."""
    this = week_id(_now().date())
    ids = week_ids(home)
    if this in ids:
        return this
    later = [w for w in ids if w > this]
    return later[0] if later else this


def active_week_ids(home=None) -> list[str]:
    """Weeks that end yesterday or later (a Monday slot depends on Sunday's work of the week before)."""
    cut = _now().date() - timedelta(days=1)
    return [w for w in week_ids(home) if week_monday(w) + timedelta(days=6) >= cut]


@contextlib.contextmanager
def open_weeks(home=None, ids=None):
    """Lock, load the weeks (sync their slots with the board), yield {wid: week}, save on success."""
    with board._lock(home, name="lich.lock"):
        weeks = {w: load_week(w, home) for w in (ids if ids is not None else active_week_ids(home))}
        sync_board(weeks, home)
        yield weeks
        for w in weeks.values():
            save_week(w, home)


# ---------------------------------------------------------------- slots

def _slot_ref(week: dict, s: dict) -> str:
    return f"{week['tuan']}/{s['id']}"


def _platforms(p) -> list[str]:
    plats = board._platform_list(p)
    bad = [x for x in plats if x not in board.PLATFORMS]
    if bad:
        raise LichError(f"Nền tảng không rõ: {', '.join(bad)} (chỉ {', '.join(board.PLATFORMS)}).")
    return list(dict.fromkeys(plats))


def _new_slot(day: date, idx: int, gio: str, plats: list[str], now: datetime) -> dict:
    thu = THU[day.weekday()]
    return {"id": f"{thu}-{idx}", "ngay": day.isoformat(), "thu": thu, "gio": gio, "luc": _iso(_at(day, gio)),
            "nenTang": list(plats), "sanPham": None, "tenSanPham": None, "link": None, "cheDo": None, "nhanVat": None,
            "goc": None, "hook": None, "yTuongCaption": None, "creditDuKien": None, "creditDaDung": 0, "ghiChu": None,
            "trangThai": "ke-hoach", "jobs": [], "runSlug": None, "duyet": None, "videoDuyet": None, "dang": {},
            "nguon": None, "ket": None, "buoc": None, "xongDuKien": None, "videoXong": False,
            "lichSu": [{"luc": _iso(now), "su": "tao"}]}


def find_slot(weeks: dict, ref: str, default_wid: str | None = None) -> tuple[dict, dict]:
    wid, _, sid = str(ref).rpartition("/")
    wid = norm_week(wid) if wid else default_wid
    if not wid or wid not in weeks:
        raise LichError(f"Không có lịch tuần {wid or '?'} cho bài '{ref}'.")
    week = weeks[wid]
    for s in week["slots"]:
        if s["id"].lower() == sid.strip().lower():
            return week, s
    raise LichError(f"Tuần {wid} không có bài '{sid}'.")


def _log(s: dict, su: str, **extra) -> None:
    s.setdefault("lichSu", []).append({"luc": _iso(_now()), "su": su, **extra})
    del s["lichSu"][:-30]


def _filled(s: dict) -> bool:
    return bool(s.get("sanPham") and s.get("cheDo") and s.get("nenTang"))


def deadline(s: dict, cfg: dict) -> datetime:
    """The video must be ready the evening before the slot, at lich_han_gio."""
    return _at(date.fromisoformat(s["ngay"]) - timedelta(days=1), cfg["lich_han_gio"])


def cong4_time(s: dict, cfg: dict) -> datetime:
    return _at(date.fromisoformat(s["ngay"]) - timedelta(days=1), cfg["lich_gio_cong4"])


def cuts_of(week: dict, s: dict) -> list[dict]:
    """The slots that post other platforms' cuts of this slot's video."""
    ref = _slot_ref(week, s)
    return [x for x in week["slots"] if x.get("nguon") == ref]


def review_products(week: dict) -> dict[str, list[str]]:
    """Review products of the week and their live slots (cut slots included)."""
    out: dict[str, list[str]] = {}
    for s in week["slots"]:
        if s.get("cheDo") == "review" and s.get("sanPham") and s["trangThai"] not in FINAL:
            out.setdefault(s["sanPham"], []).append(s["id"])
    return out


def cong0_state(week: dict, s_or_sp) -> str:
    sp = s_or_sp if isinstance(s_or_sp, str) else s_or_sp.get("sanPham")
    return ((week.get("taiNguyen") or {}).get(sp) or {}).get("trangThai", "chua-hoi")


def cong0(week: dict, sp: str, asked: bool = False, done: bool = False, answer: str = "") -> dict:
    """The week's one Cổng 0 · Tài nguyên of a review product: asked (--hoi) or passed (--xong)."""
    sp = board._slugify(sp)
    slots = review_products(week).get(sp)
    if not slots:
        raise LichError(f"Tuần {week['tuan']} không có bài review nào của '{sp}'.")
    if asked == done:
        raise LichError("cong0 cần đúng một trong hai: --hoi hoặc --xong.")
    rec = week.setdefault("taiNguyen", {}).setdefault(sp, {"trangThai": "chua-hoi", "hoiLuc": None, "xongLuc": None,
                                                           "traLoi": None})
    now = _iso(_now())
    if asked:
        rec.update(trangThai="da-hoi", hoiLuc=now)
    else:
        rec.update(trangThai="xong", xongLuc=now, traLoi=answer or rec.get("traLoi"))
    return {"tuan": week["tuan"], "sanPham": sp, "cong0": rec, "slots": slots}


def run_slug(s: dict) -> str | None:
    """Board slug and run folder name of a slot: <product>-<ddmm>-<n>, e.g. mien-ga-0712-1."""
    if not s.get("sanPham"):
        return None
    d = date.fromisoformat(s["ngay"])
    return f"{s['sanPham']}-{d.day:02d}{d.month:02d}-{s['id'].split('-')[-1]}"


# ---------------------------------------------------------------- commands: tao, dien, duyet

def create_week(home=None, tuan=None, tu_ngay=None, nen_tang=None, gio=None, bai_moi_ngay=None, ngan_sach=None,
                han_gio=None, duyet_hang_ngay=None, overwrite=False) -> tuple[dict, int]:
    now = _now()
    if tuan:
        wid = norm_week(tuan)
    elif tu_ngay:
        wid = week_id(date.fromisoformat(tu_ngay))
    else:
        wid = week_id(now.date() + timedelta(days=7))
    plats = _platforms(nen_tang if nen_tang else settings(home)["nen_tang_mac_dinh"])
    if not plats:
        raise LichError("Cần ít nhất một nền tảng (--nen-tang tiktok,facebook).")
    over = {}
    if han_gio:
        over["lich_han_gio"] = _hhmm(han_gio)
    if duyet_hang_ngay is not None:
        over["duyet_hang_ngay"] = _bool(duyet_hang_ngay)
    cfg = settings(home, {"caiDat": over})
    times = sorted({_hhmm(t) for t in (board._platform_list(gio) if isinstance(gio, str) else (gio or cfg["lich_khung_gio"]))})
    n = int(bai_moi_ngay or cfg["bai_moi_ngay"])
    if n < 1 or n > len(times):
        raise LichError(f"Cần {n} bài mỗi ngày nhưng chỉ có {len(times)} khung giờ ({', '.join(times)}). Thêm --gio.")
    times = times[:n]
    with board._lock(home, name="lich.lock"):
        p = week_path(wid, home)
        if p.exists():
            old = load_week(wid, home)
            busy = [s["id"] for s in old["slots"] if s["trangThai"] in LOCKED]
            if not overwrite:
                raise LichError(f"Đã có lịch tuần {wid}. Dùng --ghi-de để tạo lại (mất kế hoạch cũ).")
            if busy:
                raise LichError(f"Tuần {wid} có bài đang làm hoặc đã lên lịch ({', '.join(busy)}): không ghi đè.")
        mon = week_monday(wid)
        slots, skipped = [], 0
        for k in range(7):
            day = mon + timedelta(days=k)
            for idx, t in enumerate(times, 1):
                if _at(day, t) <= now:
                    skipped += 1
                    continue
                slots.append(_new_slot(day, idx, t, plats, now))
        week = {"version": 1, "tuan": wid, "tuNgay": mon.isoformat(), "denNgay": (mon + timedelta(days=6)).isoformat(),
                "nenTang": plats, "khungGio": times, "caiDat": over, "sanPham": [], "ghiChu": None,
                "nganSach": {"credit": ngan_sach, "daDuyet": False, "duyetLuc": None},
                "duyet": {"lichSu": []}, "slots": slots, "taoLuc": _iso(now), "capNhat": None}
        save_week(week, home)
    return week, skipped


def _coerce(field: str, v, week: dict):
    if v is None:
        return None
    if field == "sanPham":
        return board._slugify(str(v))
    if field == "cheDo":
        v = str(v).strip().lower()
        if v not in MODES:
            raise LichError(f"cheDo phải là gon, kol hoặc review, không phải '{v}'.")
        return v
    if field == "nenTang":
        plats = _platforms(v)
        if not plats:
            raise LichError("nenTang không được trống.")
        off = [x for x in plats if x not in week["nenTang"]]
        if off:
            raise LichError(f"Tuần {week['tuan']} không đăng {', '.join(off)} (nền tảng của tuần: "
                            f"{', '.join(week['nenTang'])}). Tạo lại tuần với --nen-tang có {off[0]}.")
        return plats
    if field == "gio":
        return _hhmm(v)
    if field == "ngay":
        d = date.fromisoformat(str(v))
        if week_id(d) != week["tuan"]:
            raise LichError(f"Ngày {v} không thuộc tuần {week['tuan']}.")
        return d.isoformat()
    if field == "nguon":
        wid, _, sid = str(v).rpartition("/")
        if wid and norm_week(wid) != week["tuan"]:
            raise LichError(f"nguon {v}: bài nguồn phải cùng tuần {week['tuan']}.")
        src = find_slot({week["tuan"]: week}, sid, week["tuan"])[1]
        if src.get("nguon"):
            raise LichError(f"nguon {v}: bài {src['id']} cũng là bản cắt; chỉ trỏ tới bài gốc.")
        return _slot_ref(week, src)
    if field == "creditDuKien":
        return float(v) if float(v) != int(float(v)) else int(float(v))
    return str(v).strip() or None


def fill_week(week: dict, data, force: bool = False) -> dict:
    """Apply the conductor's JSON: {"slots": [...], "nganSach": N, "sanPham": [...], "ghiChu": "..."} or a list.
    A slot item names "id" to change that slot, or "ngay" + "gio" (no id) to add one."""
    now = _now()
    items = data.get("slots", []) if isinstance(data, dict) else list(data or [])
    if isinstance(data, dict):
        if "nganSach" in data:
            new = data["nganSach"]
            if new != week["nganSach"].get("credit"):
                week["nganSach"].update(credit=new, daDuyet=False, duyetLuc=None)
        if "sanPham" in data:
            week["sanPham"] = data["sanPham"]
        if "ghiChu" in data:
            week["ghiChu"] = data["ghiChu"]
    changed, added, reset = [], [], []
    for it in items:
        if not isinstance(it, dict):
            raise LichError("Mỗi bài trong 'slots' phải là một object.")
        sid = it.get("id")
        if sid:
            _, s = find_slot({week["tuan"]: week}, str(sid).split("/")[-1], week["tuan"])
        else:
            if not (it.get("ngay") and it.get("gio")):
                raise LichError("Bài mới cần 'ngay' và 'gio' (hoặc 'id' của bài có sẵn).")
            day = date.fromisoformat(_coerce("ngay", it["ngay"], week))
            thu = THU[day.weekday()]
            idx = max([int(x["id"].split("-")[1]) for x in week["slots"] if x["thu"] == thu] + [0]) + 1
            s = _new_slot(day, idx, _hhmm(it["gio"]), it.get("nenTang") and _coerce("nenTang", it["nenTang"], week)
                          or week["nenTang"], now)
            week["slots"].append(s)
            added.append(s["id"])
        vals = {k: _coerce(k, it[k], week) for k in FIELDS if k in it}
        diff = {k: v for k, v in vals.items() if s.get(k) != v}
        content = [k for k in diff if k in CONTENT]
        if content and s["trangThai"] in LOCKED and not force:
            raise LichError(f"Bài {s['id']} đang {STATUS_VI[s['trangThai']].lower()}: đổi {', '.join(content)} "
                            "cần --ep (và làm lại video).")
        s.update(diff)
        if "gio" in diff or "ngay" in diff:
            d = date.fromisoformat(s["ngay"])
            s["thu"], s["luc"] = THU[d.weekday()], _iso(_at(d, s["gio"]))
        if diff and s["id"] not in added:
            changed.append(s["id"])
        if content and s["trangThai"] in ("da-duyet", "loi", "bo"):
            s.update(trangThai="ke-hoach", duyet=None)
            reset.append(s["id"])
        if diff:
            _log(s, "doi" if s["id"] not in added else "them", truong=sorted(diff))
    for s in week["slots"]:  # cut slots follow their source's content
        if not s.get("nguon"):
            continue
        src = find_slot({week["tuan"]: week}, s["nguon"], week["tuan"])[1]
        if src["id"] == s["id"] or src["luc"] >= s["luc"]:
            raise LichError(f"Bài {s['id']}: bài nguồn {src['id']} phải đăng trước nó.")
        diff = {f: src.get(f) for f in INHERIT if s.get(f) != src.get(f)}
        if diff and s["trangThai"] in LOCKED and not force:
            raise LichError(f"Bài {s['id']} (bản cắt của {src['id']}) đang {STATUS_VI[s['trangThai']].lower()}: "
                            "đổi bài nguồn cần --ep.")
        s.update(diff)
        if diff and s["trangThai"] in ("da-duyet", "loi") and s["id"] not in reset:
            s.update(trangThai="ke-hoach", duyet=None)
            reset.append(s["id"])
        if diff and s["id"] not in changed + added:
            changed.append(s["id"])
    return {"tuan": week["tuan"], "doi": changed, "them": added, "veKeHoach": reset}


def _select(week: dict, refs=None, all_=False, day=None) -> list[dict]:
    if all_:
        return list(week["slots"])
    if day:
        d = _day_arg(day).isoformat()
        out = [s for s in week["slots"] if s["ngay"] == d]
        if not out:
            raise LichError(f"Tuần {week['tuan']} không có bài nào ngày {d}.")
        return out
    if not refs:
        raise LichError("Cần --tat-ca, --ngay hoặc danh sách bài (vd T2-1 T3-2).")
    return [find_slot({week["tuan"]: week}, r.split("/")[-1], week["tuan"])[1] for r in refs]


def approve(week: dict, refs=None, all_=False, day=None, answer: str = "", video: bool = False) -> dict:
    """Plan approval (ke-hoach/loi -> da-duyet), or with video=True Cổng 4 for slots waiting with a finished video."""
    now = _now()
    picked = _select(week, refs, all_, day)
    explicit = bool(refs) and not all_ and not day
    done, skipped = [], []
    for s in picked:
        if video:
            ok = s["trangThai"] == "cho-duyet-video" or (s["trangThai"] == "dang-lam" and s.get("videoXong"))
        else:
            ok = s["trangThai"] in ("ke-hoach", "loi") and _filled(s)
        if not ok:
            why = (STATUS_VI[s["trangThai"]] if (video or s["trangThai"] not in ("ke-hoach", "loi"))
                   else "chưa soạn xong (thiếu sản phẩm, cách làm hoặc nền tảng)")
            if explicit:
                raise LichError(f"Bài {s['id']} không duyệt được: {why}.")
            skipped.append({"id": s["id"], "lyDo": why})
            continue
        rec = {"luc": _iso(now), "traLoi": answer}
        if video:
            s["videoDuyet"] = rec
            _log(s, "duyet-video", traLoi=answer)
        else:
            s.update(trangThai="da-duyet", duyet=rec)
            _log(s, "duyet", traLoi=answer)
        done.append(s["id"])
    scope = "tuan" if all_ else (f"ngay:{_day_arg(day).isoformat()}" if day else "bai")
    week["duyet"]["lichSu"].append({"luc": _iso(now), "loai": "video" if video else "ke-hoach", "phamVi": scope,
                                    "slots": done, "traLoi": answer})
    if all_ and not video and week["nganSach"].get("credit") is not None:
        week["nganSach"].update(daDuyet=True, duyetLuc=_iso(now))
    return {"tuan": week["tuan"], "loai": "video" if video else "ke-hoach", "duyet": done, "boQua": skipped}


# ---------------------------------------------------------------- board sync, deadlines

def sync_board(weeks: dict, home=None) -> None:
    """Read the board: current step, finish estimate, blockers; a posting job at Cổng 4 -> cho-duyet-video."""
    if not board.board_path(home).exists():
        return
    slots = [s for w in weeks.values() for s in w["slots"]
             if s.get("jobs") and s["trangThai"] in ("dang-lam", "cho-duyet-video", "da-len-lich")]
    if not slots:
        return
    st = board.load(home)
    by_id = {j["id"]: j for j in st["jobs"]}
    proj = board.project(st, home)
    now = _now()
    for s in slots:
        mine = set(s.get("nenTang") or [])
        js = [by_id[i] for i in s["jobs"] if i in by_id and (not by_id[i].get("platforms") or mine & set(by_id[i]["platforms"]))]
        if not js:  # archived from the board after it finished
            continue
        at4 = [j for j in js if j["status"] == "waiting_gate" and str(j.get("gate") or "").startswith("Cổng 4")]
        busy = [j for j in js if j["status"] in ("running", "queued", "blocked")]
        blocked = [j for j in js if j["status"] == "blocked"]
        s["videoXong"] = not busy and all(j["status"] == "done" or j.get("workDone") for j in js)
        s["ket"] = "; ".join(f"{j['stageLabel']}: {j.get('note') or 'kẹt'}" for j in blocked) or None
        ends = [proj[j["id"]][1] for j in js if j["id"] in proj]
        dones = [_dt(j.get("finishedWorkAt")) or _dt(j.get("finishedAt")) for j in js if j["status"] == "done"]
        dones = [d for d in dones if d]
        end = max(ends) if ends else (max(dones) if dones else None)
        s["xongDuKien"] = _iso(end) if end else None
        running = [j for j in js if j["status"] == "running"]
        if running:
            s["buoc"] = "; ".join(f"{board.AGENTS[j['agent']]['label']} · {j['stageLabel']} "
                                  f"{board._progress(j, now) or 0}%" for j in running)
        elif at4:
            s["buoc"] = "Video xong, chờ Cổng 4"
        elif blocked:
            s["buoc"] = "Kẹt: " + s["ket"]
        elif busy:
            first = min(busy, key=lambda j: j.get("seq", 0))
            s["buoc"] = f"Chờ lượt: {first['stageLabel']}"
        else:
            s["buoc"] = "Video xong"
        if s["trangThai"] == "dang-lam" and at4:
            s["trangThai"] = "cho-duyet-video"
            _log(s, "video-xong")
        elif s["trangThai"] == "cho-duyet-video" and not at4 and busy and not s.get("videoDuyet"):
            s["trangThai"] = "dang-lam"  # sent back for changes
            _log(s, "lam-lai")


def chain_minutes(mode: str, plats, home=None, rows=None) -> float:
    """ETA of a slot's own board flow (FLOWS minus the once-per-product stages), per-platform stages once per platform
    (plats: the platform names, or a count; a YouTube Shorts cut is a short re-export)."""
    names = list(plats) if isinstance(plats, (list, tuple)) else None
    n = len(names) if names else max(1, int(plats or 1))
    skip = set(WEEKLY_SKIP[mode])
    total = 0.0
    for step in board.FLOWS[mode]:
        stage, _, _ = board._parse_step(step)
        if stage not in skip:
            total += eta_mod.estimate(stage, mode, n, home, rows=rows, names=names)
    return round(total, 1)


def plan_starts(weeks: dict, home=None, du_phong: float = DU_PHONG_PHUT) -> dict[str, dict]:
    """Latest start of every approved, not yet started slot: backwards from its deadline minus the margin,
    at most max_products slots made at the same time (latest deadline placed first)."""
    rows = eta_mod.load_history(home)
    cands = []
    cap = 1
    for w in weeks.values():
        cfg = settings(home, w)
        cap = max(cap, cfg["max_products"])
        for s in w["slots"]:
            if s["trangThai"] == "da-duyet" and not s.get("jobs") and not s.get("nguon") and _filled(s):
                cands.append((w, s, deadline(s, cfg), chain_minutes(s["cheDo"], make_platforms(w, s), home, rows)))
    if not cands:
        return {}
    far = max(c[2] for c in cands) + timedelta(days=1)
    lanes = [far] * cap
    out = {}
    for w, s, han, chain in sorted(cands, key=lambda c: (c[2], c[1]["luc"]), reverse=True):
        k = max(range(cap), key=lambda i: lanes[i])
        end = min(han - timedelta(minutes=du_phong), lanes[k])
        start = end - timedelta(minutes=chain)
        lanes[k] = start
        out[_slot_ref(w, s)] = {"batDau": start, "xongChamNhat": end, "han": han, "chuoiPhut": chain}
    return out


def make_platforms(week: dict, s: dict) -> list[str]:
    """Platforms the source slot's production makes: its own plus its approved, unstarted cut slots'."""
    plats = list(s["nenTang"])
    for c in cuts_of(week, s):
        if c["trangThai"] == "da-duyet" and not c.get("jobs"):
            plats += [p for p in c["nenTang"] if p not in plats]
    return plats


def budget(week: dict) -> dict:
    nb = week.get("nganSach") or {}
    spent = sum(float(s.get("creditDaDung") or 0) for s in week["slots"])
    held = sum(max(0.0, float(s.get("creditDuKien") or 0) - float(s.get("creditDaDung") or 0))
               for s in week["slots"] if s["trangThai"] == "dang-lam")
    total = nb.get("credit")
    return {"credit": total, "daDuyet": bool(nb.get("daDuyet")), "daDung": _num(spent), "dangGiu": _num(held),
            "con": _num(float(total) - spent - held) if total is not None else None}


def _num(x: float):
    return int(x) if float(x) == int(x) else round(x, 1)


def plan_command(week: dict, s: dict, cfg: dict) -> str:
    skip = ",".join(WEEKLY_SKIP[s["cheDo"]])
    gates = "4" if cfg["duyet_hang_ngay"] else "none"
    name = (s.get("tenSanPham") or s["sanPham"]).replace('"', "'")
    return (f'python "${{CLAUDE_PLUGIN_ROOT}}/scripts/board.py" plan --slug {run_slug(s)} --product "{name}" '
            f'--mode {s["cheDo"]} --platforms {",".join(make_platforms(week, s))} --skip {skip} --gates {gates} '
            f'--due {_iso(deadline(s, cfg))} --slot {_slot_ref(week, s)}')


def due_report(weeks: dict, home=None, trong_h: float = 0, du_phong: float = DU_PHONG_PHUT) -> dict:
    now = _now()
    starts = plan_starts(weeks, home, du_phong)
    due, upcoming, late, missed, cong4, extra, footage, ask = [], [], [], [], [], [], [], []
    for wid, week in weeks.items():
        for sp, ids in review_products(week).items():
            if cong0_state(week, sp) == "chua-hoi" and any(
                    x["trangThai"] == "da-duyet" for x in week["slots"] if x["id"] in ids):
                ask.append({"tuan": wid, "sanPham": sp, "slots": ids})
    left = {w: budget(week)["con"] for w, week in weeks.items()}
    for wid, week in weeks.items():
        cfg = settings(home, week)
        for s in week["slots"]:
            ref = _slot_ref(week, s)
            luc = _dt(s["luc"])
            base = {"slot": ref, "id": s["id"], "luc": s["luc"], "lucNhan": _clock(luc, now), "sanPham": s.get("sanPham"),
                    "tenSanPham": s.get("tenSanPham"), "cheDo": s.get("cheDo"), "nenTang": s["nenTang"],
                    "trangThai": s["trangThai"], "han": _iso(deadline(s, cfg)), "hanNhan": _clock(deadline(s, cfg), now)}
            if s["trangThai"] in ("da-duyet", "dang-lam", "cho-duyet-video") and luc <= now:
                missed.append({**base, "lyDo": "đã qua giờ đăng"})
                continue
            if s.get("nguon") and s["trangThai"] == "da-duyet" and not s.get("jobs"):
                src = find_slot({wid: week}, s["nguon"], wid)[1]
                if src.get("jobs"):  # source already in production: its run needs this platform's cut added
                    extra.append({**base, "nguon": s["nguon"], "runSlug": src.get("runSlug"),
                                  "themNenTang": [p for p in s["nenTang"] if p not in src["nenTang"]]})
            if ref in starts:
                p = starts[ref]
                row = {**base, "batDau": _iso(p["batDau"]), "batDauNhan": _clock(p["batDau"], now),
                       "chuoiPhut": p["chuoiPhut"], "treMin": max(0, round((now - p["batDau"]).total_seconds() / 60)),
                       "runSlug": run_slug(s), "kemBanCat": [_slot_ref(week, c) for c in cuts_of(week, s)
                                                             if c["trangThai"] == "da-duyet" and not c.get("jobs")],
                       "lenhBoard": plan_command(week, s, cfg)}
                if s["cheDo"] == "review" and cong0_state(week, s) != "xong":
                    row["cong0"] = cong0_state(week, s)
                    if p["batDau"] <= now + timedelta(hours=trong_h):
                        footage.append(row)
                    else:
                        upcoming.append(row)
                elif p["batDau"] <= now + timedelta(hours=trong_h):
                    need = float(s.get("creditDuKien") or 0)
                    con = left[wid]
                    row["duNganSach"] = con is None or need <= con
                    if con is not None and row["duNganSach"]:
                        left[wid] = con - need
                    due.append(row)
                else:
                    upcoming.append(row)
            elif s["trangThai"] in ("dang-lam",):
                end = _dt(s.get("xongDuKien"))
                han = deadline(s, cfg)
                if (end and end > han) or (now > han and not s.get("videoXong")):
                    ref_end = end or now
                    late.append({**base, "xongDuKien": s.get("xongDuKien"),
                                 "treMin": max(0, round((max(ref_end, now) - han).total_seconds() / 60)),
                                 "buoc": s.get("buoc"), "ket": s.get("ket")})
            if s["trangThai"] == "cho-duyet-video" and not s.get("videoDuyet"):
                cong4.append({**base, "cong4": _iso(cong4_time(s, cfg)), "cong4Nhan": _clock(cong4_time(s, cfg), now)})
    due.sort(key=lambda r: r["batDau"])
    upcoming.sort(key=lambda r: r["batDau"])
    return {"luc": _iso(now), "denHan": due, "sapToi": upcoming[:6], "tre": late, "lo": missed, "choCong4": cong4,
            "themBanCat": extra, "choTaiNguyen": footage, "hoiTaiNguyen": ask,
            "nganSach": {w: budget(week) for w, week in weeks.items()}}


# ---------------------------------------------------------------- commands: gan, len-lich, da-dang, loi, huy

def link_slot(week: dict, s: dict, home=None, slug=None, jobs=None, credit=None) -> dict:
    if s["trangThai"] == "ke-hoach":
        raise LichError(f"Bài {s['id']} chưa được duyệt: không làm, không tiêu credit.")
    if s["trangThai"] in FINAL:
        raise LichError(f"Bài {s['id']} đã {STATUS_VI[s['trangThai']].lower()}.")
    ids = list(board._platform_list(jobs)) if jobs else []
    if slug:
        slug = board._slugify(slug)
        st = board.load(home)
        found = [j["id"] for j in st["jobs"] if j["slug"] == slug]
        if not found:
            raise LichError(f"Bảng không có việc nào của '{slug}' (chạy board.py plan trước).")
        ids += found
        s["runSlug"] = slug
    if not ids and credit is None:
        raise LichError("gan cần --slug hoặc --jobs (hoặc --credit).")
    linked = []
    if ids:
        for x in [s] + [c for c in cuts_of(week, s) if c["trangThai"] in ("da-duyet", "loi", "dang-lam")]:
            x["jobs"] = list(dict.fromkeys(list(x.get("jobs") or []) + ids))
            x["runSlug"] = x.get("runSlug") or s.get("runSlug")
            if x["trangThai"] in ("da-duyet", "loi"):
                if x["trangThai"] == "loi":
                    x["ghiChu"] = None  # a retry after an error
                x["trangThai"] = "dang-lam"
            _log(x, "gan", jobs=ids)
            linked.append(x["id"])
    if credit is not None:
        s["creditDaDung"] = _num(float(s.get("creditDaDung") or 0) + float(credit))
        _log(s, "credit", them=credit)
    b = budget(week)
    out = {"slot": _slot_ref(week, s), "trangThai": s["trangThai"], "jobs": s["jobs"], "creditDaDung": s["creditDaDung"],
           "kemBanCat": linked[1:], "nganSach": b}
    if b["con"] is not None and b["con"] < 0:
        out["canhBao"] = f"Vượt ngân sách tuần {abs(b['con'])} credit: dừng chi, hỏi Cổng 2 cho phần vượt."
    return out


def schedule_slot(week: dict, s: dict, home=None, buffer_id=None, manual=False, folder=None, plats=None) -> dict:
    cfg = settings(home, week)
    if s["trangThai"] in ("ke-hoach", "da-duyet", "loi") or s["trangThai"] in FINAL:
        raise LichError(f"Bài {s['id']} đang {STATUS_VI[s['trangThai']].lower()}: chưa có video để lên lịch.")
    if cfg["duyet_hang_ngay"] and not s.get("videoDuyet"):
        raise LichError(f"Bài {s['id']} chưa qua Cổng 4 (bạn chưa duyệt video): không lên lịch.")
    if bool(buffer_id) == bool(manual):
        raise LichError("len-lich cần đúng một trong hai: --buffer-id hoặc --goi-dang-tay.")
    plats = _platforms(plats) if plats else list(s["nenTang"])
    for p in plats:
        if p not in s["nenTang"]:
            raise LichError(f"Bài {s['id']} không đăng trên {p}.")
        rec = {"cach": "buffer", "id": buffer_id} if buffer_id else {"cach": "goi-dang-tay", "thuMuc": folder}
        s.setdefault("dang", {})[p] = {**rec, "lenLichLuc": _iso(_now()), "daDang": None, "url": None}
    if all(p in s["dang"] for p in s["nenTang"]):
        s["trangThai"] = "da-len-lich"
    _log(s, "len-lich", nenTang=plats, cach="buffer" if buffer_id else "goi-dang-tay")
    out = {"slot": _slot_ref(week, s), "trangThai": s["trangThai"], "dang": s["dang"]}
    if _dt(s["luc"]) <= _now():
        out["canhBao"] = "Giờ đăng đã qua: hỏi bạn đăng ngay hay dời giờ."
    return out


def posted_slot(week: dict, s: dict, plats=None, url=None) -> dict:
    plats = _platforms(plats) if plats else list(s["nenTang"])
    for p in plats:
        if p not in (s.get("dang") or {}):
            raise LichError(f"Bài {s['id']} chưa lên lịch trên {p} (chạy len-lich trước).")
        s["dang"][p].update(daDang=_iso(_now()), url=url or s["dang"][p].get("url"))
    if all((s["dang"].get(p) or {}).get("daDang") for p in s["nenTang"]):
        s["trangThai"] = "da-dang"
    _log(s, "da-dang", nenTang=plats)
    return {"slot": _slot_ref(week, s), "trangThai": s["trangThai"], "dang": s["dang"]}


def fail_slot(week: dict, s: dict, reason: str) -> dict:
    if s["trangThai"] in FINAL:
        raise LichError(f"Bài {s['id']} đã {STATUS_VI[s['trangThai']].lower()}.")
    s.update(trangThai="loi", ghiChu=reason)
    _log(s, "loi", lyDo=reason)
    return {"slot": _slot_ref(week, s), "trangThai": "loi", "lyDo": reason}


def drop_slot(week: dict, s: dict, home=None, reason=None) -> dict:
    if s["trangThai"] == "da-dang":
        raise LichError(f"Bài {s['id']} đã đăng: không bỏ được.")
    st = board.load(home) if board.board_path(home).exists() else {"jobs": []}
    alive = [j["id"] for j in st["jobs"] if j["id"] in (s.get("jobs") or []) and j["status"] != "done"]
    buffer_ids = [v.get("id") for v in (s.get("dang") or {}).values() if v.get("cach") == "buffer" and v.get("id")]
    s.update(trangThai="bo", ghiChu=reason or s.get("ghiChu"))
    _log(s, "bo", lyDo=reason)
    cuts = [c["id"] for c in cuts_of(week, s) if c["trangThai"] not in FINAL]
    return {"slot": _slot_ref(week, s), "trangThai": "bo", "boViecBang": alive, "xoaBuffer": buffer_ids,
            "banCatMatNguon": cuts}


# ---------------------------------------------------------------- views

def _clock(dt: datetime | None, now: datetime) -> str:
    if not dt:
        return "-"
    loc = dt.astimezone()
    return loc.strftime("%H:%M") + ("" if loc.date() == now.astimezone().date() else loc.strftime(" %d/%m"))


def _day_arg(s: str) -> date:
    today = _now().date()
    v = str(s).strip().lower()
    if v in ("mai", "ngay-mai", "tomorrow"):
        return today + timedelta(days=1)
    if v in ("hom-nay", "nay", "today"):
        return today
    try:
        return date.fromisoformat(v)
    except ValueError:
        raise LichError(f"Ngày '{s}' phải là YYYY-MM-DD, mai hoặc hom-nay.")


def _plat_short(plats) -> str:
    return ", ".join(plats or []) or "-"


def next_step(s: dict, cfg: dict, starts: dict, ref: str, now: datetime, week: dict | None = None) -> str:
    st = s["trangThai"]
    if st == "da-duyet" and week is not None and s.get("cheDo") == "review" and cong0_state(week, s) != "xong":
        return ("Chờ bạn gửi tài nguyên (Cổng 0, một lần cho cả tuần)" if cong0_state(week, s) == "da-hoi"
                else "Chưa hỏi tài nguyên (Cổng 0)")
    luc = _dt(s["luc"])
    if st in ("da-duyet", "dang-lam", "cho-duyet-video") and luc <= now:
        return "Đã qua giờ đăng: hỏi bạn đăng muộn hay bỏ"
    if st == "ke-hoach":
        return "Chờ bạn duyệt kế hoạch" if _filled(s) else "Chờ soạn nội dung"
    if st == "da-duyet" and s.get("nguon"):
        return f"Bản cắt của {s['nguon'].split('/')[-1]}: làm cùng bài đó"
    if st == "da-duyet":
        p = starts.get(ref)
        if not p:
            return "Chờ xếp lịch làm"
        return (f"Bắt đầu làm lúc {_clock(p['batDau'], now)}" if p["batDau"] > now
                else "Đến hạn làm: phòng bắt đầu ngay")
    if st == "dang-lam":
        txt = s.get("buoc") or "Đang làm"
        end = _dt(s.get("xongDuKien"))
        if end:
            txt += f" · xong dự kiến {_clock(end, now)}"
            if end > deadline(s, cfg):
                txt += f" (trễ hạn {_clock(deadline(s, cfg), now)})"
        return txt
    if st == "cho-duyet-video":
        if s.get("videoDuyet"):
            return "Đã duyệt video, chờ lên lịch"
        return f"Chờ bạn duyệt video (Cổng 4) lúc {_clock(cong4_time(s, cfg), now)}"
    if st == "da-len-lich":
        ways = {v.get("cach") for v in (s.get("dang") or {}).values()}
        if ways == {"buffer"}:
            return f"Buffer sẽ đăng lúc {_clock(luc, now)}"
        if ways == {"goi-dang-tay"}:
            return f"Gói đăng tay, nhắc bạn lúc {_clock(luc, now)}"
        return f"Buffer + gói đăng tay, lúc {_clock(luc, now)}"
    if st == "da-dang":
        return "Đã đăng"
    if st == "loi":
        return f"Lỗi: {s.get('ghiChu') or 'chưa rõ'}"
    return "Đã bỏ"


def waiting_owner(s: dict, week: dict | None = None) -> bool:
    if (week is not None and s.get("cheDo") == "review" and s["trangThai"] == "da-duyet"
            and cong0_state(week, s) == "da-hoi"):
        return True  # waiting for his footage (the week's Cổng 0)
    return (s["trangThai"] == "ke-hoach" and _filled(s)) or (s["trangThai"] == "cho-duyet-video" and not s.get("videoDuyet"))


def week_view(week: dict, home=None, starts: dict | None = None) -> dict:
    now = _now()
    cfg = settings(home, week)
    starts = plan_starts({week["tuan"]: week}, home) if starts is None else starts
    counts = {k: 0 for k in STATUSES}
    days = []
    mon = week_monday(week["tuan"])
    for k in range(7):
        d = mon + timedelta(days=k)
        thu = THU[k]
        rows = []
        for s in [x for x in week["slots"] if x["ngay"] == d.isoformat()]:
            counts[s["trangThai"]] += 1
            ref = _slot_ref(week, s)
            p = starts.get(ref)
            han = deadline(s, cfg)
            end = _dt(s.get("xongDuKien"))
            rows.append({
                "id": s["id"], "ref": ref, "ngay": s["ngay"], "gio": s["gio"], "luc": s["luc"], "nenTang": s["nenTang"],
                "sanPham": s.get("sanPham"), "tenSanPham": s.get("tenSanPham") or s.get("sanPham"), "link": s.get("link"),
                "cheDo": s.get("cheDo"), "cheDoNhan": MODES.get(s.get("cheDo") or "", "-"), "nhanVat": s.get("nhanVat"),
                "goc": s.get("goc"), "hook": s.get("hook"), "yTuongCaption": s.get("yTuongCaption"),
                "trangThai": s["trangThai"], "trangThaiNhan": STATUS_VI[s["trangThai"]],
                "buocTiep": next_step(s, cfg, starts, ref, now, week), "buoc": s.get("buoc"), "ket": s.get("ket"),
                "cong0": cong0_state(week, s) if s.get("cheDo") == "review" else None,
                "han": _iso(han), "hanNhan": _clock(han, now),
                "batDau": _iso(p["batDau"]) if p else None, "batDauNhan": _clock(p["batDau"], now) if p else None,
                "xongDuKien": s.get("xongDuKien"),
                "treMin": max(0, round((end - han).total_seconds() / 60)) if end else 0,
                "cong4": _iso(cong4_time(s, cfg)), "videoDuyet": bool(s.get("videoDuyet")),
                "choBan": waiting_owner(s, week), "jobs": s.get("jobs") or [], "runSlug": s.get("runSlug") or run_slug(s),
                "nguon": s.get("nguon"),
                "creditDuKien": s.get("creditDuKien"), "creditDaDung": s.get("creditDaDung") or 0,
                "dang": s.get("dang") or {}, "ghiChu": s.get("ghiChu")})
        days.append({"ngay": d.isoformat(), "thu": thu, "nhan": f"{THU_VI[thu]} · {d.strftime('%d/%m')}",
                     "homNay": d == now.date(), "slots": rows})
    filled = [s for s in week["slots"] if s["trangThai"] != "bo"]
    approved = [s for s in filled if s["trangThai"] not in ("ke-hoach",)]
    last = (week["duyet"]["lichSu"] or [{}])[-1]
    state = "xong" if filled and len(approved) == len(filled) else ("mot-phan" if approved else "chua")
    return {"tuan": week["tuan"], "tuNgay": week["tuNgay"], "denNgay": week["denNgay"], "capNhat": _iso(now),
            "nenTang": week["nenTang"], "coYoutube": "youtube" in week["nenTang"],
            "khungGio": week.get("khungGio"), "duyetHangNgay": cfg["duyet_hang_ngay"],
            "hanGio": cfg["lich_han_gio"], "gioCong4": cfg["lich_gio_cong4"], "nhacAI": AI_NHAC,
            "nganSach": budget(week),
            "duyet": {"trangThai": state, "daDuyet": len(approved), "tong": len(filled), "luc": last.get("luc")},
            "dem": counts, "trangThaiNhan": STATUS_VI, "choBan": sum(waiting_owner(s, week) for s in week["slots"]),
            "taiNguyen": {sp: {"trangThai": cong0_state(week, sp), "nhan": CONG0_VI[cong0_state(week, sp)], "slots": ids}
                          for sp, ids in review_products(week).items()},
            "ngay": days}


def _fmt_credit(x) -> str:
    return "-" if x is None else f"{x:,}".replace(",", ".")


def render(week: dict, home=None) -> str:
    v = week_view(week, home)
    tu, den = date.fromisoformat(v["tuNgay"]), date.fromisoformat(v["denNgay"])
    n = sum(len(d["slots"]) for d in v["ngay"])
    b = v["nganSach"]
    du = v["duyet"]
    head = [f"LỊCH TUẦN {v['tuan']} · {tu.strftime('%d/%m')} – {den.strftime('%d/%m')} · {n} bài · {_plat_short(v['nenTang'])}",
            f"Duyệt kế hoạch: {du['daDuyet']}/{du['tong']} bài"
            + (f" · duyệt video hằng ngày: bật (Cổng 4 lúc {v['gioCong4']} tối hôm trước)" if v["duyetHangNgay"]
               else " · duyệt video hằng ngày: tắt (lên lịch khi kiểm duyệt đạt)"),
            f"Ngân sách: {_fmt_credit(b['credit'])} credit" + (" (đã duyệt)" if b["daDuyet"] else " (chưa duyệt)")
            + f" · đã dùng {_fmt_credit(b['daDung'])} · đang giữ {_fmt_credit(b['dangGiu'])} · còn {_fmt_credit(b['con'])}",
            " · ".join(f"{STATUS_VI[k]} {c}" for k, c in v["dem"].items()),
            f"Hạn video: {v['hanGio']} tối hôm trước giờ đăng. {AI_NHAC}."]
    cols = [("Giờ", 5), ("Nền tảng", 18), ("Sản phẩm (cách làm)", 26), ("Góc · hook", 36), ("Trạng thái", 15),
            ("Bước tiếp", 46)]
    lines = head + ["", "  ".join(board._fit(c, w) for c, w in cols).rstrip(), "  ".join("-" * w for _, w in cols)]
    for d in v["ngay"]:
        if not d["slots"]:
            continue
        lines.append(d["nhan"] + (" (hôm nay)" if d["homNay"] else ""))
        for s in d["slots"]:
            who = s["tenSanPham"] or "-"
            if s.get("nguon"):
                who += f" (cắt từ {s['nguon'].split('/')[-1]})"
            elif s["cheDo"]:
                who += f" ({s['cheDoNhan']}" + (f" · {s['nhanVat']}" if s.get("nhanVat") else "") + ")"
            angle = " · ".join(x for x in (s.get("goc"), s.get("hook")) if x) or "-"
            mark = "!" if s["choBan"] else " "
            cells = [s["gio"], _plat_short(s["nenTang"]), who, angle, mark + s["trangThaiNhan"], s["buocTiep"]]
            lines.append("  ".join(board._fit(c, w) for c, (_, w) in zip(cells, cols)).rstrip())
    lines += ["", "Dấu ! = chờ bạn. Mã bài: T2-1 = thứ 2, khung giờ 1."]
    return "\n".join(lines)


def status_text(weeks: dict, home=None, day: str | None = None) -> str:
    rep = due_report(weeks, home)
    out = []
    for wid, week in weeks.items():
        v = week_view(week, home)
        out.append(f"Lịch tuần {wid}: {sum(len(d['slots']) for d in v['ngay'])} bài · {v['choBan']} chờ bạn · "
                   + ", ".join(f"{STATUS_VI[k].lower()} {c}" for k, c in v["dem"].items() if c) + ".")
        if day:
            d = _day_arg(day).isoformat()
            for dd in v["ngay"]:
                if dd["ngay"] == d:
                    out.append(dd["nhan"] + ":")
                    out += [f"  {s['gio']} {s['id']} {_plat_short(s['nenTang'])} · {s['tenSanPham'] or '-'} · "
                            f"{s['trangThaiNhan']} · {s['buocTiep']}" for s in dd["slots"]] or ["  (không có bài)"]
    for r in rep["denHan"]:
        out.append(f"- Đến hạn làm: {r['slot']} {r['tenSanPham'] or r['sanPham']} (bắt đầu trước {r['batDauNhan']})")
    for r in rep["tre"]:
        out.append(f"- Trễ: {r['slot']} {r['tenSanPham'] or r['sanPham']} trễ {board._dur(r['treMin'])} so với hạn {r['hanNhan']}")
    for r in rep["lo"]:
        out.append(f"- Lỡ giờ: {r['slot']} {r['tenSanPham'] or r['sanPham']} ({STATUS_VI[r['trangThai']]}) {r['lucNhan']}")
    return "\n".join(out) or "Chưa có lịch tuần."


def due_text(rep: dict) -> str:
    out = []
    for r in rep["denHan"]:
        money = "" if r.get("duNganSach", True) else " · KHÔNG ĐỦ NGÂN SÁCH: hỏi Cổng 2"
        late = f" (trễ {board._dur(r['treMin'])})" if r["treMin"] else ""
        out.append(f"ĐẾN HẠN {r['slot']} · {r['tenSanPham'] or r['sanPham']} · {MODES[r['cheDo']]} · "
                   f"{_plat_short(r['nenTang'])} · đăng {r['lucNhan']} · bắt đầu trước {r['batDauNhan']}{late}{money}")
        out.append(f"  {r['lenhBoard']}")
    for r in rep["tre"]:
        out.append(f"TRỄ {r['slot']} · {r['tenSanPham'] or r['sanPham']} · trễ {board._dur(r['treMin'])} so với hạn "
                   f"{r['hanNhan']} · {r.get('buoc') or ''}" + (f" · kẹt: {r['ket']}" if r.get("ket") else ""))
    for r in rep["lo"]:
        out.append(f"LỠ GIỜ {r['slot']} · {r['tenSanPham'] or r['sanPham']} · {STATUS_VI[r['trangThai']]} · giờ đăng {r['lucNhan']}")
    for r in rep["choCong4"]:
        out.append(f"CHỜ CỔNG 4 {r['slot']} · {r['tenSanPham'] or r['sanPham']} · gửi bạn lúc {r['cong4Nhan']}")
    for r in rep["hoiTaiNguyen"]:
        out.append(f"HỎI TÀI NGUYÊN {r['sanPham']} (tuần {r['tuan']}, bài {', '.join(r['slots'])}): một Cổng 0 cho cả tuần, "
                   f"tai_nguyen.py kiem + yeu-cau rồi lich_tuan.py cong0 {r['sanPham']} --hoi")
    for r in rep["choTaiNguyen"]:
        late = f", trễ {board._dur(r['treMin'])}" if r["treMin"] else ""
        out.append(f"CHỜ TÀI NGUYÊN {r['slot']} · {r['tenSanPham'] or r['sanPham']}: đến giờ làm ({r['batDauNhan']}{late}) "
                   f"nhưng Cổng 0 của sản phẩm chưa xong ({CONG0_VI[r['cong0']]})")
    for r in rep["themBanCat"]:
        out.append(f"THÊM BẢN CẮT {r['slot']} ({', '.join(r['nenTang'])}) vào lượt {r['runSlug'] or r['nguon']}: "
                   "board.py add cho nền tảng này rồi gan")
    if not rep["denHan"]:
        nxt = rep["sapToi"][:1]
        out.append("Chưa có bài nào đến hạn làm." + (f" Bài kế tiếp: {nxt[0]['slot']} bắt đầu lúc {nxt[0]['batDauNhan']}."
                                                   if nxt else ""))
    return "\n".join(out)


def hook_line(home=None) -> str | None:
    """One line for the SessionStart hook: the active weeks, what waits, and the reminder to re-create the crons."""
    try:
        ids = [w for w in active_week_ids(home)]
        if not ids:
            return None
        weeks = {w: load_week(w, home) for w in ids}
        live = {w: wk for w, wk in weeks.items() if any(s["trangThai"] not in FINAL for s in wk["slots"])}
        if not live:
            return None
        rep = due_report(live, home)
        wait = sum(waiting_owner(s, wk) for wk in live.values() for s in wk["slots"])
        return (f"Lịch tuần {', '.join(live)}: {wait} bài chờ bạn · {len(rep['denHan'])} đến hạn làm · "
                f"{len(rep['tre'])} trễ · {len(rep['lo'])} lỡ giờ. Cron lịch tuần chỉ sống trong phiên: "
                "tạo lại (skills/phong/references/lich-tuan.md).")
    except Exception as e:  # never break the hook
        return f"Lịch tuần đọc lỗi: {e.__class__.__name__}."


# ---------------------------------------------------------------- cli

def _print(obj) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=1, default=str))


def _read_json(src: str):
    if src == "-":
        return json.loads(sys.stdin.read())
    return json.loads(Path(src).read_text(encoding="utf-8-sig"))


def main(argv=None) -> int:
    board._utf8_stdout()
    ap = argparse.ArgumentParser(prog="lich_tuan.py", description="Lịch tuần của phòng studio")
    ap.add_argument("--home", help="workspace (default: $PHONG_HOME or the current folder)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("tao")
    p.add_argument("--tuan")
    p.add_argument("--tu-ngay")
    p.add_argument("--nen-tang", help="default: config nen_tang_mac_dinh (YouTube Shorts off)")
    p.add_argument("--gio")
    p.add_argument("--bai-moi-ngay", type=int)
    p.add_argument("--ngan-sach", type=float)
    p.add_argument("--han-gio")
    p.add_argument("--duyet-hang-ngay", choices=["on", "off"])
    p.add_argument("--ghi-de", action="store_true")
    p = sub.add_parser("dien")
    p.add_argument("file")
    p.add_argument("--tuan")
    p.add_argument("--ep", action="store_true", help="change a slot already in production")
    p = sub.add_parser("duyet")
    p.add_argument("slots", nargs="*")
    p.add_argument("--tuan")
    p.add_argument("--tat-ca", action="store_true")
    p.add_argument("--ngay")
    p.add_argument("--tra-loi", required=True)
    p.add_argument("--video", action="store_true", help="Cổng 4: approve finished videos for scheduling")
    p = sub.add_parser("den-han")
    p.add_argument("--trong", type=float, default=0, help="also slots due within this many hours")
    p.add_argument("--du-phong", type=float, default=DU_PHONG_PHUT, help="minutes of margin before the deadline")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("gan")
    p.add_argument("slot")
    p.add_argument("--tuan")
    p.add_argument("--slug")
    p.add_argument("--jobs")
    p.add_argument("--credit", type=float)
    for name in ("trang-thai", "render", "export"):
        p = sub.add_parser(name)
        p.add_argument("--tuan")
        if name == "trang-thai":
            p.add_argument("--ngay")
            p.add_argument("--json", action="store_true")
        if name == "export":
            p.add_argument("--out")
            p.add_argument("--artifact-doc", action="store_true")
    p = sub.add_parser("len-lich")
    p.add_argument("slot")
    p.add_argument("--tuan")
    p.add_argument("--buffer-id")
    p.add_argument("--goi-dang-tay", action="store_true")
    p.add_argument("--thu-muc")
    p.add_argument("--nen-tang")
    p = sub.add_parser("da-dang")
    p.add_argument("slot")
    p.add_argument("--tuan")
    p.add_argument("--nen-tang")
    p.add_argument("--url")
    p = sub.add_parser("loi")
    p.add_argument("slot")
    p.add_argument("--tuan")
    p.add_argument("--ly-do", required=True)
    p = sub.add_parser("huy")
    p.add_argument("slots", nargs="+")
    p.add_argument("--tuan")
    p.add_argument("--ly-do")
    p = sub.add_parser("cong0")
    p.add_argument("san_pham")
    p.add_argument("--tuan")
    p.add_argument("--hoi", action="store_true", help="the footage checklist went out")
    p.add_argument("--xong", action="store_true", help="Cổng 0 passed: footage in, gaps decided")
    p.add_argument("--tra-loi", default="")
    a = ap.parse_args(argv)
    home = a.home

    try:
        if a.cmd == "tao":
            week, skipped = create_week(home, a.tuan, a.tu_ngay, a.nen_tang, a.gio, a.bai_moi_ngay,
                                        _num(a.ngan_sach) if a.ngan_sach is not None else None, a.han_gio,
                                        a.duyet_hang_ngay, a.ghi_de)
            _print({"tuan": week["tuan"], "file": str(week_path(week["tuan"], home)), "baiMoi": len(week["slots"]),
                    "boQuaDaQua": skipped, "khungGio": week["khungGio"], "nenTang": week["nenTang"]})
            return 0
        if a.cmd == "den-han":
            if not week_ids(home):
                print("Chưa có lịch tuần.")
                return 0
            with open_weeks(home) as weeks:
                rep = due_report(weeks, home, a.trong, a.du_phong)
            if a.json:
                _print(rep)
            else:
                print(due_text(rep))
            return 0
        wid = norm_week(a.tuan) if getattr(a, "tuan", None) else None
        if a.cmd == "dien":
            data = _read_json(a.file)
            wid = wid or (norm_week(data["tuan"]) if isinstance(data, dict) and data.get("tuan") else default_week(home))
        wid = wid or default_week(home)
        ids = sorted(set(active_week_ids(home)) | {wid})
        if a.cmd in ("trang-thai", "render", "export") and not week_path(wid, home).exists():
            print(f"Chưa có lịch tuần {wid}.")
            return 0
        if not week_path(wid, home).exists():
            raise LichError(f"Chưa có lịch tuần {wid} (chạy lich_tuan.py tao).")
        ids = [w for w in ids if week_path(w, home).exists()]
        with open_weeks(home, ids) as weeks:
            week = weeks[wid]
            if a.cmd == "dien":
                _print(fill_week(week, data, a.ep))
            elif a.cmd == "duyet":
                _print(approve(week, a.slots, a.tat_ca, a.ngay, a.tra_loi, a.video))
            elif a.cmd == "gan":
                w, s = find_slot(weeks, a.slot, wid)
                _print(link_slot(w, s, home, a.slug, a.jobs, a.credit))
            elif a.cmd == "len-lich":
                w, s = find_slot(weeks, a.slot, wid)
                _print(schedule_slot(w, s, home, a.buffer_id, a.goi_dang_tay, a.thu_muc, a.nen_tang))
            elif a.cmd == "da-dang":
                w, s = find_slot(weeks, a.slot, wid)
                _print(posted_slot(w, s, a.nen_tang, a.url))
            elif a.cmd == "loi":
                w, s = find_slot(weeks, a.slot, wid)
                _print(fail_slot(w, s, a.ly_do))
            elif a.cmd == "huy":
                out = []
                for ref in a.slots:
                    w, s = find_slot(weeks, ref, wid)
                    out.append(drop_slot(w, s, home, a.ly_do))
                _print(out)
            elif a.cmd == "cong0":
                _print(cong0(week, a.san_pham, a.hoi, a.xong, a.tra_loi))
            elif a.cmd == "render":
                print(render(week, home))
            elif a.cmd == "trang-thai":
                if a.json:
                    v = week_view(week, home)
                    if a.ngay:
                        d = _day_arg(a.ngay).isoformat()
                        v["ngay"] = [x for x in v["ngay"] if x["ngay"] == d]
                    _print(v)
                else:
                    print(status_text({wid: week}, home, a.ngay))
            elif a.cmd == "export":
                payload = week_view(week, home)
                if a.artifact_doc:
                    payload = {"collection": PHONE["collection"], "doc_id": wid, "data": payload}
                data = json.dumps(payload, ensure_ascii=False, indent=1)
                if a.out:
                    Path(a.out).write_text(data, encoding="utf-8", newline="\n")
                    print(a.out)
                else:
                    print(data)
        return 0
    except (LichError, board.BoardError) as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
