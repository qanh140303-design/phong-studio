#!/usr/bin/env python3
"""Tài nguyên of a faceless product review (mode `review`): inventory, contact sheets, shot tags, the match
against the script's shot list, and the Vietnamese messages for the owner (checklist, gaps + Cổng 0, reminders).

Stdlib only. ffprobe / ffmpeg are used when found (the `ffmpeg` folder in .phong/config.json first, then PATH);
without them the inventory keeps file sizes and photo sizes only, and contact sheets are skipped.
Design: skills/phong/references/review.md. Shot list format: skills/bien-kich/references/review-khong-mat.md.

Folders (workspace = --home, else $PHONG_HOME, else the nearest folder at or above cwd with .phong/, else cwd):
  san-pham/<slug>/tai-nguyen/            the owner's own videos and photos (any subfolders)  -> source "owner"
  san-pham/<slug>/tai-nguyen/anh-san/    listing / maker photos the owner forwarded           -> source "san"
  san-pham/<slug>/tai-nguyen/_ai/        generated gap shots, named <shot>-<flow|higgsfield>-v<N>.<ext>
  san-pham/<slug>/tai-nguyen/_contact/   contact sheets made by `contact`
  san-pham/<slug>/tai-nguyen.json        the state kept by this script (inventory, tags, match, asks)
Other folders whose names start with "_" are skipped.

Commands (exit 0 ok, 2 bad input):
  kiem <slug> [--nganh N] [--ten "Tên"]            inventory -> tai-nguyen.json (earlier tags are kept)
  contact <slug> [file ...] [--khung 12]           one contact sheet per video -> tai-nguyen/_contact/
  tag <slug> <file> <loai ...> [--doan 0-8] [--tot 1-3] [--loi co-mat,hang-khac,rung,toi,mo]
                                [--cat-duoc] [--nguon owner|san|flow|higgsfield|ai] [--ghi-chu "..."]
                                [--them]           --them adds the types to that segment instead of replacing them
  tag <slug> <file> --xoa [--doan 0-8]             remove tags (one segment, or all)
  khop <slug> [shot-list.json] [--json]            match tagged assets to the shot list; prints the gaps; saved
  yeu-cau <slug> [--kieu auto|checklist|thieu] [--nganh N] [--ghi]    the message for the owner
  nhac <slug> [--ghi] [--json]                     is a reminder due? prints the one-line push text
  chon <slug> <quay-them|flow|higgsfield|dang-co> [--canh S03,S05]    record the owner's Cổng 0 answer
  loai                                             list the shot types and categories
Shot types: hook, mo-hop, can-chat-lieu, dang-dung, ket-qua-that, bao-bi, gia-cta, b-roll.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------- vocabulary

# ai: may be generated to fill a gap (never ket-qua-that, never bao-bi: AI garbles labels; gia-cta is built in the edit).
# route: the generator suggested for that shot type (skills/san-xuat-hinh/references/review-bu-canh.md).
LOAI = {
    "hook":          {"ten": "Cảnh mở đầu (hook)", "ai": True,  "route": "higgsfield", "bat_buoc": True},
    "mo-hop":        {"ten": "Mở hộp / mở gói",    "ai": True,  "route": "flow",       "bat_buoc": True},
    "can-chat-lieu": {"ten": "Cận chất liệu",      "ai": True,  "route": "higgsfield", "bat_buoc": True},
    "dang-dung":     {"ten": "Đang dùng",          "ai": True,  "route": "flow",       "bat_buoc": True},
    "ket-qua-that":  {"ten": "Kết quả thật",       "ai": False, "route": None,         "bat_buoc": True},
    "bao-bi":        {"ten": "Bao bì",             "ai": False, "route": None,         "bat_buoc": True},
    "gia-cta":       {"ten": "Giá + kêu gọi mua",  "ai": False, "route": None,         "bat_buoc": True},
    "b-roll":        {"ten": "Cảnh phụ (b-roll)",  "ai": True,  "route": "flow",       "bat_buoc": False},
}
NGUON = ("owner", "san", "flow", "higgsfield", "ai")
NGUON_AI = {"flow", "higgsfield", "ai"}
LOI_CHAN = {"co-mat", "hang-khac"}          # blocks use unless the segment is tagged --cat-duoc (crop or cover fixes it)
LOI = {"co-mat": "lộ mặt", "hang-khac": "có nhãn hãng khác", "rung": "rung", "toi": "thiếu sáng", "mo": "mờ nét"}
PHUONG_AN = {
    "quay-them":  "Tôi quay thêm",
    "flow":       "Dựng bằng Flow",
    "higgsfield": "Dựng bằng Higgsfield",
    "dang-co":    "Làm với cái đang có",
}

# Credit estimates per missing shot. Sources (12/2026): Flow prices in skills/flow-browser/references/flow-ui.md §3
# (Omni 1.2 Flash 24 credits per 8 s clip; Nano Banana 2.1 start image 0); Higgsfield prices in
# skills/san-xuat-hinh/references/higgsfield-api.md (Seedream 5.5 edit 1.5 per image; Kling std 720p about 1.7 credits/s);
# money rate in skills/phong/references/van-hanh.md "Costs" (about US$0.0625 per Higgsfield credit).
# Override any of them with "gia_credit" in .phong/config.json.
GIA_MAC_DINH = {"flow_clip": 24.0, "flow_anh": 0.0, "higgs_anh": 1.5, "higgs_giay": 1.7,
                "usd_moi_credit_higgs": 0.0625, "lam_lai": 1}

MEO_CHUNG = [
    "Quay dọc 9:16 (dựng điện thoại đứng), 1080p, 30 khung/giây.",
    "Ánh sáng ban ngày: gần cửa sổ, tắt đèn vàng, không quay ngược sáng.",
    "Mỗi cảnh 4–8 giây; giữ yên 1 giây ở đầu và cuối cảnh.",
    "Tay chắc: tì khuỷu tay lên bàn, di chuyển chậm, không zoom.",
    "Không lộ mặt (kể cả trong gương, màn hình, mặt kính), không có người khác trong khung.",
    "Không để logo hay nhãn của hãng khác trong khung; dọn bàn gọn.",
    "Mỗi cảnh quay 2 lần; giữ tiếng động thật, không bật nhạc khi quay.",
    "Lau ống kính trước khi quay; không dùng bộ lọc làm đẹp.",
]
THONG_TIN = [
    "Ghi chú trải nghiệm thật của bạn (giọng review lấy từ đây): dùng bao lâu, thích gì, chưa thích gì, hợp với ai, "
    "không hợp với ai. Viết thoải mái, mình chỉ nói những gì bạn ghi.",
    "Giá bạn mua hoặc giá đang bán, và voucher (mã + hạn dùng).",
    "Link tiếp thị (affiliate) của bạn. Chưa có thì gửi sau, mình để [LINK].",
    "Giọng đọc: dùng giọng AI đã duyệt, hay bạn muốn tự thu giọng theo kịch bản?",
]

# Category checklists: (shot type, what to film, phone tip). The first five of "do-an" are the owner's own example.
NGANH = {
    "do-an": {"ten": "Đồ ăn, đồ uống", "muc": [
        ("mo-hop", "Mở gói / xé bao", "Đặt gói trên bàn, mặt trước hướng về máy, hai tay xé chậm."),
        ("can-chat-lieu", "Cận sợi / cận miếng", "Đưa máy gần 15–20 cm, gắp nhấc lên thật chậm, chạm màn hình lấy nét vào món."),
        ("dang-dung", "Đang nấu / đang pha", "Từng bước theo hướng dẫn trên bao bì: đổ nước, cho gia vị, khuấy. Mỗi bước một cảnh."),
        ("ket-qua-that", "Gắp ăn (thành phẩm thật)", "Gắp đưa về phía máy ngay khi vừa nấu xong; không quay miệng hay mặt."),
        ("bao-bi", "Bao bì mặt sau", "Chụp thẳng, đủ sáng, đọc được thành phần và hạn dùng; thêm 1 ảnh mặt trước."),
        ("hook", "Thành phẩm hấp dẫn nhất", "Tô bốc khói, nước rót ra, miếng cắt đôi: cận 3–4 giây, góc 45° từ trên xuống."),
        ("gia-cta", "Giá + voucher trên sàn", "Chụp màn hình trang sản phẩm có giá và mã giảm giá đang chạy."),
        ("b-roll", "Bếp, bàn ăn", "2–3 cảnh phụ: nồi đang sôi, bát đũa, bàn ăn. Không có đồ của hãng khác."),
    ]},
    "my-pham": {"ten": "Mỹ phẩm, chăm sóc da", "muc": [
        ("mo-hop", "Mở hộp, bóc màng seal", "Hộp đặt trên bàn sáng màu, mặt trước hướng về máy, mở chậm."),
        ("can-chat-lieu", "Kết cấu trên mu bàn tay", "Chấm một ít lên mu bàn tay rồi miết ra; cận 15 cm, thấy rõ độ đặc, màu."),
        ("dang-dung", "Thoa lên tay hoặc cánh tay", "Chỉ quay tay và cánh tay, không quay mặt."),
        ("ket-qua-that", "Bề mặt da ngay sau khi thoa", "Chỉ quay cái thấy ngay (thấm nhanh, bóng, lì); không quay trước/sau nhiều ngày."),
        ("bao-bi", "Mặt sau hộp: thành phần, hạn dùng", "Chụp thẳng, đủ sáng, đọc được chữ."),
        ("hook", "Sản phẩm trên bàn, tay cầm lên xoay nhãn", "Cận 3–4 giây, nền gọn, ánh sáng cửa sổ."),
        ("gia-cta", "Giá + voucher trên sàn", "Chụp màn hình trang sản phẩm có giá và mã giảm giá đang chạy."),
        ("b-roll", "Bàn trang điểm gọn", "Không có mỹ phẩm của hãng khác lộ nhãn."),
    ]},
    "gia-dung": {"ten": "Đồ gia dụng", "muc": [
        ("mo-hop", "Mở thùng, lấy sản phẩm và phụ kiện", "Quay từ trên xuống, bày phụ kiện thành hàng."),
        ("can-chat-lieu", "Cận chất liệu, nút bấm, mối nối", "Đưa máy gần, lướt chậm dọc thân sản phẩm."),
        ("dang-dung", "Đang dùng thật trong nhà", "Lắp, bật, dùng: mỗi thao tác một cảnh, tay chắc."),
        ("ket-qua-that", "Kết quả thật", "Ví dụ sàn sạch, cơm chín, áo phẳng: quay ngay sau khi dùng."),
        ("bao-bi", "Tem thông số trên thân máy hoặc hộp", "Chụp thẳng, đọc được chữ."),
        ("hook", "Khoảnh khắc sản phẩm làm việc", "Nút bấm, máy chạy, hơi nước: cận 3–4 giây."),
        ("gia-cta", "Giá + voucher trên sàn", "Chụp màn hình trang sản phẩm có giá và mã giảm giá đang chạy."),
        ("b-roll", "Góc bếp hoặc phòng gọn", "Không có thiết bị của hãng khác lộ logo."),
    ]},
    "thoi-trang": {"ten": "Thời trang, phụ kiện", "muc": [
        ("mo-hop", "Mở túi hoặc hộp giao hàng", "Quay từ trên xuống, lấy món đồ ra chậm."),
        ("can-chat-lieu", "Cận vải, đường may, khoá, nút", "Đưa máy gần, kéo căng vải nhẹ cho thấy độ dày."),
        ("dang-dung", "Mặc thử", "Quay từ cổ trở xuống; trước gương thì điện thoại che mặt."),
        ("ket-qua-that", "Dáng mặc thật", "Xoay người, đi vài bước; không lộ mặt."),
        ("bao-bi", "Tem mác: chất liệu, size, cách giặt", "Chụp thẳng, đọc được chữ."),
        ("hook", "Món đồ trên móc, tay kéo ra", "Cận 3–4 giây, nền gọn."),
        ("gia-cta", "Giá + voucher trên sàn", "Chụp màn hình trang sản phẩm có giá và mã giảm giá đang chạy."),
        ("b-roll", "Tủ đồ, góc phòng", "Không có đồ của hãng khác lộ logo."),
    ]},
    "cong-nghe": {"ten": "Công nghệ, phụ kiện điện tử", "muc": [
        ("mo-hop", "Mở hộp, lấy máy và phụ kiện", "Quay từ trên xuống, bày phụ kiện thành hàng."),
        ("can-chat-lieu", "Cận cổng sạc, nút, bề mặt", "Đưa máy gần, nghiêng cho bắt sáng bề mặt."),
        ("dang-dung", "Kết nối, cầm dùng, thao tác", "Tắt thông báo cá nhân trên màn hình trước khi quay."),
        ("ket-qua-that", "Kết quả thật", "Ví dụ âm thanh, ảnh chụp thử, phần trăm pin đo được."),
        ("bao-bi", "Thông số trên hộp", "Chụp thẳng, đọc được chữ."),
        ("hook", "Sản phẩm bật sáng hoặc hoạt động", "Cận 3–4 giây trong phòng hơi tối cho nổi đèn."),
        ("gia-cta", "Giá + voucher trên sàn", "Chụp màn hình trang sản phẩm có giá và mã giảm giá đang chạy."),
        ("b-roll", "Bàn làm việc gọn", "Không có thiết bị của hãng khác lộ logo."),
    ]},
    "me-be": {"ten": "Mẹ và bé", "luu_y": "Chỉ quay tay người lớn và sản phẩm; không quay mặt, giọng hay thông tin của bé. "
              "Sữa công thức cho trẻ dưới 24 tháng, bình bú, núm vú giả: không làm video quảng cáo.", "muc": [
        ("mo-hop", "Mở hộp / mở gói", "Đặt trên bàn sáng màu, mở chậm."),
        ("can-chat-lieu", "Cận chất liệu (độ mềm, đường may, kết cấu)", "Đưa máy gần 15–20 cm."),
        ("dang-dung", "Tay người lớn đang chuẩn bị hoặc dùng", "Không có bé trong khung."),
        ("ket-qua-that", "Thành phẩm thật (món đã nấu, đồ đã giặt…)", "Quay ngay sau khi làm xong."),
        ("bao-bi", "Bao bì mặt sau: thành phần, độ tuổi, hạn dùng", "Chụp thẳng, đọc được chữ."),
        ("hook", "Khoảnh khắc đẹp nhất của sản phẩm", "Cận 3–4 giây."),
        ("gia-cta", "Giá + voucher trên sàn", "Chụp màn hình trang sản phẩm có giá và mã giảm giá đang chạy."),
        ("b-roll", "Góc nhà gọn", "Không có bé, không có đồ của hãng khác."),
    ]},
    "khac": {"ten": "Khác", "muc": [
        ("mo-hop", "Mở hộp / mở gói", "Đặt trên bàn, mặt trước hướng về máy, mở chậm."),
        ("can-chat-lieu", "Cận chất liệu, chi tiết", "Đưa máy gần 15–20 cm, lướt chậm."),
        ("dang-dung", "Đang dùng", "Mỗi thao tác một cảnh, tay chắc."),
        ("ket-qua-that", "Kết quả thật", "Quay ngay sau khi dùng; chỉ cái thấy được."),
        ("bao-bi", "Bao bì mặt sau", "Chụp thẳng, đủ sáng, đọc được chữ."),
        ("hook", "Khoảnh khắc ấn tượng nhất", "Cận 3–4 giây."),
        ("gia-cta", "Giá + voucher trên sàn", "Chụp màn hình trang sản phẩm có giá và mã giảm giá đang chạy."),
        ("b-roll", "Cảnh phụ nơi dùng sản phẩm", "Không có đồ của hãng khác lộ logo."),
    ]},
}
NGANH_ALIAS = {"food": "do-an", "an": "do-an", "do-uong": "do-an", "thuc-pham": "do-an", "lam-dep": "my-pham",
               "skincare": "my-pham", "fashion": "thoi-trang", "dien-tu": "cong-nghe", "tech": "cong-nghe",
               "me-va-be": "me-be", "other": "khac"}

VIDEO_EXT = {".mp4", ".mov", ".m4v", ".3gp", ".webm", ".mkv", ".avi"}
ANH_EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}
DEFAULT_CFG = {"nhac_tai_nguyen_sau_gio": 12, "nhac_tai_nguyen_toi_da": 2, "gio_yen_lang": "22-7",
               "review_ty_le_toi_thieu": 0.5}


class Loi(Exception):
    pass


# ---------------------------------------------------------------- paths, config, time

def workspace(home=None) -> Path:
    """--home, else $PHONG_HOME, else the nearest folder at or above cwd that has .phong/, else cwd
    (same rule as scripts/common/phong_paths.py and eta.py)."""
    if home:
        return Path(home).expanduser().resolve()
    env = os.environ.get("PHONG_HOME", "").strip()
    if env:
        return Path(env).expanduser().resolve()
    here = Path.cwd().resolve()
    for d in (here, *here.parents):
        if (d / ".phong").is_dir():
            return d
    return here


def config(home=None) -> dict:
    cfg = dict(DEFAULT_CFG)
    p = workspace(home) / ".phong" / "config.json"
    try:
        cfg.update(json.loads(p.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError):
        pass
    return cfg


def gia(home=None) -> dict:
    g = dict(GIA_MAC_DINH)
    g.update({k: v for k, v in (config(home).get("gia_credit") or {}).items() if k in g})
    return g


def _now() -> datetime:
    fixed = os.environ.get("PHONG_NOW")
    if fixed:
        dt = datetime.fromisoformat(fixed)
        return dt if dt.tzinfo else dt.astimezone()
    return datetime.now().astimezone()


def _iso(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


def _dt(s):
    if not s:
        return None
    dt = datetime.fromisoformat(s)
    return dt if dt.tzinfo else dt.astimezone()


def _slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def sp_dir(slug: str, home=None) -> Path:
    return workspace(home) / "san-pham" / _slug(slug)


def tn_dir(slug: str, home=None) -> Path:
    return sp_dir(slug, home) / "tai-nguyen"


def state_path(slug: str, home=None) -> Path:
    return sp_dir(slug, home) / "tai-nguyen.json"


def load(slug: str, home=None) -> dict:
    p = state_path(slug, home)
    if p.exists():
        st = json.loads(p.read_text(encoding="utf-8-sig"))
    else:
        st = {}
    st.setdefault("slug", _slug(slug))
    st.setdefault("ten", None)
    st.setdefault("nganh", None)
    st.setdefault("tep", [])
    st.setdefault("hoi", {"lan_cuoi": None, "kieu": None, "nhac": [], "tra_loi": None})
    return st


def save(st: dict, slug: str, home=None) -> None:
    p = state_path(slug, home)
    p.parent.mkdir(parents=True, exist_ok=True)
    st["cap_nhat"] = _iso(_now())
    tmp = p.with_name(f"tai-nguyen.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    os.replace(tmp, p)


def nganh_of(name) -> str:
    if not name:
        return "khac"
    k = _slug(name)
    k = NGANH_ALIAS.get(k, k)
    if k not in NGANH:
        raise Loi(f"Không rõ ngành '{name}'. Chọn: {', '.join(NGANH)}.")
    return k


# ---------------------------------------------------------------- tools (ffprobe / ffmpeg)

def tool(name: str, home=None):
    """Path of ffprobe/ffmpeg: the configured ffmpeg folder first, then PATH. None when absent
    (env TAI_NGUYEN_KHONG_FFMPEG=1 simulates a machine without them)."""
    if os.environ.get("TAI_NGUYEN_KHONG_FFMPEG") == "1":
        return None
    cfg_dir = (config(home).get("ffmpeg") or "").strip()
    search = os.environ.get("PATH", "")
    if cfg_dir:
        d = os.path.expanduser(cfg_dir)
        d = d if os.path.isdir(d) else os.path.dirname(d)
        search = d + os.pathsep + search
    return shutil.which(name, path=search)


def probe_video(path: Path, home=None) -> dict | None:
    exe = tool("ffprobe", home)
    if not exe:
        return None
    try:
        r = subprocess.run([exe, "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(path)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        data = json.loads(r.stdout or "{}")
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return {"loi_doc": True}
    streams = data.get("streams") or []
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    out = {"am_thanh": any(s.get("codec_type") == "audio" for s in streams)}
    dur = (data.get("format") or {}).get("duration") or (v or {}).get("duration")
    try:
        out["thoi_luong"] = round(float(dur), 2)
    except (TypeError, ValueError):
        out["thoi_luong"] = None
    if v:
        w, h = v.get("width"), v.get("height")
        rot = 0
        try:
            rot = int(float((v.get("tags") or {}).get("rotate", 0)))
        except ValueError:
            pass
        for sd in v.get("side_data_list") or []:
            if "rotation" in sd:
                try:
                    rot = int(float(sd["rotation"]))
                except (TypeError, ValueError):
                    pass
        if w and h and abs(rot) % 180 == 90:
            w, h = h, w
        out["rong"], out["cao"] = w, h
        fr = v.get("avg_frame_rate") or v.get("r_frame_rate") or "0/1"
        try:
            a, b = fr.split("/")
            out["fps"] = round(float(a) / float(b), 2) if float(b) else None
        except (ValueError, ZeroDivisionError):
            out["fps"] = None
    else:
        out["loi_doc"] = True
    return out


def _jpeg_size(fh) -> tuple | None:
    fh.seek(0)
    if fh.read(2) != b"\xff\xd8":
        return None
    orient = 1
    size = None
    while True:
        b = fh.read(1)
        if not b:
            break
        if b != b"\xff":
            continue
        m = fh.read(1)
        while m == b"\xff":
            m = fh.read(1)
        if not m:
            break
        mk = m[0]
        if mk in (0xD8, 0x01) or 0xD0 <= mk <= 0xD7:
            continue
        if mk in (0xD9, 0xDA):
            break
        ln = fh.read(2)
        if len(ln) < 2:
            break
        n = struct.unpack(">H", ln)[0] - 2
        seg = fh.read(n)
        if mk == 0xE1 and seg[:6] == b"Exif\x00\x00":
            orient = _exif_orientation(seg[6:]) or orient
        elif mk in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF) and len(seg) >= 5:
            h, w = struct.unpack(">HH", seg[1:5])
            size = (w, h)
            break
    if size and orient in (5, 6, 7, 8):
        size = (size[1], size[0])
    return size


def _exif_orientation(t: bytes):
    if len(t) < 8:
        return None
    e = "<" if t[:2] == b"II" else ">" if t[:2] == b"MM" else None
    if not e:
        return None
    off = struct.unpack(e + "I", t[4:8])[0]
    if off + 2 > len(t):
        return None
    n = struct.unpack(e + "H", t[off:off + 2])[0]
    for i in range(n):
        p = off + 2 + 12 * i
        if p + 12 > len(t):
            break
        tag, typ = struct.unpack(e + "HH", t[p:p + 4])
        if tag == 0x0112 and typ == 3:
            return struct.unpack(e + "H", t[p + 8:p + 10])[0]
    return None


def photo_size(path: Path, home=None) -> tuple | None:
    """(width, height) as shown (JPEG EXIF orientation applied), from the file header; ffprobe for other formats."""
    try:
        with path.open("rb") as fh:
            head = fh.read(32)
            if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
                return struct.unpack(">II", head[16:24])
            if head[:2] == b"\xff\xd8":
                return _jpeg_size(fh)
            if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
                fh.seek(12)
                h = fh.read(18)
                kind = h[:4]
                if kind == b"VP8 " and h[11:14] == b"\x9d\x01\x2a":
                    w, ht = struct.unpack("<HH", h[14:18])
                    return (w & 0x3FFF, ht & 0x3FFF)
                if kind == b"VP8L" and h[8] == 0x2F:
                    b0, b1, b2, b3 = h[9:13]
                    return (1 + (b0 | (b1 & 0x3F) << 8), 1 + ((b1 >> 6) | b2 << 2 | (b3 & 0x0F) << 10))
                if kind == b"VP8X":
                    return (1 + int.from_bytes(h[12:15], "little"), 1 + int.from_bytes(h[15:18], "little"))
    except OSError:
        return None
    p = probe_video(path, home)  # HEIC and the rest: ffprobe reads still images too, when it can
    if p and p.get("rong"):
        return (p["rong"], p["cao"])
    return None


def _huong(w, h):
    if not w or not h:
        return None
    if abs(w - h) <= 0.02 * max(w, h):
        return "vuong"
    return "doc" if h > w else "ngang"


# ---------------------------------------------------------------- inventory

def _nguon_of(rel: str) -> str:
    parts = rel.lower().split("/")
    if parts[0] == "_ai":
        name = parts[-1]
        return "flow" if "flow" in name else "higgsfield" if "higgs" in name else "ai"
    if parts[0] in ("anh-san", "san"):
        return "san"
    return "owner"


def scan(slug: str, home=None) -> list[Path]:
    root = tn_dir(slug, home)
    out = []
    if not root.is_dir():
        return out
    for dirpath, dirnames, filenames in os.walk(root):
        rel_dir = Path(dirpath).relative_to(root)
        top = rel_dir.parts[0] if rel_dir.parts else ""
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("_") or (not rel_dir.parts and d == "_ai"))
        if top.startswith("_") and top != "_ai":
            continue
        for f in sorted(filenames):
            if Path(f).suffix.lower() in VIDEO_EXT | ANH_EXT and not f.startswith("."):
                out.append(Path(dirpath) / f)
    return out


def _rel(slug: str, p: Path, home=None) -> str:
    return p.resolve().relative_to(tn_dir(slug, home).resolve()).as_posix()


def describe(slug: str, p: Path, home=None) -> dict:
    rel = _rel(slug, p, home)
    kieu = "video" if p.suffix.lower() in VIDEO_EXT else "anh"
    e = {"file": rel, "kieu": kieu, "nguon": _nguon_of(rel), "bytes": p.stat().st_size,
         "thoi_luong": None, "rong": None, "cao": None, "huong": None, "canh_bao": []}
    if kieu == "video":
        info = probe_video(p, home)
        if info is None:
            e["chua_do"] = True
            e["canh_bao"].append("chưa đo được (máy không có ffprobe)")
        elif info.get("loi_doc"):
            e["canh_bao"].append("không đọc được file video")
        else:
            e.update({k: info.get(k) for k in ("thoi_luong", "rong", "cao", "fps", "am_thanh")})
        e["huong"] = _huong(e["rong"], e["cao"])
        if e["huong"] == "ngang":
            e["canh_bao"].append("quay ngang: cần dọc 9:16 (sẽ phải cắt mất hai bên)")
        if e["thoi_luong"] is not None and e["thoi_luong"] < 3:
            e["canh_bao"].append("ngắn dưới 3 giây")
        if e["rong"] and min(e["rong"], e["cao"]) < 720:
            e["canh_bao"].append("độ phân giải thấp (dưới 720p)")
    else:
        size = photo_size(p, home)
        if size:
            e["rong"], e["cao"] = size
            e["huong"] = _huong(*size)
            if max(size) < 1080:
                e["canh_bao"].append("ảnh nhỏ (cạnh dài dưới 1080 px)")
        else:
            e["canh_bao"].append("chưa đo được kích thước ảnh")
    return e


def kiem(slug: str, home=None, nganh=None, ten=None) -> dict:
    st = load(slug, home)
    tn_dir(slug, home).mkdir(parents=True, exist_ok=True)
    if nganh:
        st["nganh"] = nganh_of(nganh)
    if ten:
        st["ten"] = ten
    old = {e["file"]: e for e in st["tep"]}
    files = []
    new = []
    for p in scan(slug, home):
        e = describe(slug, p, home)
        prev = old.get(e["file"])
        if prev:
            for k in ("canh", "contact", "thoi_diem"):
                if prev.get(k) is not None:
                    e[k] = prev[k]
            if prev.get("nguon_tay"):
                e["nguon"], e["nguon_tay"] = prev["nguon"], True
        else:
            new.append(e["file"])
        e.setdefault("canh", [])
        e["moi"] = prev is None
        files.append(e)
    gone = sorted(set(old) - {e["file"] for e in files})
    st["tep"] = files
    st["kiem_luc"] = _iso(_now())
    hoi = st["hoi"]
    if new and hoi.get("lan_cuoi"):
        hoi["tra_loi"] = _iso(_now())
    save(st, slug, home)
    return {"state": st, "moi": new, "mat": gone}


def _fmt_dur(s):
    return "?" if s is None else f"{s:.1f}".replace(".", ",") + " s"


def kiem_text(res: dict) -> str:
    st = res["state"]
    vids = [e for e in st["tep"] if e["kieu"] == "video"]
    anhs = [e for e in st["tep"] if e["kieu"] == "anh"]
    lines = [f"Tài nguyên {st['slug']}: {len(vids)} video, {len(anhs)} ảnh"
             + (f" ({len(res['moi'])} mới)" if res["moi"] else "") + "."]
    for e in st["tep"]:
        size = f"{e['rong']}×{e['cao']}" if e.get("rong") else "?"
        info = f"{_fmt_dur(e['thoi_luong'])}, {size}, {e.get('huong') or '?'}" if e["kieu"] == "video" else f"{size}, {e.get('huong') or '?'}"
        tags = ", ".join(sorted({t for c in e.get("canh", []) for t in c["loai"]})) or "chưa tag"
        warn = f" ⚠ {'; '.join(e['canh_bao'])}" if e["canh_bao"] else ""
        lines.append(f"  • {e['file']} [{e['kieu']} · {e['nguon']}] {info} · {tags}{warn}")
    if res["mat"]:
        lines.append("  Không còn trong thư mục: " + ", ".join(res["mat"]))
    if not st["tep"]:
        lines.append(f"  Thư mục trống: san-pham/{st['slug']}/tai-nguyen/")
    return "\n".join(lines)


# ---------------------------------------------------------------- contact sheets

def contact(slug: str, files=None, home=None, khung: int = 12) -> list[dict]:
    st = load(slug, home)
    if not st["tep"]:
        st = kiem(slug, home)["state"]
    exe = tool("ffmpeg", home)
    out = []
    want = {_norm_file(slug, f, home) for f in files} if files else None
    cols = 4
    rows = max(1, math.ceil(khung / cols))
    dest = tn_dir(slug, home) / "_contact"
    for e in st["tep"]:
        if e["kieu"] != "video" or (want is not None and e["file"] not in want):
            continue
        if not exe:
            out.append({"file": e["file"], "contact": None, "ly_do": "máy không có ffmpeg: mở thẳng file video để xem"})
            continue
        dest.mkdir(parents=True, exist_ok=True)
        sheet = dest / (e["file"].replace("/", "__").rsplit(".", 1)[0] + ".jpg")
        dur = e.get("thoi_luong") or 0
        n = cols * rows
        rate = f"{n}/{dur:.3f}" if dur > 0 else "1"
        width = 240 if e.get("huong") != "ngang" else 320
        vf = f"fps={rate},scale={width}:-2,tile={cols}x{rows}:padding=4:margin=4"
        try:
            r = subprocess.run([exe, "-v", "error", "-y", "-i", str(tn_dir(slug, home) / e["file"]), "-vf", vf,
                                "-frames:v", "1", "-q:v", "4", str(sheet)],
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
            ok = r.returncode == 0 and sheet.exists()
        except (OSError, subprocess.TimeoutExpired):
            ok = False
        if ok:
            e["contact"] = sheet.relative_to(sp_dir(slug, home)).as_posix()
            e["thoi_diem"] = [round(i * dur / n, 1) for i in range(n)] if dur > 0 else None
            out.append({"file": e["file"], "contact": e["contact"], "thoi_diem": e["thoi_diem"],
                        "luoi": f"{cols}x{rows}, đọc từ trái sang phải, trên xuống dưới"})
        else:
            out.append({"file": e["file"], "contact": None, "ly_do": "ffmpeg không tạo được contact sheet"})
    save(st, slug, home)
    return out


# ---------------------------------------------------------------- tags

def _norm_file(slug: str, f: str, home=None) -> str:
    p = Path(f)
    root = tn_dir(slug, home).resolve()
    cands = [p] if p.is_absolute() else [root / p, workspace(home) / p, Path.cwd() / p]
    for c in cands:
        try:
            if c.exists():
                return c.resolve().relative_to(root).as_posix()
        except ValueError:
            raise Loi(f"'{f}' không nằm trong san-pham/{_slug(slug)}/tai-nguyen/.")
    return Path(f).as_posix()


def _doan(s):
    if s is None:
        return None, None
    m = re.fullmatch(r"\s*([\d.,]*)\s*s?\s*-\s*([\d.,]*)\s*s?\s*", s)
    if not m:
        raise Loi(f"--doan phải dạng 'từ-đến' (giây), ví dụ 0-8 hoặc 12-; không phải '{s}'.")
    a = float(m.group(1).replace(",", ".")) if m.group(1) else 0.0
    b = float(m.group(2).replace(",", ".")) if m.group(2) else None
    if b is not None and b <= a:
        raise Loi(f"--doan: giây kết thúc phải lớn hơn giây bắt đầu ({s}).")
    return a, b


def tag(slug: str, f: str, loai: list[str], home=None, doan=None, tot=None, loi=None, cat_duoc=False,
        nguon=None, ghi_chu=None, xoa=False, them=False) -> dict:
    st = load(slug, home)
    rel = _norm_file(slug, f, home)
    e = next((x for x in st["tep"] if x["file"] == rel), None)
    if e is None:
        p = tn_dir(slug, home) / rel
        if not p.is_file():
            raise Loi(f"Không thấy '{rel}' trong san-pham/{_slug(slug)}/tai-nguyen/ (chạy kiem trước).")
        e = describe(slug, p, home)
        e["canh"], e["moi"] = [], True
        st["tep"].append(e)
    bad = [x for x in loai if x not in LOAI]
    if bad:
        raise Loi(f"Loại cảnh không có: {', '.join(bad)}. Dùng: {', '.join(LOAI)}.")
    if not loai and not xoa:
        raise Loi("tag cần ít nhất một loại cảnh (hoặc --xoa).")
    if nguon:
        if nguon not in NGUON:
            raise Loi(f"--nguon phải là một trong: {', '.join(NGUON)}.")
        e["nguon"], e["nguon_tay"] = nguon, True
    loi_list = [x.strip() for x in (loi or "").split(",") if x.strip()]
    bad = [x for x in loi_list if x not in LOI]
    if bad:
        raise Loi(f"--loi không có: {', '.join(bad)}. Dùng: {', '.join(LOI)}.")
    if tot is not None and tot not in (1, 2, 3):
        raise Loi("--tot là 1 (tạm), 2 (được) hoặc 3 (đẹp).")
    tu, den = _doan(doan)
    if e["kieu"] == "anh":
        tu, den = None, None
    elif doan is None:
        tu, den = 0.0, None
    same = lambda c: c.get("tu") == tu and c.get("den") == den  # noqa: E731
    if xoa:
        e["canh"] = [c for c in e["canh"] if not same(c)] if doan else []
    else:
        old = next((c for c in e["canh"] if same(c)), None)
        e["canh"] = [c for c in e["canh"] if not same(c)]
        if them and old:
            loai = list(old["loai"]) + list(loai)
            tot = tot if tot is not None else old.get("tot")
            loi_list = list(dict.fromkeys((old.get("loi") or []) + loi_list))
            cat_duoc = cat_duoc or old.get("cat_duoc")
            ghi_chu = ghi_chu or old.get("ghi_chu")
        seg = {"tu": tu, "den": den, "loai": list(dict.fromkeys(loai)), "tot": tot, "loi": loi_list,
               "cat_duoc": bool(cat_duoc), "ghi_chu": ghi_chu}
        e["canh"].append(seg)
        e["canh"].sort(key=lambda c: (c.get("tu") or 0))
    save(st, slug, home)
    return e


# ---------------------------------------------------------------- match

def _credit(x: float) -> str:
    return (f"{x:.0f}" if abs(x - round(x)) < 1e-9 else f"{x:.1f}").replace(".", ",")


def _usd(x: float) -> str:
    return f"{math.floor(x * 100 + 0.5) / 100:.2f}".replace(".", ",") + " US$"


def uoc_tinh(giay: float, g: dict) -> dict:
    """Estimated credits for one generated gap shot, per route, and the cap with the retake allowance."""
    flow = g["flow_clip"] + g["flow_anh"]
    clip = 5 if (giay or 0) <= 5 else 10
    hig = g["higgs_anh"] + g["higgs_giay"] * clip
    k = 1 + int(g.get("lam_lai", 1))
    return {"flow": {"du_kien": flow, "tran": flow * k, "ghi": "1 clip Omni 8 s, ảnh đầu Nano Banana 0 credit"},
            "higgsfield": {"du_kien": round(hig, 2), "tran": round(hig * k, 2), "usd": round(hig * g["usd_moi_credit_higgs"], 4),
                           "ghi": f"Seedream sửa ảnh thật + Kling std 720p {clip} s"}}


def read_shot_list(path: Path) -> dict:
    try:
        sl = json.loads(path.read_text(encoding="utf-8-sig"))
    except OSError:
        raise Loi(f"Không đọc được danh sách cảnh: {path}")
    except ValueError as e:
        raise Loi(f"Danh sách cảnh không phải JSON hợp lệ ({path.name}): {e}")
    shots = sl.get("canh") if isinstance(sl, dict) else sl
    if not isinstance(shots, list) or not shots:
        raise Loi("Danh sách cảnh cần khoá \"canh\": [ {id, loai, giay, mo_ta}, … ].")
    seen = set()
    for s in shots:
        sid = s.get("id")
        if not sid or sid in seen:
            raise Loi(f"Cảnh thiếu id hoặc id trùng: {sid!r}.")
        seen.add(sid)
        if s.get("loai") not in LOAI:
            raise Loi(f"{sid}: loại cảnh '{s.get('loai')}' không có. Dùng: {', '.join(LOAI)}.")
        try:
            if float(s.get("giay", 0)) <= 0:
                raise ValueError
        except (TypeError, ValueError):
            raise Loi(f"{sid}: 'giay' phải là số giây > 0.")
    return {"meta": sl if isinstance(sl, dict) else {}, "canh": shots}


def _segments(st: dict):
    for e in st["tep"]:
        for i, c in enumerate(e.get("canh") or []):
            yield e, i, c


def khop(slug: str, shot_list=None, home=None) -> dict:
    st = load(slug, home)
    g = gia(home)
    path = Path(shot_list) if shot_list else sp_dir(slug, home) / "kich-ban" / "shot-list.json"
    if not path.is_absolute() and not path.exists():
        for base in (sp_dir(slug, home), workspace(home)):
            if (base / path).exists():
                path = base / path
                break
    sl = read_shot_list(path)
    used: dict[tuple, str] = {}
    rows = []
    vi_pham = []
    for s in sl["canh"]:
        loai = s["loai"]
        giay = float(s["giay"])
        bat_buoc = s.get("bat_buoc", LOAI[loai]["bat_buoc"])
        ai_ok = LOAI[loai]["ai"] and s.get("cho_phep_ai", True)
        if s.get("cho_phep_ai") and not LOAI[loai]["ai"]:
            vi_pham.append(f"{s['id']}: '{loai}' không bao giờ được dựng bằng AI (đã bỏ cho_phep_ai).")
        cands = []
        loai_bo = []
        for e, i, c in _segments(st):
            if loai not in c["loai"]:
                continue
            if e["nguon"] in NGUON_AI and not ai_ok:
                if loai == "ket-qua-that":
                    vi_pham.append(f"{s['id']}: {e['file']} là cảnh AI, không được dùng làm kết quả thật.")
                continue
            blocking = set(c.get("loi") or []) & LOI_CHAN
            if blocking and not c.get("cat_duoc"):
                loai_bo.append(f"{e['file']} ({', '.join(LOI[x] for x in sorted(blocking))})")
                continue
            if e["kieu"] == "video":
                end = c.get("den") if c.get("den") is not None else e.get("thoi_luong")
                dai = None if end is None else max(0.0, end - (c.get("tu") or 0.0))
            else:
                dai = None
            pin_file, _, pin_range = (s.get("chon") or "").partition("@")
            pinned = bool(pin_file) and pin_file == e["file"] and (
                not pin_range or _doan(pin_range) == ((c.get("tu") or 0.0), c.get("den")))
            photo_ok = loai in ("bao-bi", "gia-cta")
            key = (
                not pinned,
                {"owner": 0, "san": 1}.get(e["nguon"], 2),
                0 if (e["kieu"] == "video" or photo_ok) else 1,
                (e["file"], i) in used,
                -(c.get("tot") or 2),
                0 if (dai is None or dai >= giay - 0.05) else 1,
                -(dai or 0),
                e["file"],
            )
            cands.append((key, e, i, c, dai))
        row = {"id": s["id"], "loai": loai, "ten_loai": LOAI[loai]["ten"], "giay": giay, "mo_ta": s.get("mo_ta"),
               "bat_buoc": bat_buoc, "canh_bao": []}
        if loai_bo:
            row["canh_bao"].append("bị loại: " + "; ".join(loai_bo))
        if cands:
            key, e, i, c, dai = sorted(cands, key=lambda x: x[0])[0]
            row.update(trang_thai="khop", file=e["file"], kieu=e["kieu"], nguon=e["nguon"],
                       doan=[c.get("tu"), c.get("den")] if e["kieu"] == "video" else None)
            if (e["file"], i) in used:
                row["canh_bao"].append(f"dùng lại đoạn của {used[(e['file'], i)]}")
            used.setdefault((e["file"], i), s["id"])
            if e["kieu"] == "anh":
                row["canh_bao"].append("ảnh tĩnh: dựng chuyển động Ken Burns")
            elif dai is not None and dai < giay - 0.05:
                row["canh_bao"].append(f"đoạn chỉ dài {_fmt_dur(dai)}, cần {_fmt_dur(giay)}: làm chậm hoặc ghép thêm")
            if c.get("cat_duoc") and set(c.get("loi") or []) & LOI_CHAN:
                row["canh_bao"].append("cần cắt khung hoặc che: " + ", ".join(LOI[x] for x in sorted(set(c["loi"]) & LOI_CHAN)))
            if e.get("huong") == "ngang":
                row["canh_bao"].append(("ảnh ngang" if e["kieu"] == "anh" else "file quay ngang") + ": cắt về 9:16")
        elif loai == "gia-cta":
            row.update(trang_thai="dung-trong-edit", nguon="dung")
            row["canh_bao"].append("không có ảnh giá: thẻ giá dựng trong bản dựng từ giá và voucher trong brief")
        else:
            row["trang_thai"] = "thieu" if bat_buoc else "tuy-chon-thieu"
            routes = ["quay-them"]
            if ai_ok:
                routes += ["flow", "higgsfield"]
                row["uoc_tinh"] = uoc_tinh(giay, g)
                row["de_xuat"] = LOAI[loai]["route"]
            photo = _photo_for_gap(st, loai)
            routes.append("anh-dong" if photo else "bo")
            if photo:
                row["anh_thay"] = photo
            row["cach_bu"] = routes
            if not ai_ok:
                row["canh_bao"].append("chỉ quay thật được: AI không dựng cảnh này"
                                       + (" (bao bì: AI vẽ sai chữ trên nhãn)" if loai == "bao-bi" else ""))
        rows.append(row)
    total = sum(r["giay"] for r in rows) or 1.0
    own = sum(r["giay"] for r in rows if r.get("trang_thai") == "khop" and r.get("nguon") == "owner")
    gaps = [r for r in rows if r["trang_thai"] == "thieu"]
    gen = [r for r in gaps if "uoc_tinh" in r]
    tong = {
        "flow": {"canh": len(gen), "du_kien": sum(r["uoc_tinh"]["flow"]["du_kien"] for r in gen),
                 "tran": sum(r["uoc_tinh"]["flow"]["tran"] for r in gen)},
        "higgsfield": {"canh": len(gen), "du_kien": round(sum(r["uoc_tinh"]["higgsfield"]["du_kien"] for r in gen), 2),
                       "tran": round(sum(r["uoc_tinh"]["higgsfield"]["tran"] for r in gen), 2),
                       "usd": round(sum(r["uoc_tinh"]["higgsfield"]["usd"] for r in gen), 4)},
    }
    res = {
        "luc": _iso(_now()),
        "shot_list": _relpath(path, sp_dir(slug, home)),
        "nganh": sl["meta"].get("nganh") or st.get("nganh"),
        "canh": rows,
        "tong_canh": len(rows),
        "khop": sum(r["trang_thai"] in ("khop", "dung-trong-edit") for r in rows),
        "thieu": [r["id"] for r in gaps],
        "tuy_chon_thieu": [r["id"] for r in rows if r["trang_thai"] == "tuy-chon-thieu"],
        "chi_quay_that": [r["id"] for r in gaps if "uoc_tinh" not in r],
        "canh_ai": [r["id"] for r in rows if r.get("trang_thai") == "khop" and r.get("nguon") in NGUON_AI],
        "giay_tong": round(total, 2),
        "giay_cua_ban": round(own, 2),
        "ty_le_cua_ban": round(own / total, 3),
        "uoc_tinh_tong": tong,
        "vi_pham": vi_pham,
    }
    if res["ty_le_cua_ban"] < float(config(home).get("review_ty_le_toi_thieu") or 0.5):
        res["canh_bao"] = ("Dưới một nửa thời lượng là cảnh bạn quay: video không còn là review thật. "
                           "Nên quay thêm, hoặc chuyển sang làm video Gọn.")
    if not st.get("nganh") and res["nganh"]:
        st["nganh"] = nganh_of(res["nganh"])
    st["khop"] = res
    save(st, slug, home)
    return res


def _relpath(p: Path, base: Path) -> str:
    try:
        return p.resolve().relative_to(base.resolve()).as_posix()
    except ValueError:
        return p.as_posix()


def _photo_for_gap(st: dict, loai: str):
    """A real photo that can stand in for a missing shot with a Ken Burns move ("Làm với cái đang có")."""
    if loai == "ket-qua-that":
        return None
    photos = [e for e in st["tep"] if e["kieu"] == "anh" and e["nguon"] not in NGUON_AI
              and not any(set(c.get("loi") or []) & LOI_CHAN and not c.get("cat_duoc") for c in e.get("canh") or [])]
    if not photos:
        return None
    tagged = [e for e in photos if any(loai in c["loai"] for c in e.get("canh") or [])]
    pick = (tagged or sorted(photos, key=lambda e: (e["nguon"] != "san", e["file"])))[0]
    return pick["file"]


def khop_text(res: dict) -> str:
    lines = [f"Khớp {res['khop']}/{res['tong_canh']} cảnh · cảnh bạn quay phủ "
             f"{round(res['ty_le_cua_ban'] * 100)}% thời lượng ({_fmt_dur(res['giay_cua_ban'])}/{_fmt_dur(res['giay_tong'])})."]
    for r in res["canh"]:
        if r["trang_thai"] == "khop":
            where = r["file"] + (f" @{r['doan'][0]:g}-{'' if r['doan'][1] is None else format(r['doan'][1], 'g')}"
                                 if r.get("doan") else "")
            head = f"  ✓ {r['id']} {r['ten_loai']} ({_fmt_dur(r['giay'])}) ← {where} [{r['nguon']}]"
        elif r["trang_thai"] == "dung-trong-edit":
            head = f"  ✓ {r['id']} {r['ten_loai']} ({_fmt_dur(r['giay'])}) ← dựng trong bản dựng"
        else:
            mark = "✗" if r["trang_thai"] == "thieu" else "·"
            est = ""
            if "uoc_tinh" in r:
                u = r["uoc_tinh"]
                est = (f" · Flow ≈{_credit(u['flow']['du_kien'])} · Higgsfield ≈{_credit(u['higgsfield']['du_kien'])}"
                       f" ({_usd(u['higgsfield']['usd'])})")
            head = (f"  {mark} {r['id']} {r['ten_loai']} ({_fmt_dur(r['giay'])}) THIẾU"
                    + ("" if r["bat_buoc"] else " (không bắt buộc)") + est)
        lines.append(head + (f" — {'; '.join(r['canh_bao'])}" if r["canh_bao"] else ""))
    for v in res["vi_pham"]:
        lines.append(f"  !! {v}")
    if res.get("canh_bao"):
        lines.append(f"  !! {res['canh_bao']}")
    return "\n".join(lines)


# ---------------------------------------------------------------- messages for the owner

def _ten(st: dict) -> str:
    return st.get("ten") or st["slug"]


def checklist_text(st: dict, nganh: str) -> str:
    n = NGANH[nganh]
    have = {t for e in st["tep"] if e["nguon"] not in NGUON_AI for c in e.get("canh") or []
            if not (set(c.get("loi") or []) & LOI_CHAN and not c.get("cat_duoc")) for t in c["loai"]}
    lines = [f"Để làm video review không lộ mặt cho {_ten(st)} ({n['ten'].lower()}), bạn gửi giúp mình:", ""]
    lines.append("Video và ảnh (mỗi mục quay 4–8 giây):")
    for i, (loai, nhan, meo) in enumerate(n["muc"], 1):
        box = "☑" if loai in have else "☐"
        opt = " (không bắt buộc)" if not LOAI[loai]["bat_buoc"] else ""
        lines.append(f"{box} {i}. {nhan}{opt}: {meo}")
    if n.get("luu_y"):
        lines += ["", f"Lưu ý ngành này: {n['luu_y']}"]
    lines += ["", "Mẹo quay bằng điện thoại:"] + [f"- {m}" for m in MEO_CHUNG]
    lines += ["", "Thêm mấy dòng thông tin:"] + [f"- {t}" for t in THONG_TIN]
    lines += ["", f"Gửi file thẳng vào đây (mình chép vào thư mục), hoặc bỏ vào san-pham/{st['slug']}/tai-nguyen/ "
              f"(ảnh chụp từ sàn để trong tai-nguyen/anh-san/). Có gì gửi nấy, thiếu mình sẽ báo lại."]
    return "\n".join(lines)


def _tip_for(nganh: str, loai: str) -> str:
    for l, _, meo in NGANH[nganh]["muc"]:
        if l == loai:
            return meo
    return ""


def gap_text(st: dict, nganh: str) -> str:
    res = st.get("khop")
    vids = sum(e["kieu"] == "video" for e in st["tep"])
    anhs = sum(e["kieu"] == "anh" for e in st["tep"])
    head = (f"Cổng 0 · Tài nguyên — {_ten(st)}\nĐã nhận {vids} video, {anhs} ảnh. Khớp {res['khop']}/{res['tong_canh']} cảnh; "
            f"cảnh bạn quay phủ {round(res['ty_le_cua_ban'] * 100)}% thời lượng.")
    gaps = [r for r in res["canh"] if r["trang_thai"] == "thieu"]
    opt = [r for r in res["canh"] if r["trang_thai"] == "tuy-chon-thieu"]
    warn = sorted({f"{e['file']}: {w}" for e in st["tep"] for w in e["canh_bao"]})
    removed = [w for r in res["canh"] for w in r["canh_bao"] if w.startswith("bị loại")]
    if not gaps:
        lines = [head, "Đủ cảnh để dựng, không cần bù. Mình làm tiếp phần thông tin và kịch bản."]
        if opt:
            lines.append("Cảnh phụ còn thiếu (không bắt buộc): " + ", ".join(f"{r['id']} {r['ten_loai']}" for r in opt) + ".")
        return "\n".join(lines + ([f"Lưu ý file: {w}" for w in warn[:6]]))
    lines = [head, "", "Còn thiếu:"]
    for i, r in enumerate(gaps, 1):
        what = r.get("mo_ta") or r["ten_loai"]
        lines.append(f"{i}. {r['id']} · {r['ten_loai']} ({_fmt_dur(r['giay'])}): {what}. Mẹo: {_tip_for(nganh, r['loai'])}")
        if "uoc_tinh" in r:
            u = r["uoc_tinh"]
            sug = {"flow": "Flow", "higgsfield": "Higgsfield"}.get(r.get("de_xuat"), "")
            lines.append(f"   Flow ≈{_credit(u['flow']['du_kien'])} credit · Higgsfield ≈{_credit(u['higgsfield']['du_kien'])} credit "
                         f"(≈{_usd(u['higgsfield']['usd'])})" + (f" · nên dùng {sug}" if sug else ""))
        else:
            lines.append("   Chỉ quay thật được: AI không dựng cảnh này.")
    if opt:
        lines.append("Không bắt buộc (có thể bỏ): " + ", ".join(f"{r['id']} {r['ten_loai']}" for r in opt) + ".")
    if warn or removed:
        lines += ["", "Lưu ý file:"] + [f"- {w}" for w in warn[:8]] + [f"- {w}" for w in removed[:4]]
    t = res["uoc_tinh_tong"]
    real_only = [r for r in gaps if "uoc_tinh" not in r]
    n_gen = t["flow"]["canh"]
    lines += ["", "Chọn một (hoặc ghi theo từng cảnh, ví dụ \"S04 Flow, S06 tôi quay\"):",
              f"A. {PHUONG_AN['quay-them']}: quay đúng các cảnh trên theo mẹo, gửi lại là mình khớp tiếp."]
    if n_gen:
        lines += [f"B. {PHUONG_AN['flow']}: {n_gen} cảnh, dự kiến {_credit(t['flow']['du_kien'])} credit Flow, "
                  f"trần {_credit(t['flow']['tran'])} (gồm 1 lần làm lại mỗi cảnh); chạy trên Chrome sau việc KOL đang chờ; "
                  "chọn B là đồng ý hộp \"Quyền sử dụng hình ảnh này\" của Flow cho ảnh sản phẩm bạn gửi.",
                  f"C. {PHUONG_AN['higgsfield']}: {n_gen} cảnh, dự kiến {_credit(t['higgsfield']['du_kien'])} credit "
                  f"(≈{_usd(t['higgsfield']['usd'])}), trần {_credit(t['higgsfield']['tran'])}."]
    else:
        lines.append("B/C. Flow, Higgsfield: không áp dụng (các cảnh thiếu chỉ quay thật được).")
    lines.append(f"D. {PHUONG_AN['dang-co']}: 0 credit; ảnh bạn gửi thành cảnh chuyển động (Ken Burns), "
                 "cảnh không có ảnh thì bỏ, kịch bản ngắn lại.")
    if real_only:
        ids = ", ".join(r["id"] for r in real_only)
        lines.append(f"Cảnh {ids} không dựng bằng AI: nếu không quay thêm thì bỏ cảnh đó, và lời đọc không nói về nó.")
    lines.append("Cảnh dựng bằng AI chỉ minh hoạ, không bao giờ làm bằng chứng kết quả; lời đọc chỉ kể điều bạn đã ghi.")
    if res.get("canh_bao"):
        lines.append(f"!! {res['canh_bao']}")
    return "\n".join(lines)


def yeu_cau(slug: str, home=None, kieu="auto", nganh=None, ghi=False) -> str:
    st = load(slug, home)
    ng = nganh_of(nganh or st.get("nganh"))
    if nganh:
        st["nganh"] = ng
    if kieu == "auto":
        kieu = "thieu" if st.get("khop") else "checklist"
    if kieu == "thieu" and not st.get("khop"):
        raise Loi("Chưa có kết quả khop: chạy `khop <slug>` trước, hoặc dùng --kieu checklist.")
    text = gap_text(st, ng) if kieu == "thieu" else checklist_text(st, ng)
    if ghi:
        need = kieu == "checklist" or bool(st["khop"]["thieu"])
        st["hoi"] = {"lan_cuoi": _iso(_now()) if need else None, "kieu": kieu, "nhac": [], "tra_loi": None}
    if ghi or nganh:
        save(st, slug, home)
    return text


# ---------------------------------------------------------------- reminder and answers

def _quiet(now: datetime, spec: str) -> bool:
    m = re.fullmatch(r"\s*(\d{1,2})\s*-\s*(\d{1,2})\s*", spec or "")
    if not m:
        return False
    a, b = int(m.group(1)), int(m.group(2))
    h = now.hour
    return (h >= a or h < b) if a > b else (a <= h < b)


def nhac(slug: str, home=None, ghi=False) -> dict:
    st = load(slug, home)
    cfg = config(home)
    hoi = st["hoi"]
    now = _now()
    hours = float(cfg.get("nhac_tai_nguyen_sau_gio") or 12)
    most = int(cfg.get("nhac_tai_nguyen_toi_da") if cfg.get("nhac_tai_nguyen_toi_da") is not None else 2)
    asked = _dt(hoi.get("lan_cuoi"))
    out = {"nhac": False, "lan": len(hoi.get("nhac") or []), "toi_da": most, "sau_gio": hours, "tin": None}
    if not asked:
        out["ly_do"] = "chưa hỏi owner (yeu-cau --ghi)"
        return out
    answered = _dt(hoi.get("tra_loi"))
    if answered and answered >= asked:
        out["ly_do"] = "owner đã trả lời"
        return out
    if out["lan"] >= most:
        out["ly_do"] = f"đã nhắc {out['lan']} lần (tối đa {most})"
        return out
    last = max([asked] + [_dt(x) for x in hoi.get("nhac") or []])
    waited = (now - last).total_seconds() / 3600
    if waited < hours:
        out["ly_do"] = f"mới {waited:.1f} giờ (nhắc sau {hours:g} giờ)"
        return out
    if _quiet(now, cfg.get("gio_yen_lang", "")):
        out["ly_do"] = f"giờ yên lặng ({cfg.get('gio_yen_lang')})"
        return out
    ten = _ten(st)
    if hoi.get("kieu") == "thieu" and st.get("khop"):
        n = len(st["khop"]["thieu"])
        tin = (f"Nhắc: {ten} chờ bạn chọn ở Cổng 0 · Tài nguyên (thiếu {n} cảnh): quay thêm / Flow / Higgsfield / "
               "làm với cái đang có.")
    else:
        items = ", ".join(nhan.lower() for _, nhan, _ in NGANH[nganh_of(st.get("nganh"))]["muc"][:3])
        tin = f"Nhắc: {ten} còn chờ video/ảnh review của bạn ({items}…). Gửi vào chat hoặc thư mục tai-nguyen."
    out.update(nhac=True, ly_do="đến giờ nhắc", tin=tin[:200])
    if ghi:
        hoi.setdefault("nhac", []).append(_iso(now))
        save(st, slug, home)
        out["lan"] += 1
    return out


def chon(slug: str, phuong_an: str, home=None, canh=None) -> dict:
    if phuong_an not in PHUONG_AN:
        raise Loi(f"Phương án phải là một trong: {', '.join(PHUONG_AN)}.")
    st = load(slug, home)
    res = st.get("khop") or {}
    ids = [x.strip() for x in (canh or "").split(",") if x.strip()] or list(res.get("thieu") or [])
    known = {r["id"]: r for r in res.get("canh") or []}
    bad = [x for x in ids if known and x not in known]
    if bad:
        raise Loi(f"Không có cảnh: {', '.join(bad)}.")
    refused = [x for x in ids if phuong_an in ("flow", "higgsfield") and known.get(x) and "uoc_tinh" not in known[x]]
    if refused:
        raise Loi(f"Cảnh {', '.join(refused)} không được dựng bằng AI (chỉ quay thật hoặc bỏ).")
    st.setdefault("chon", {})
    for x in ids:
        st["chon"][x] = {"phuong_an": phuong_an, "luc": _iso(_now())}
    st["hoi"]["tra_loi"] = _iso(_now())
    save(st, slug, home)
    return {"chon": {x: phuong_an for x in ids}, "ten": PHUONG_AN[phuong_an]}


# ---------------------------------------------------------------- cli

def _utf8() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def _print(obj) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=1))


def main(argv=None) -> int:
    _utf8()
    ap = argparse.ArgumentParser(prog="tai_nguyen.py", description="Tài nguyên cho video review không lộ mặt")
    ap.add_argument("--home", help="workspace (default: $PHONG_HOME or the nearest folder with .phong/)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("kiem")
    p.add_argument("slug")
    p.add_argument("--nganh")
    p.add_argument("--ten")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("contact")
    p.add_argument("slug")
    p.add_argument("files", nargs="*")
    p.add_argument("--khung", type=int, default=12)
    p = sub.add_parser("tag")
    p.add_argument("slug")
    p.add_argument("file")
    p.add_argument("loai", nargs="*")
    p.add_argument("--doan")
    p.add_argument("--tot", type=int)
    p.add_argument("--loi")
    p.add_argument("--cat-duoc", action="store_true")
    p.add_argument("--nguon")
    p.add_argument("--ghi-chu")
    p.add_argument("--xoa", action="store_true")
    p.add_argument("--them", action="store_true", help="add the types to the segment instead of replacing them")
    p = sub.add_parser("khop")
    p.add_argument("slug")
    p.add_argument("shot_list", nargs="?")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("yeu-cau")
    p.add_argument("slug")
    p.add_argument("--kieu", choices=["auto", "checklist", "thieu"], default="auto")
    p.add_argument("--nganh")
    p.add_argument("--ghi", action="store_true", help="record that the message was sent (starts the reminder clock)")
    p = sub.add_parser("nhac")
    p.add_argument("slug")
    p.add_argument("--ghi", action="store_true", help="record the reminder as sent")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("chon")
    p.add_argument("slug")
    p.add_argument("phuong_an")
    p.add_argument("--canh")
    sub.add_parser("loai")
    a = ap.parse_args(argv)
    home = a.home
    try:
        if a.cmd == "kiem":
            res = kiem(a.slug, home, a.nganh, a.ten)
            if a.json:
                _print({"moi": res["moi"], "mat": res["mat"], "tep": res["state"]["tep"]})
            else:
                print(kiem_text(res))
        elif a.cmd == "contact":
            _print(contact(a.slug, a.files, home, max(4, a.khung)))
        elif a.cmd == "tag":
            _print(tag(a.slug, a.file, a.loai, home, a.doan, a.tot, a.loi, a.cat_duoc, a.nguon, a.ghi_chu, a.xoa, a.them))
        elif a.cmd == "khop":
            res = khop(a.slug, a.shot_list, home)
            if a.json:
                _print(res)
            else:
                print(khop_text(res))
        elif a.cmd == "yeu-cau":
            print(yeu_cau(a.slug, home, a.kieu, a.nganh, a.ghi))
        elif a.cmd == "nhac":
            res = nhac(a.slug, home, a.ghi)
            if a.json:
                _print(res)
            else:
                print(res["tin"] if res["nhac"] else f"Chưa nhắc: {res['ly_do']}.")
        elif a.cmd == "chon":
            _print(chon(a.slug, a.phuong_an, home, a.canh))
        else:
            for k, v in LOAI.items():
                ai = "AI được" if v["ai"] else "chỉ thật"
                print(f"{k:14} {v['ten']} · {ai}" + (f" · nên dùng {v['route']}" if v["route"] else ""))
            print("Ngành: " + ", ".join(f"{k} ({v['ten']})" for k, v in NGANH.items()))
        return 0
    except Loi as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
