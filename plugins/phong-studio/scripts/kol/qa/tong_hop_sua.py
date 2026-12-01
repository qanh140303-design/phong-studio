"""One fix list per video (owner rule 01/12/2026): merge the judge's findings, the machine checks and the speech check into
<RUN>/qa/sua.md, free fixes first, then the credit fixes with ONE consolidated Flow prompt per scene to remake. Fix once from it.
Inputs (whatever exists): qa/giam-khao/giam-khao.json (giam_khao.py), qa/lien-mach/lien-mach.txt (kiem_lien_mach.py),
qa/final-stt.json (Scribe of the final), kich-ban.json, flow-prompts.md.
usage: python -X utf8 tong_hop_sua.py <RUN>"""
import json, os, re, sys, unicodedata

rd = os.path.abspath(sys.argv[1])
Q = os.path.join(rd, "qa")

def load(p, default=None):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default

def norm(s):
    return unicodedata.normalize("NFC", s.lower()).strip(" .,!?…")

kb = load(os.path.join(rd, "kich-ban.json"), {})
gk = load(os.path.join(Q, "giam-khao", "giam-khao.json"), {}) or {}
free, paid = [], {}

# 1. judge
for e in gk.get("loi", []):
    item = {"t": e.get("t"), "den": e.get("den"), "nguon": "giám khảo", "muc": e.get("muc"), "mo_ta": e.get("mo_ta"),
            "cach": e.get("cach_sua") or "?", "sua": e.get("sua"), "prompt": (e.get("prompt_sua") or "").strip()}
    if e.get("ton_credit") or item["cach"] in ("lam_lai_clip", "lam_lai_anh_khung"):
        paid.setdefault(e.get("canh") or 0, []).append(item)
    else:
        free.append(item)

# 2. machine continuity check
lm = os.path.join(Q, "lien-mach", "lien-mach.txt")
if os.path.exists(lm):
    for line in open(lm, encoding="utf-8"):
        m = re.search(r"cảnh\s+([\d.]+)-\s*([\d.]+) s:.*<< LỆCH MẶT", line)
        if m:
            free.append({"t": float(m.group(1)), "den": float(m.group(2)), "nguon": "máy", "muc": "nang", "mo_ta": "mặt lệch ảnh gốc trong cảnh này",
                         "cach": "che", "sua": "xem mat-nhan-vat.jpg; nếu đúng là lệch: che bằng cảnh xen thật, hoặc làm lại ảnh khung (tốn credit)", "prompt": ""})
        m = re.search(r"NHẢY MẶT ([\d.]+)->([\d.]+)", line)
        if m:
            free.append({"t": float(m.group(1)), "den": float(m.group(2)), "nguon": "máy", "muc": "chan", "mo_ta": "mặt đổi giữa 2 khung sát nhau",
                         "cach": "cat", "sua": "cắt bỏ khung đó (bo_doan) hoặc che bằng cảnh xen", "prompt": ""})
        m = re.search(r"MẶT ĐỔI QUA CHỖ CẮT ở ([\d.]+)", line)
        if m:
            free.append({"t": float(m.group(1)), "den": float(m.group(1)), "nguon": "máy", "muc": "nang", "mo_ta": "mặt đổi qua chỗ cắt",
                         "cach": "che", "sua": "xem cat-canh.jpg; che cảnh lệch bằng cảnh xen hoặc làm lại ảnh khung", "prompt": ""})

# 3. speech: repeated words in the final
st = load(os.path.join(Q, "final-stt.json"), {}) or {}
w = [x for x in st.get("words", []) if x.get("type") == "word"]
for i in range(1, len(w)):
    if norm(w[i]["text"]) and norm(w[i]["text"]) == norm(w[i - 1]["text"]):
        free.append({"t": w[i - 1]["start"], "den": w[i]["end"], "nguon": "nghe", "muc": "chan", "mo_ta": f"lặp chữ \"{w[i]['text']}\"",
                     "cach": "am_thanh", "sua": "tìm giờ chữ đầu trong qa/stt.json (dòng thời gian scene) và thêm vào kb bo_doan, dựng lại từ cat", "prompt": ""})

# 4. consolidated Flow prompt per scene to remake
fp = os.path.join(rd, "flow-prompts.md")
blocks = {}
if os.path.exists(fp):
    t = open(fp, encoding="utf-8").read()
    for m in re.finditer(r"## Cảnh (\d+).*?```\n(.*?)\n```", t, re.S):
        blocks[int(m.group(1))] = m.group(2).strip()
LOCK = "Keep exactly her face from the start image in every frame; the face never changes shape. One body, one camera position; nothing appears in frame before the story brings it in."

L = [f"# Danh sách sửa · {os.path.basename(rd)}", "",
     f"Giám khảo: {gk.get('diem', '?')}/10 · {gk.get('tong_quan', '(chưa chấm)')}", "",
     "## A · Sửa miễn phí (làm hết trong 1 lượt dựng)"]
for it in sorted(free, key=lambda x: (x["t"] if isinstance(x["t"], (int, float)) else 0)):
    L.append(f"- [{it['muc']}] {it['t']}–{it['den']} s · {it['nguon']} · {it['mo_ta']}\n  - {it['cach']}: {it['sua']}")
if not free:
    L.append("- (không có)")
L += ["", "## B · Cần làm lại (tốn credit) · 1 prompt gộp cho mỗi cảnh"]
total = 0
for canh, items in sorted(paid.items()):
    total += 24
    adds = []
    for it in items:
        if it["prompt"] and it["prompt"] not in adds:
            adds.append(it["prompt"])
    L.append(f"### Cảnh {canh} · 24 credit")
    for it in items:
        L.append(f"- [{it['muc']}] {it['t']}–{it['den']} s · {it['mo_ta']} → {it['sua']}")
    base = blocks.get(canh, "(không tìm thấy prompt cảnh này trong flow-prompts.md)")
    L += ["", "Prompt gộp (gửi Flow 1 lần):", "```", base + ("\n" + " ".join(adds) if adds else "") + "\n" + LOCK, "```", ""]
if not paid:
    L.append("- (không có)")
L += ["", f"**Tổng credit nếu làm lại hết mục B:** {total} (chờ chủ duyệt). Sau khi sửa chỉ chạy lại kiểm tra máy, không chấm lại."]
out = os.path.join(Q, "sua.md")
os.makedirs(Q, exist_ok=True)
open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
