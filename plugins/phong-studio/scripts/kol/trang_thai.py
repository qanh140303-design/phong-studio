"""Scene state table → English lock sentences for Flow prompts, and the checklist the frame check (qa/soat_khung.py) uses.

Owner 02/12/2026 (speed-up item 3): most remakes on 01/12 came from story-logic errors (a bowl on the counter before the
story allows it, a hand opening the door from inside, a closed bowl after the lid was peeled). Each scene in kich-ban.json
now carries a "trang_thai" block, and the same block writes the prompt sentences and drives the check, so the prompt and the
check never disagree.

The product's states live in the workspace, not here: san-pham/<slug>/san-pham.json "trang_thai" = {"thu_tu": [ids in story
order, the first one = no product in frame], "en": {id: English lock sentence}, "vi": {id: Vietnamese checklist words}}.
kol.py / lo.py / qa/soat_khung.py call nap_san_pham() with that file (the run's kich-ban.json names it in "san_pham_slug").
Example: templates/workspace/san-pham/_vi-du-mien-ga/san-pham.json (khong, dong, mo_kho, dang_rot, cho, chin).
Character parts come from kol/<nv>/nhan-vat.json: "phong_en" (rooms), "phong_dem" (rooms whose picture is a night shot),
"am_nen_en" (room tone per room), "tay_en" (the hands-only sentence), "trang_phuc_en".

"trang_thai": {
  "phong": "R3",            room id from nhan-vat.json ho_so.nha (R1-R7, R1b/R3b/R5b/R7b), or "ngoai" plus "noi_en"
  "noi_en": "...",          only for "ngoai": the place, in English (office pantry, hotel desk ...)
  "gio": "ngay|dem",        day or night (must match the room picture)
  "trang_phuc": "chu_ky|o_nha|ra_ngoai",   default chu_ky (the character's signature outfit, trang_phuc_en[0])
  "goc": "truoc|nghieng|tay|pov",          truoc/nghieng = her face is seen; tay = only hands and sleeves; pov = first person
  "mat": "A1",              face reference for truoc/nghieng (A1 front, A2/A3 three-quarter, A7 looking down, A8 looking up)
  "hop": "<state id>",      the product's story state at the START of the clip (an id from san-pham.json trang_thai.thu_tu)
  "hop_sau": "...",         optional: the state at the END of the clip when the action changes it (dong -> mo_kho)
  "co": ["..."],            extra things that must be in frame (English)
  "khong": ["..."]          extra things that must NOT be in frame (English)
}
"""

# Filled by nap_san_pham() from san-pham.json; the same dict objects stay in place, so "from trang_thai import HOP_EN" sees them.
HOP_EN = {"khong": "There is NO product, no packaging and no food anywhere in the frame."}
HOP_VI = {"khong": "không có sản phẩm/đồ ăn"}
ORDER = ["khong"]


def nap_san_pham(sp):
    """Load one product's story states (san-pham.json dict) into HOP_EN / HOP_VI / ORDER."""
    t = (sp or {}).get("trang_thai") or {}
    if not t.get("thu_tu"):
        raise KeyError("san-pham.json has no trang_thai.thu_tu (the product's story states)")
    HOP_EN.clear(); HOP_EN.update(t.get("en") or {})
    HOP_VI.clear(); HOP_VI.update(t.get("vi") or {})
    ORDER[:] = list(t["thu_tu"])
    miss = [k for k in ORDER if k not in HOP_EN]
    if miss:
        raise KeyError(f"san-pham.json trang_thai.en has no sentence for: {', '.join(miss)}")

GOC_EN = {
    "truoc": "Camera in front of her at chest height, her face clearly visible.",
    "nghieng": "Camera at a three-quarter angle at chest height, her face visible from the side the reference shows.",
    "tay": "Only her hands and the sleeves at the frame edge are visible; her face is out of frame the whole time.",
    "pov": ("First-person POV: the camera is her eyes. Her face is never visible; only her own two hands enter from the bottom "
            "edge of the frame. The camera stays on the same side of any door or wall as her body."),
}

PHUC_KEY = {"chu_ky": 0, "o_nha": 1, "ra_ngoai": 2}


def tt(c):
    return c.get("trang_thai") or {}


def cau_en(c, nv, anh=False):
    """English lock sentences for one scene (anh=True: the start-image prompt, which has the room picture as a reference)."""
    t = tt(c)
    if not t:
        return ""
    out = []
    if t.get("phong") == "ngoai":
        out.append(f"Location: {t.get('noi_en', '')}".strip())
    elif t.get("phong"):
        room = (nv.get("phong_en") or {}).get(t["phong"][:2], "")
        src = "the room reference image" if anh else "the start image"
        out.append(f"Location: exactly the same room as {src}, {room}".rstrip(", ") + ".")
    if t.get("gio"):
        out.append("It is daytime, soft daylight from the window." if t["gio"] == "ngay"
                   else "It is night: dark window, warm indoor lamps only.")
    if t.get("goc"):
        out.append(GOC_EN[t["goc"]])
    if t.get("goc") in ("truoc", "nghieng"):
        phuc = nv.get("trang_phuc_en") or []
        i = PHUC_KEY.get(t.get("trang_phuc", "chu_ky"), 0)
        if i < len(phuc):
            out.append("She wears " + phuc[i].split(": ", 1)[-1] + ".")
    if t.get("hop"):
        out.append(HOP_EN[t["hop"]])
    if t.get("hop_sau") and t["hop_sau"] != t.get("hop"):
        out.append("By the end of the clip: " + HOP_EN[t["hop_sau"]][0].lower() + HOP_EN[t["hop_sau"]][1:])
    if t.get("co"):
        out.append("In frame: " + "; ".join(t["co"]) + ".")
    if t.get("khong"):
        out.append("NOT in frame: " + "; ".join(t["khong"]) + ".")
    return " ".join(out)


def kiem_vi(c):
    """Vietnamese checklist line for the judge and the owner's approval page."""
    t = tt(c)
    if not t:
        return ""
    bits = [t.get("phong", ""), "ngày" if t.get("gio") == "ngay" else "đêm" if t.get("gio") == "dem" else "",
            {"truoc": "chính diện", "nghieng": "nghiêng", "tay": "chỉ tay", "pov": "góc nhìn thứ nhất"}.get(t.get("goc"), ""),
            HOP_VI.get(t.get("hop"), "")]
    if t.get("hop_sau"):
        bits.append("→ " + HOP_VI.get(t["hop_sau"], ""))
    return " · ".join(b for b in bits if b)


def kiem_truoc(kb, nv=None):
    """Story-order check before any image is made: the product never goes back to an earlier state."""
    order = ORDER
    none = order[0]
    loi, last = [], -1
    for i, c in enumerate(kb["canh"], 1):
        t = tt(c)
        if not t:
            loi.append(f"cảnh {i}: thiếu trang_thai")
            continue
        h = t.get("hop")
        if h not in order:
            loi.append(f"cảnh {i}: hop '{h}' không hợp lệ (trạng thái của sản phẩm: {', '.join(order)}; "
                       "kich-ban.json cần san_pham_slug trỏ tới san-pham/<slug>/san-pham.json)")
            continue
        if h != none and order.index(h) < last:
            loi.append(f"cảnh {i}: hộp quay lại trạng thái trước ({HOP_VI.get(h, h)}) sau bước '{HOP_VI.get(order[last], order[last])}'")
        for k in (h, t.get("hop_sau")):
            if k and k != none and k in order:
                last = max(last, order.index(k))
        if t.get("goc") in ("truoc", "nghieng") and not t.get("mat"):
            loi.append(f"cảnh {i}: thấy mặt nhưng chưa chọn ảnh mặt tham chiếu (mat)")
        dem_rooms = set((nv or {}).get("phong_dem") or [])  # rooms whose reference picture is a night shot (nhan-vat.json)
        if t.get("phong") and t["phong"] != "ngoai" and t.get("gio") and nv and nv.get("phong_dem") is not None:
            if (t["phong"][:2] in dem_rooms) != (t["gio"] == "dem"):
                loi.append(f"cảnh {i}: phòng {t['phong']} là ảnh {'đêm' if t['phong'][:2] in dem_rooms else 'ngày'} nhưng gio = {t['gio']}")
    return loi


def chu_the_en(c, nv):
    """Who is in frame: the face anchor when her face is seen, only her hands otherwise (a face anchor in a POV prompt made faces appear)."""
    t = tt(c)
    if t.get("goc") in ("tay", "pov"):
        return nv.get("tay_en") or (f"The hands and sleeves belong to the same {nv.get('nguoi_en', 'young woman')} {nv.get('ten', '')}: "
                                    "slim natural hands with five fingers each, short nude nails.").replace("  ", " ")
    return nv.get("mat_en") or nv["anchor_en"]


def am_nen_en(c, nv=None):
    """Room tone for the clip prompt (the old voice line always said 'kitchen ambience', even in the bedroom).
    Per room from nhan-vat.json "am_nen_en" ({"R3": "soft kitchen ambience", "R2": "soft rain on the window", ...})."""
    t = tt(c)
    ph = (t.get("phong") or "")[:2]
    rooms = (nv or {}).get("am_nen_en") or {}
    if ph in rooms:
        return rooms[ph]
    if t.get("phong") == "ngoai":
        return "soft quiet room ambience of the place"
    return "soft quiet room ambience"

