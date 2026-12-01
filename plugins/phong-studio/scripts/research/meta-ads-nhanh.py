#!/usr/bin/env python3
"""meta-ads-nhanh.py - fast Meta Ad Library pass for Agent 1 (Research).

One command replaces the slow one-ad-at-a-time pass: searches in parallel, dedupes,
ranks, downloads the images of the top N at once (fbcdn links expire), tags each image
(estimates), tags the hook angle of the text, and makes one swipe sheet.

Stdlib + numpy only. Needs ScrapeCreators (SCRAPECREATORS_API_KEY in the environment),
curl and ffmpeg/ffprobe on PATH. The key is never printed or written.

Example ($S = <plugin>/scripts; run in the workspace or set PHONG_HOME):
  python -I -X utf8 $S/research/meta-ads-nhanh.py --slug nuoc-ep-cho-be \
      --terms "nước ép cho bé;sữa cho bé" --n 12 --max-requests 6

Output (in <workspace>/san-pham/<slug>/nghien-cuu/):
  raw/meta-<term>-<DD-MM-YYYY>.json   raw API answers (never printed)
  data/meta-ads.csv                   every kept ad, ranked
  meta-ads/<rank>-<id>.jpg            images of the top N (+ -c2, -c3 for cards)
  meta-ads/swipe-sheet.png            numbered contact sheet (5x3 per sheet)
  meta-ad-library.md                  sections 1-5 filled, 6 and 7 left for the agent
"""
import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import unicodedata
from urllib.parse import urlencode, urlparse

import numpy as np

API = "https://api.scrapecreators.com"
EP_SEARCH = "/v1/facebook/adLibrary/search/ads"
EP_COMPANY_SEARCH = "/v1/facebook/adLibrary/search/companies"
EP_COMPANY_ADS = "/v1/facebook/adLibrary/company/ads"
EP_BALANCE = "/v1/account/credit-balance"  # the docs path; /v1/credit/balance answers 404
VN_TZ = dt.timezone(dt.timedelta(hours=7))
TODAY = dt.datetime.now(VN_TZ).date()
STAMP = TODAY.strftime("%d-%m-%Y")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))  # -I: only common/ is added
import phong_paths as PP  # noqa: E402

ROOT = PP.workspace()
CSV_COLS = ["rank", "library_id", "link", "page", "start_date", "run_days", "age_label", "copies",
            "format", "platforms", "body", "title", "cta", "domain", "hook_angles", "visual_tags",
            "notes", "_source", "_fetched"]


# ---------------------------------------------------------------- small helpers
def strip_accents(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D").lower()


def safe_name(s, limit=40):
    s = re.sub(r"[^\w\-]+", "-", s.strip(), flags=re.UNICODE).strip("-")
    return (s or "x")[:limit]


def clean_text(s, limit=None):
    s = unicodedata.normalize("NFKC", s or "")  # fancy bold/italic letters in ads become plain letters
    s = re.sub(r"\s+", " ", s or "").strip()
    if limit and len(s) > limit:
        s = s[: limit - 1].rstrip() + "…"
    return s


def split_list(s):
    return [x.strip() for x in re.split(r"[;\n]", s or "") if x.strip()]


def ts_to_date(ts):
    try:
        ts = int(ts)
        if ts <= 0:
            return None
        return dt.datetime.fromtimestamp(ts, VN_TZ).date()
    except Exception:
        return None


def log(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- API layer
class Api:
    def __init__(self, key, max_requests, raw_dir, reuse=False):
        self.reuse = reuse
        self.key = key
        self.max = max_requests
        self.raw_dir = raw_dir
        self.used = 0
        self.lock = threading.Lock()
        self.stop = threading.Event()
        self.stop_reason = ""
        self.rows = []  # one dict per request, for section 1 and the request log

    def _curl(self, url, extra=None):
        cmd = ["curl", "-s", "--ssl-no-revoke", "--max-time", "90", "-K", "-", "-w", "\n%{http_code}", url]
        cfg = 'header = "x-api-key: %s"\n' % self.key
        p = subprocess.run(cmd, input=cfg.encode(), capture_output=True)
        out = p.stdout
        i = out.rfind(b"\n")
        body, code = out[:i], out[i + 1:].decode("ascii", "ignore").strip()
        return (int(code) if code.isdigit() else 0), body

    def balance(self):
        """Not counted against max-requests (it is not a search). Returns an int or None."""
        try:
            code, body = self._curl(API + EP_BALANCE)
            return json.loads(body.decode("utf-8", "replace")).get("creditCount") if code == 200 else None
        except Exception:
            return None

    def get(self, endpoint, params, fname, label, kind):
        """One counted request. Returns (data|None, row)."""
        row = {"label": label, "kind": kind, "endpoint": endpoint, "params": params, "http": None,
               "count": 0, "total": None, "charged": 0, "file": fname, "note": ""}
        cached = os.path.join(self.raw_dir, fname)
        if self.reuse and os.path.exists(cached):
            try:
                data = json.load(open(cached, encoding="utf-8"))
                res = results_of(data)
                row.update(http=200, count=len(res), total=data.get("searchResultsCount"), note="reused today's raw file: 0 requests, 0 credits")
                with self.lock:
                    self.rows.append(row)
                return data, row
            except Exception:
                pass
        with self.lock:
            if self.stop.is_set():
                row["note"] = "skipped (stopped: %s)" % self.stop_reason
                self.rows.append(row)
                return None, row
            if self.used >= self.max:
                row["note"] = "skipped (max-requests %d reached)" % self.max
                self.rows.append(row)
                return None, row
            self.used += 1
            row["n"] = self.used
        url = API + endpoint + "?" + urlencode(params)
        row["time"] = dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
        try:
            code, body = self._curl(url)
        except Exception as e:  # curl missing, etc.
            code, body = 0, b""
            row["note"] = "curl error: %s" % type(e).__name__
        row["http"] = code
        if code in (401, 402, 429):
            with self.lock:
                self.stop.set()
                self.stop_reason = "HTTP %d" % code
            row["note"] = "HTTP %d - STOPPED, no retry" % code
        data = None
        if code == 200:
            try:
                data = json.loads(body.decode("utf-8", "replace"))
                with open(os.path.join(self.raw_dir, fname), "wb") as f:
                    f.write(body)
                row["charged"] = data.get("credits_charged") or 0
                res = data.get("searchResults") if data.get("searchResults") is not None else data.get("results")
                row["count"] = len(res or [])
                row["total"] = data.get("searchResultsCount")
            except Exception:
                data = None
                row["note"] = "bad JSON"
        elif not row["note"]:
            row["note"] = "HTTP %s" % code
        with self.lock:
            self.rows.append(row)
        return data, row


def results_of(data):
    if not data:
        return []
    r = data.get("searchResults")
    if r is None:
        r = data.get("results")
    return r or []


# ---------------------------------------------------------------- normalise one ad
ANGLES = [  # (tag, regex on NFKC-lowercased text; accents kept so "bé" does not match "be", "còn" not "con")
    ("giam-gia/freeship/%", r"giảm (giá|ngay|đến|tới|\d)|\bsale\b|khuyến mãi|ưu đãi|free ?ship|miễn phí (vận chuyển|ship|giao)|đồng giá|\bvoucher\b|mã giảm|\b\d{1,2}\s?%|\bcombo\b"),
    ("khan-cap/chi-con", r"chỉ còn|hôm nay|\bgấp\b|nhanh tay|số lượng có hạn|sắp hết|duy nhất|cuối cùng|hết hạn|flash ?sale|chỉ trong|đừng bỏ lỡ|\bcòn \d+|kết thúc"),
    ("cau-hoi", r"\?|\bbạn có\b|có phải|tại sao|làm sao|làm thế nào|bao giờ|bao nhiêu|bạn đã|bạn muốn|\bsao (con|bé|mẹ)\b"),
    ("so-lieu", r"\b\d+([.,]\d+)?\s?(k|nghìn|ngàn|triệu|kg|ml|mg|g|tháng|tuổi|ngày|năm|lần|người|mẹ|bé|sản phẩm|hộp|chai|lọ|gói|túi|vị|loại|công dụng)\b|\d\s?%"),
    ("me-be", r"\bmẹ\b|\bbé\b|\bcon\b|em bé|trẻ em|\btrẻ\b|bà bầu|mẹ bỉm|\bbaby\b|sơ sinh|cho con|\bmom\b|\bkids?\b"),
    ("bang-chung-xh", r"đã bán|đã có \d|hàng (nghìn|ngàn|triệu|chục)|\d+\s?(mẹ|người|khách)\s?(tin|chọn|dùng)|đánh giá|\breview\b|feedback|khách hàng|uy tín|bán chạy|best ?seller|top 1|được tin dùng|được yêu thích|5 sao|chứng nhận|kiểm nghiệm|nhận xét"),
    ("qua-tang", r"quà tặng|\btặng\b|tặng kèm|mua \d+ tặng|\bgift\b|bốc thăm|giveaway|\bquà\b"),
]
ANGLES = [(t, re.compile(p)) for t, p in ANGLES]


def hook_angles(text):
    t = unicodedata.normalize("NFKC", clean_text(text)).lower()
    out = []
    for tag, rx in ANGLES:
        # the question angle only counts for the opening of the text
        if (rx.search(t[:140]) if tag == "cau-hoi" else rx.search(t[:400])):
            out.append(tag)
    return out


def pick_domain(snap):
    cands = [snap.get("link_url")]
    for c in snap.get("cards") or []:
        cands.append(c.get("link_url"))
    for u in cands:
        if u:
            try:
                h = urlparse(u if "//" in u else "//" + u).hostname
                if h:
                    return re.sub(r"^www\.", "", h)
            except Exception:
                pass
    cap = (snap.get("caption") or "").strip()
    if cap and " " not in cap and "." in cap:
        return cap.lower()
    return ""


def image_urls(snap, max_cards):
    """Ordered candidate image URLs: main image(s), card images, video previews."""
    out = []

    def add(u):
        if u and u not in out:
            out.append(u)

    for im in snap.get("images") or []:
        add(im.get("original_image_url") or im.get("resized_image_url"))
    for v in snap.get("videos") or []:
        add(v.get("video_preview_image_url"))
    for c in (snap.get("cards") or [])[:max_cards]:
        add(c.get("original_image_url") or c.get("resized_image_url") or c.get("video_preview_image_url"))
    return out[: max_cards + 1]


def normalise(ad, source):
    snap = ad.get("snapshot") or {}
    body = ((snap.get("body") or {}).get("text") or "").strip()
    cards = snap.get("cards") or []
    if (not body or "{{" in body) and cards:
        for c in cards:
            if c.get("body") and "{{" not in c["body"] and c["body"].strip():
                body = c["body"].strip()
                break
    title = (snap.get("title") or "").strip()
    if (not title or "{{" in title) and cards and cards[0].get("title") and "{{" not in cards[0]["title"]:
        title = cards[0]["title"].strip()
    sd = ts_to_date(ad.get("start_date"))
    ed = ts_to_date(ad.get("end_date"))
    if sd is None and ad.get("start_date_string"):
        try:
            sd = dt.datetime.fromisoformat(ad["start_date_string"].replace("Z", "+00:00")).astimezone(VN_TZ).date()
        except Exception:
            pass
    active = bool(ad.get("is_active"))
    if sd:
        run_days = (TODAY - sd).days if active or not ed else max((ed - sd).days, 0)
    else:
        run_days = None
    aid = str(ad.get("ad_archive_id") or ad.get("ad_id") or "")
    return {
        "id": aid,
        "collation": str(ad.get("collation_id") or aid),
        "copies": int(ad.get("collation_count") or 1),
        "active": active,
        "page": clean_text(ad.get("page_name") or snap.get("page_name") or ""),
        "page_id": str(ad.get("page_id") or ""),
        "page_deleted": bool(ad.get("page_is_deleted")),
        "start": sd,
        "run_days": run_days,
        "format": snap.get("display_format") or "",
        "platforms": [p.title() for p in (ad.get("publisher_platform") or [])],
        "body": body,
        "title": title,
        "cta": (snap.get("cta_text") or (cards[0].get("cta_text") if cards else "") or "").strip(),
        "domain": pick_domain(snap),
        "images": image_urls(snap, 4),
        "n_cards": len(cards),
        "hits_blob": strip_accents(" ".join([body, title, ad.get("page_name") or "", pick_domain(snap)]
                                            + [c.get("body") or "" for c in cards[:4]]
                                            + [c.get("title") or "" for c in cards[:4]])),
        "sources": {source},
        "term_hit": None,
    }


HIT_ORDER = ["", "words", "phrase"]


def term_level(blob, terms):
    """'phrase' = a term appears as a whole contiguous phrase; 'words' = all its words appear apart; '' = neither."""
    best = ""
    for term in terms:
        p = strip_accents(term).strip()
        if not p:
            continue
        if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", blob):
            return "phrase"
        if all(re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", blob) for w in p.split()):
            best = "words"
    return best


def age_label(days):
    if days is None:
        return ""
    return "30+" if days >= 30 else ("14-30" if days >= 14 else "<14")


# ---------------------------------------------------------------- images
def run_img_tool(args, timeout=60):
    return subprocess.run(args, capture_output=True, timeout=timeout)


def download(url, path):
    p = subprocess.run(["curl", "-s", "-L", "--ssl-no-revoke", "--max-time", "45", "-f", "-o", path, url],
                       capture_output=True)
    return p.returncode == 0 and os.path.exists(path) and os.path.getsize(path) > 1000


def probe_size(path):
    p = run_img_tool(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                      "stream=width,height", "-of", "csv=p=0", path])
    try:
        w, h = p.stdout.decode().strip().split(",")[:2]
        return int(w), int(h)
    except Exception:
        return None


def decode_rgb(path, w, h, width=256):
    th = max(16, min(1024, int(round(width * h / w))))
    p = run_img_tool(["ffmpeg", "-v", "error", "-i", path, "-vf", "scale=%d:%d:flags=area" % (width, th),
                      "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    buf = p.stdout
    if len(buf) < width * th * 3:
        return None
    return np.frombuffer(buf[: width * th * 3], dtype=np.uint8).reshape(th, width, 3)


RATIOS = [("1:1", 1.0), ("4:5", 0.8), ("9:16", 0.5625), ("16:9", 1.7778), ("1.91:1", 1.91), ("3:4", 0.75),
          ("2:3", 0.6667), ("3:2", 1.5), ("4:3", 1.3333)]


def ratio_label(w, h):
    r = w / h
    name, val = min(RATIOS, key=lambda x: abs(x[1] - r))
    return name if abs(val - r) / val < 0.08 else "%.2f" % r


def main_colours(img, k=3):
    px = img.reshape(-1, 3).astype(np.int32)
    q = (px >> 5)
    code = q[:, 0] * 64 + q[:, 1] * 8 + q[:, 2]
    counts = np.bincount(code, minlength=512)
    order = np.argsort(-counts)
    picked = []
    for c in order:
        if counts[c] == 0 or len(picked) >= k:
            break
        sel = px[code == c].mean(axis=0)
        if all(np.linalg.norm(sel - s) > 70 for s, _ in picked):
            picked.append((sel, counts[c]))
    return ["#%02x%02x%02x" % tuple(int(round(v)) for v in s) for s, _ in picked]


def text_area_pct(gray):
    gx = np.abs(np.diff(gray, axis=1)) > 36  # horizontal edge density: strokes change along x
    H, W = gx.shape
    c = 16
    h2, w2 = (H // c) * c, (W // c) * c
    cells = gx[:h2, :w2].reshape(h2 // c, c, w2 // c, c).mean(axis=(1, 3))
    return float((cells >= 0.10).mean()) * 100


def central_object_share(img):
    """Share of the frame taken by the blob(s) in the central window that differ from the border colour.
    Estimate: coarse 8px cells so thin text drops out; reports 'busy' when the border is not a flat colour."""
    H, W, _ = img.shape
    c = 8
    h2, w2 = (H // c) * c, (W // c) * c
    g = img[:h2, :w2].astype(np.float32).reshape(h2 // c, c, w2 // c, c, 3).mean(axis=(1, 3))
    gh, gw, _ = g.shape
    ring = np.zeros((gh, gw), bool)
    ring[:1, :] = ring[-1:, :] = ring[:, :1] = ring[:, -1:] = True
    bgc = np.median(g[ring], axis=0)
    busy = float(np.mean(np.std(g[ring], axis=0))) > 40
    mask = np.linalg.norm(g - bgc, axis=2) > 45
    seen = np.zeros_like(mask)
    r0, r1, c0, c1 = int(gh * .25), int(gh * .75), int(gw * .25), int(gw * .75)
    total = 0
    for y in range(gh):
        for x in range(gw):
            if mask[y, x] and not seen[y, x]:
                comp, stack, touches = [], [(y, x)], False
                seen[y, x] = True
                while stack:
                    cy, cx = stack.pop()
                    comp.append((cy, cx))
                    if r0 <= cy < r1 and c0 <= cx < c1:
                        touches = True
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < gh and 0 <= nx < gw and mask[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True
                            stack.append((ny, nx))
                if touches:
                    total += len(comp)
    return total / float(gh * gw) * 100, busy


def tag_image(path, w, h):
    img = decode_rgb(path, w, h)
    if img is None:
        return ""
    gray = img.astype(np.float32) @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
    bright = float(gray.mean()) / 255
    contrast = float(gray.std()) / 255
    bl = "dark" if bright < 0.35 else ("light" if bright > 0.65 else "mid")
    cl = "low" if contrast < 0.15 else ("high" if contrast > 0.28 else "mid")
    ta = text_area_pct(gray)
    obj, busy = central_object_share(img)
    objl = "full-bleed" if obj >= 80 else ("big" if obj >= 35 else ("medium" if obj >= 15 else "small"))
    parts = ["est:", "ratio=" + ratio_label(w, h), "size=%dx%d" % (w, h), "colors=" + "/".join(main_colours(img)),
             "bright=%.2f(%s)" % (bright, bl), "contrast=%.2f(%s)" % (contrast, cl),
             "text~%d%%" % round(ta), "centre-object~%d%%(%s%s)" % (round(obj), objl, ",busy-bg" if busy else "")]
    return " ".join(parts)


# ---------------------------------------------------------------- swipe sheet
def swipe_sheets(items, out_dir):
    """items: [(rank, path, caption)]. 5x3 tiles per sheet. Returns list of sheet paths."""
    sheets = []
    font = "C\\\\:/Windows/Fonts/arialbd.ttf"  # in a filter file the file holds C\\:/ (two backslashes)
    for si in range(0, len(items), 15):
        chunk = items[si: si + 15]
        name = "swipe-sheet.png" if si == 0 else "swipe-sheet-%d.png" % (si // 15 + 1)
        out = os.path.join(out_dir, name)
        lines, labels = [], []
        for i, (rank, path, cap) in enumerate(chunk):
            lines.append("[%d:v]scale=360:450:force_original_aspect_ratio=decrease,"
                         "pad=360:450:(ow-iw)/2:(oh-ih)/2:color=0x2b2b2b,setsar=1,format=rgb24,"
                         "drawtext=fontfile=%s:text='%s':fontcolor=white:fontsize=30:box=1:boxcolor=0xd62828@0.9:"
                         "boxborderw=6:x=8:y=8[v%d]" % (i, font, cap.replace("'", ""), i))
            labels.append("[v%d]" % i)
        script = ";\n".join(lines) + ";\n" + "".join(labels) + "concat=n=%d:v=1:a=0,tile=5x3:padding=4:color=0x111111[out]" % len(chunk)
        spath = os.path.join(out_dir, "_sheet-filter.txt")
        with open(spath, "w", encoding="utf-8") as f:
            f.write(script)
        cmd = ["ffmpeg", "-y", "-v", "error"]
        for _, path, _ in chunk:
            cmd += ["-framerate", "1", "-loop", "1", "-t", "1", "-i", path]
        cmd += ["-/filter_complex", spath, "-map", "[out]", "-frames:v", "1", out]
        p = subprocess.run(cmd, capture_output=True, timeout=180)
        os.remove(spath)
        if p.returncode == 0 and os.path.exists(out):
            sheets.append(out)
        else:
            log("swipe sheet failed: " + p.stderr.decode("utf-8", "replace")[-300:])
    return sheets


# ---------------------------------------------------------------- niche cache
def niche_status(niche):
    if not niche:
        return ""
    f = os.path.join(ROOT, "_nganh-hang", niche, "meta-ad-library.md")
    if not os.path.exists(f):
        return "niche %s: no meta-ad-library.md yet" % niche
    try:
        txt = open(f, encoding="utf-8").read(3000)
        m = re.search(r"C[ậa]p nh[ậa]t:\s*(\d{4}-\d{2}-\d{2})", txt)
        d = dt.date.fromisoformat(m.group(1)) if m else None
        if d and (TODAY - d).days <= 30:
            return "niche %s: cache FRESH (Cập nhật %s, %d days old): reuse it, this run only adds what is missing" % (niche, d, (TODAY - d).days)
        return "niche %s: cache STALE or undated (%s): make the full pass, then refresh it" % (niche, d or "no date")
    except Exception:
        return "niche %s: cache unreadable" % niche


# ---------------------------------------------------------------- main
def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Fast Meta Ad Library pass (ScrapeCreators).")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--terms", default="", help='"a;b;c"')
    ap.add_argument("--terms-file", default="", help="one term per line (or ; separated); # comments ok")
    ap.add_argument("--country", default="VN")
    ap.add_argument("--status", default="ACTIVE", choices=["ACTIVE", "INACTIVE", "ALL"])
    ap.add_argument("--media", default="IMAGE_AND_MEME", choices=["IMAGE_AND_MEME", "ALL", "IMAGE", "VIDEO", "MEME", "NONE"])
    ap.add_argument("--n", type=int, default=15, help="how many top ads get images and tags")
    ap.add_argument("--max-requests", type=int, default=15)
    ap.add_argument("--pages", type=int, default=1, help="pages per term (30 ads per page)")
    ap.add_argument("--min-days", type=int, default=0, help="drop ads that ran fewer days")
    ap.add_argument("--niche", default="")
    ap.add_argument("--brands", default="", help='"x;y": company search, then that page\'s ads (2 requests each)')
    ap.add_argument("--allow", default="", help='keep only pages whose name contains one of "a;b"')
    ap.add_argument("--deny", default="", help='drop pages whose name or domain contains one of "a;b"')
    ap.add_argument("--strict", action="store_true", help="drop ads whose text/page/domain has none of the search terms as an exact phrase")
    ap.add_argument("--search-type", default="keyword_unordered", choices=["keyword_unordered", "keyword_exact_phrase"],
                    help="exact_phrase gives fewer, cleaner hits for multi-word terms")
    ap.add_argument("--reuse", action="store_true", help="use today's raw files when they exist (no request, no credit): for a re-run or a resume")
    ap.add_argument("--product", default="", help="product name for the md title (default: the slug)")
    a = ap.parse_args()

    t0 = time.time()
    key = PP.key("scrapecreators") if PP.has_key("scrapecreators") else ""
    if not key:
        log("SCRAPECREATORS_API_KEY is not set: no key, no pass (fall back to the browser routes).")
        return 3
    terms = split_list(a.terms)
    if a.terms_file:
        for ln in open(a.terms_file, encoding="utf-8").read().splitlines():
            if ln.strip() and not ln.strip().startswith("#"):
                terms += split_list(ln)
    terms = list(dict.fromkeys(terms))
    brands = list(dict.fromkeys(split_list(a.brands)))
    if not terms and not brands:
        log("Give --terms, --terms-file or --brands.")
        return 2
    allow = [strip_accents(x) for x in split_list(a.allow)]
    deny = [strip_accents(x) for x in split_list(a.deny)]

    base = os.path.join(ROOT, "san-pham", a.slug, "nghien-cuu")
    raw_dir, data_dir, ads_dir = (os.path.join(base, d) for d in ("raw", "data", "meta-ads"))
    for d in (raw_dir, data_dir, ads_dir):
        os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(ads_dir, "*.jpg")) + glob.glob(os.path.join(ads_dir, "swipe-sheet*.png")):
        os.remove(f)  # stale files of an earlier pass

    api = Api(key, a.max_requests, raw_dir, a.reuse)
    bal_before = api.balance()
    common = {"country": a.country, "status": a.status, "media_type": a.media, "trim": "false"}
    ads = {}  # collation -> normalised ad
    amu = threading.Lock()
    brand_notes = []

    def merge(batch, source, hit_terms):
        n = 0
        for raw_ad in batch:
            ad = normalise(raw_ad, source)
            if hit_terms is not None:
                ad["term_hit"] = term_level(ad["hits_blob"], hit_terms)
            else:
                ad["term_hit"] = "phrase"
            with amu:
                cur = ads.get(ad["collation"])
                if cur is None:
                    ads[ad["collation"]] = ad
                else:
                    keep, other = (ad, cur) if (ad["start"] and (not cur["start"] or ad["start"] < cur["start"])) else (cur, ad)
                    keep["copies"] = max(keep["copies"], other["copies"])
                    keep["active"] = keep["active"] or other["active"]
                    keep["sources"] |= other["sources"]
                    keep["term_hit"] = max(keep["term_hit"], other["term_hit"], key=HIT_ORDER.index)
                    ads[ad["collation"]] = keep
            n += 1
        return n

    def term_job(term):
        cursor = ""
        for p in range(1, a.pages + 1):
            params = dict(common, query=term, search_type=a.search_type)
            if cursor:
                params["cursor"] = cursor
            fname = "meta-%s%s-%s.json" % (safe_name(term), "" if p == 1 else "-p%d" % p, STAMP)
            data, row = api.get(EP_SEARCH, params, fname, term, "keyword")
            if not data:
                return
            merge(results_of(data), "kw:" + term, [term])
            cursor = data.get("cursor") or ""
            if not cursor or not results_of(data):
                return

    def brand_job(brand):
        data, row = api.get(EP_COMPANY_SEARCH, {"query": brand}, "meta-co-%s-%s.json" % (safe_name(brand), STAMP), brand, "company search")
        if not data:
            return
        res = data.get("searchResults") or []
        nb = strip_accents(brand)
        match = [r for r in res if nb in strip_accents(r.get("name") or "")]
        if not match:
            brand_notes.append("%s: no page name contains the brand (%d pages seen); skipped" % (brand, len(res)))
            row["note"] = "no matching page"
            return
        page = max(match, key=lambda r: r.get("likes") or 0)
        brand_notes.append("%s: page '%s' (%s, %s likes)" % (brand, page.get("name"), page.get("page_id"), page.get("likes")))
        params = dict(common, pageId=page["page_id"])
        params.pop("trim", None)
        data2, row2 = api.get(EP_COMPANY_ADS, params, "meta-page-%s-%s.json" % (safe_name(brand), STAMP), brand, "company ads")
        if data2:
            merge(results_of(data2), "page:" + brand, None)

    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        list(ex.map(lambda f: f(), [(lambda t=t: term_job(t)) for t in terms] + [(lambda b=b: brand_job(b)) for b in brands]))

    # ---- filter, rank
    pool = list(ads.values())
    dropped = {"deleted page": 0, "allow list": 0, "deny list": 0, "min-days": 0, "no exact phrase (--strict)": 0}
    kept = []
    for ad in pool:
        pn = strip_accents(ad["page"])
        if ad["page_deleted"]:
            dropped["deleted page"] += 1
        elif allow and not any(x in pn for x in allow):
            dropped["allow list"] += 1
        elif deny and any(x in pn or x in strip_accents(ad["domain"]) for x in deny):
            dropped["deny list"] += 1
        elif a.min_days and (ad["run_days"] or 0) < a.min_days:
            dropped["min-days"] += 1
        elif a.strict and ad["term_hit"] != "phrase":
            dropped["no exact phrase (--strict)"] += 1
        else:
            kept.append(ad)
    kept.sort(key=lambda d: (not d["active"], d["term_hit"] != "phrase", -(d["run_days"] if d["run_days"] is not None else -1), -d["copies"]))
    for i, ad in enumerate(kept, 1):
        ad["rank"] = i
        ad["hooks"] = hook_angles(ad["title"] + " " + ad["body"])

    # ---- images of the top N, downloaded at once
    top = kept[: max(a.n, 0)]
    jobs = []
    for ad in top:
        for j, u in enumerate(ad["images"]):
            fn = "%02d-%s%s.jpg" % (ad["rank"], ad["id"], "" if j == 0 else "-c%d" % (j + 1))
            jobs.append((ad, j, u, os.path.join(ads_dir, fn)))
    ok = {}

    def dl(job):
        ad, j, u, path = job
        if download(u, path):
            sz = probe_size(path)
            if sz and min(sz) > 200:
                ok[(ad["rank"], j)] = (path, sz)
                return
        if os.path.exists(path):
            os.remove(path)

    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        list(ex.map(dl, jobs))
    # the first surviving image of an ad is its main image: rename so the main file has no -cN suffix
    for ad in top:
        have = sorted(j for (r, j) in ok if r == ad["rank"])
        ad["got"] = len(have)
        if not have:
            continue
        main_path, sz = ok[(ad["rank"], have[0])]
        want = os.path.join(ads_dir, "%02d-%s.jpg" % (ad["rank"], ad["id"]))
        if main_path != want:
            os.replace(main_path, want)
            ok[(ad["rank"], have[0])] = (want, sz)
        ad["main_path"], ad["main_size"] = ok[(ad["rank"], have[0])]

    def tag(ad):
        if "main_path" in ad:
            try:
                ad["visual"] = tag_image(ad["main_path"], *ad["main_size"])
            except Exception as e:
                ad["visual"] = "tag error: %s" % type(e).__name__

    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(tag, top))

    items = []
    for ad in top:
        if "main_path" in ad:
            cap = "#%d  %s%s" % (ad["rank"], "%dd" % ad["run_days"] if ad["run_days"] is not None else "?d",
                                  "  x%d" % ad["copies"] if ad["copies"] > 1 else "")
            items.append((ad["rank"], ad["main_path"], cap))
    sheets = swipe_sheets(items, ads_dir) if items else []

    # ---- CSV
    fetched = TODAY.isoformat()
    with open(os.path.join(data_dir, "meta-ads.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(CSV_COLS)
        for ad in kept:
            notes = []
            if "main_path" in ad and any(x in ad["hooks"] for x in ("me-be",)):
                notes.append("ad may show a real child: reference only, nothing saved beyond the ad image")
            if ad["term_hit"] != "phrase":
                notes.append("search words only apart (loose match)" if ad["term_hit"] else "no search term in text/page/domain: matched by chance?")
            if ad["n_cards"]:
                notes.append("%d cards" % ad["n_cards"])
            if ad["rank"] <= len(top) and ad.get("got", 0) == 0:
                notes.append("no usable image (<=200 px or download failed)")
            w.writerow([ad["rank"], ad["id"], "https://www.facebook.com/ads/library/?id=" + ad["id"], ad["page"],
                        ad["start"].isoformat() if ad["start"] else "", "" if ad["run_days"] is None else ad["run_days"],
                        age_label(ad["run_days"]), ad["copies"], ad["format"], "/".join(ad["platforms"]),
                        clean_text(ad["body"], 300), clean_text(ad["title"], 120), ad["cta"], ad["domain"],
                        "|".join(ad["hooks"]), ad.get("visual", ""), "; ".join(notes),
                        "scrapecreators " + ", ".join(sorted(ad["sources"])), fetched])

    bal_after = api.balance()
    elapsed = time.time() - t0

    # ---- request log (no key)
    with open(os.path.join(raw_dir, "_requests-meta-%s.log" % STAMP), "w", encoding="utf-8") as f:
        for r in sorted(api.rows, key=lambda r: r.get("n", 999)):
            f.write("%s\t%s\t%s\t%s\thttp=%s\t%s\n" % (r.get("time", ""), r["endpoint"], urlencode(r["params"]), r["file"], r["http"], r["note"]))

    # ---- markdown
    write_md(a, base, kept, top, api, bal_before, bal_after, elapsed, dropped, brand_notes, sheets, len(pool), niche_status(a.niche), terms)

    charged = sum(r["charged"] for r in api.rows)
    tags = {}
    for ad in kept:
        for t in ad["hooks"]:
            tags[t] = tags.get(t, 0) + 1
    topang = ", ".join("%s %d" % (k, v) for k, v in sorted(tags.items(), key=lambda kv: -kv[1])[:4])
    lines = [
        "meta-ads-nhanh %s: %.0fs | requests %d/%d | credits charged %s | balance %s -> %s" % (
            a.slug, elapsed, api.used, a.max_requests, charged, bal_before, bal_after),
        "ads: %d raw-unique -> %d kept (%d active) | active 30+ days: %d | dropped: %s" % (
            len(pool), len(kept), sum(1 for d in kept if d["active"]),
            sum(1 for d in kept if d["active"] and (d["run_days"] or 0) >= 30),
            ", ".join("%s %d" % (k, v) for k, v in dropped.items() if v) or "none"),
        "images: %d ads with images of %d top | top angles: %s" % (len(items), len(top), topang or "-"),
    ]
    if api.stop.is_set():
        lines.append("STOPPED early: %s (no retry). Fall back to browser routes for the rest." % api.stop_reason)
    skipped = [r for r in api.rows if str(r["note"]).startswith("skipped")]
    if skipped:
        lines.append("skipped %d request(s): %s" % (len(skipped), skipped[0]["note"]))
    for b in brand_notes[:3]:
        lines.append("brand " + b)
    if a.niche:
        lines.append(niche_status(a.niche))
    rel = lambda p: os.path.relpath(p, ROOT).replace("\\", "/")
    lines += ["swipe sheet: " + (", ".join(rel(s) for s in sheets) or "none"),
              "csv: " + rel(os.path.join(data_dir, "meta-ads.csv")),
              "md: " + rel(os.path.join(base, "meta-ad-library.md")) + "  (agent writes sections 6 and 7 after reading the sheet)"]
    for ln in lines[:15]:
        log(ln)
    return 1 if api.stop.is_set() else 0


def short_ad(ad, with_text=True):
    d = "%s (%s d)" % (ad["start"].isoformat(), ad["run_days"]) if ad["start"] else "start unknown"
    s = "- #%d [%s](https://www.facebook.com/ads/library/?id=%s) | %s | %s | copies %d | %s | %s" % (
        ad["rank"], ad["id"], ad["id"], ad["page"] or "?", d, ad["copies"], ad["format"] or "?", ad["cta"] or "no CTA")
    if ad["domain"]:
        s += " | " + ad["domain"]
    if ad["title"]:
        s += "\n  - headline: " + clean_text(ad["title"], 120)
    if with_text and ad["body"]:
        s += "\n  - text: " + clean_text(ad["body"], 300)
    if ad["hooks"]:
        s += "\n  - angles: " + ", ".join(ad["hooks"])
    return s


def write_md(a, base, kept, top, api, bal_before, bal_after, elapsed, dropped, brand_notes, sheets, n_pool, niche_line, terms):
    name = a.product or a.slug
    L = ["# Meta Ad Library: %s (%s)" % (name, STAMP), "", "Cập nhật: %s" % TODAY.isoformat(), "",
         "Source: ScrapeCreators, made by `scripts/research/meta-ads-nhanh.py` (phong-studio). Dates and run days only: the Ad Library shows no reach. "
         "Active and long-running = \"likely profitable\", never \"proven\". Image tags are estimates. "
         "Ads may show real children: images are reference only, nothing is saved beyond the ad image itself.", "",
         "## 1. Searches and coverage", ""]
    L.append("- Filters: country %s · status %s · media %s · %d page(s) per term · min-days %d%s%s" % (
        a.country, a.status, a.media, a.pages, a.min_days,
        " · allow: %s" % a.allow if a.allow else "", " · deny: %s" % a.deny if a.deny else ""))
    L.append("- Requests: %d of max %d · credits charged %s · balance before %s, after %s · run %.0f s" % (
        api.used, a.max_requests, sum(r["charged"] for r in api.rows), bal_before, bal_after, elapsed))
    if api.stop.is_set():
        L.append("- BLOCK: stopped at %s. No retry. Gaps below must come from the browser routes." % api.stop_reason)
    if niche_line:
        L.append("- " + niche_line)
    L += ["- Ads: %d unique after dedupe by collation id -> %d kept%s" % (
        n_pool, len(kept), (" (dropped: " + ", ".join("%s %d" % (k, v) for k, v in dropped.items() if v) + ")") if any(dropped.values()) else ""),
          "- Search-term match in text/page/domain: exact phrase %d · words only apart %d · none %d (flagged in `notes`; only --strict drops them; ranking puts exact-phrase ads first)" % (
              sum(1 for d in kept if d["term_hit"] == "phrase"), sum(1 for d in kept if d["term_hit"] == "words"), sum(1 for d in kept if not d["term_hit"])),
          ""]
    L.append("| # | term / brand | type | results | total in library | credits | HTTP | note | raw file |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for r in sorted(api.rows, key=lambda r: r.get("n", 999)):
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s | `raw/%s` |" % (
            r.get("n", "-"), r["label"], r["kind"], r["count"], r["total"] if r["total"] is not None else "-", r["charged"],
            r["http"] if r["http"] is not None else "-", r["note"] or "", r["file"] if r["http"] == 200 else "-"))
    for b in brand_notes:
        L.append("- brand: " + b)
    L += ["", "## 2. Our product's own ads", "",
          "Not split automatically. Find the brand's own page in the table of section 3 and mark it here when you write section 6.", ""]
    L += ["## 3. Competitors and similar products (advertisers, all kept ads)", ""]
    byp = {}
    for ad in kept:
        byp.setdefault(ad["page"] or "?", []).append(ad)
    L.append("| advertiser | ads kept | active | longest run (days) | copies (max) | formats | CTAs | angles |")
    L.append("|---|---|---|---|---|---|---|---|")
    for p, lst in sorted(byp.items(), key=lambda kv: (-max((d["run_days"] or 0) for d in kv[1]), -len(kv[1])))[:25]:
        fm = sorted({d["format"] for d in lst if d["format"]})
        cta = sorted({d["cta"] for d in lst if d["cta"]})[:3]
        an = {}
        for d in lst:
            for t in d["hooks"]:
                an[t] = an.get(t, 0) + 1
        L.append("| %s | %d | %d | %s | %d | %s | %s | %s |" % (
            p, len(lst), sum(1 for d in lst if d["active"]), max((d["run_days"] or 0) for d in lst), max(d["copies"] for d in lst),
            ", ".join(fm), ", ".join(cta), ", ".join(k for k, _ in sorted(an.items(), key=lambda kv: -kv[1])[:3])))
    L += ["", "## 4. Similar products", "",
          "Match level (same product / competitor / similar) is not decided by the script: mark it while writing section 6. "
          "Full list with text, angles and image tags: `data/meta-ads.csv`.", ""]
    L += ["## 5. Ads by placement", ""]
    if sheets:
        L.append("Swipe sheet(s), numbered by rank (#, days run, copies): %s. Images in `meta-ads/`." % ", ".join("`meta-ads/%s`" % os.path.basename(s) for s in sheets))
        L.append("")
    for plat in ("Facebook", "Instagram", "Threads"):
        lst = [d for d in kept if plat in d["platforms"]]
        L.append("### %s (%d ads kept; top 8)" % (plat, len(lst)))
        L.append("")
        L += [short_ad(d) for d in lst[:8]] or ["- none"]
        L.append("")
    unknown = [d for d in kept if not d["platforms"]]
    if unknown:
        L += ["### Placement unknown (chưa rõ): %d ads, see the CSV" % len(unknown), ""]
    L += ["## 6. Patterns", "", "## 7. Do-not-copy list", ""]
    with open(os.path.join(base, "meta-ad-library.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
