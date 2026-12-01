"""Start-frame check BEFORE any clip credit is spent (owner 02/12/2026, speed-up item 3).

For every scene of a run it checks the start image (c["khung"]) against the scene's trang_thai (scripts/kol/trang_thai.py):
  1. face: SFace cosine against the bible face set (A1 + the scene's angle + the portrait); POV/hands-only frames must show no face
  2. logic: ONE Gemini call for the whole run (images only, a few thousand tokens): room matches the bible room picture,
     day/night, camera, product state, required and forbidden objects, five fingers, label not garbled, no text,
     and the frames of one room agree with each other
It is not the video judge: the judge still runs once on the finished video (owner rule "chấm 1 lần").

usage: python -X utf8 $S/kol/qa/soat_khung.py <RUN> [--canh 1,3] [--khong-gemini]   ($S = <plugin>/scripts)
writes <RUN>/qa/soat-khung.json and .md; prints one PASS/YEU/FAIL line per scene with the fix sentence; exit 1 on any FAIL.
YEU = weak face (0.363-0.50): regenerate if it is free (Nano Banana) and keep the better one.
"""
import base64, json, os, sys
import cv2
import requests

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402
from trang_thai import HOP_EN, GOC_EN, kiem_truoc, nap_san_pham, tt  # noqa: E402

TEAM = PP.workspace()

RD = os.path.abspath(sys.argv[1])
ONLY = {int(x) for x in sys.argv[sys.argv.index("--canh") + 1].split(",")} if "--canh" in sys.argv else None
GEM = "--khong-gemini" not in sys.argv
MODEL = "gemini-3-flash-preview"  # free tier: Pro has 0 quota, 2.5-flash is closed (01/12/2026)
M = PP.opencv_models()
det = cv2.FaceDetectorYN.create(os.path.join(M, "yunet.onnx"), "", (320, 320), 0.6)
rec = cv2.FaceRecognizerSF.create(os.path.join(M, "sface.onnx"), "")


def P(p):
    return PP.R(p)


def faces(img):
    if img.shape[1] > 720:
        img = cv2.resize(img, (720, int(img.shape[0] * 720 / img.shape[1])))
    det.setInputSize((img.shape[1], img.shape[0]))
    _, f = det.detect(img)
    return img, ([] if f is None else list(f))


def feat(p):
    img = cv2.imread(P(p))
    if img is None:
        return None
    img, f = faces(img)
    if not f:
        return None
    f = max(f, key=lambda r: r[2] * r[3])
    return rec.feature(rec.alignCrop(img, f))


def jpg64(p, w=768):
    img = cv2.imread(P(p))
    if img.shape[1] > w:
        img = cv2.resize(img, (w, int(img.shape[0] * w / img.shape[1])))
    return base64.b64encode(cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 85])[1].tobytes()).decode()


kb = json.load(open(os.path.join(RD, "kich-ban.json"), encoding="utf-8"))
nv = json.load(open(os.path.join(TEAM, "kol", kb["nhan_vat"], "nhan-vat.json"), encoding="utf-8"))
HS = os.path.join(TEAM, "kol", kb["nhan_vat"], "ho-so")
SP = PP.san_pham(PP.san_pham_slug(kb))
if SP:
    nap_san_pham(SP)
SPK = SP.get("kiem_en") or {}
CHAN_DUNG = PP.chan_dung(kb["nhan_vat"])
loi_truoc = kiem_truoc(kb, nv)
for l in loi_truoc:
    print("KỊCH BẢN:", l)

res = {}
refs_face = {}
for i, c in enumerate(kb["canh"], 1):
    if ONLY and i not in ONLY:
        continue
    t, k = tt(c), c.get("khung")
    r = res[i] = {"canh": i, "khung": k, "loi": [], "cau_sua_en": []}
    if not k or not os.path.isfile(P(k)):
        r["ket_qua"], r["loi"] = "FAIL", ["chưa có ảnh khung"]
        continue
    if t.get("goc") in ("tay", "pov"):
        _, f = faces(cv2.imread(P(k)))
        big = [x for x in f if x[-1] >= 0.88]
        r["mat"] = None
        if big:
            r["loi"].append("thấy mặt người trong cảnh chỉ tay / góc nhìn thứ nhất")
            r["cau_sua_en"].append(GOC_EN[t["goc"]])
    else:
        names = ["mat-360/A1.png"] + ([f"mat-360/{t['mat']}.png"] if t.get("mat") and t["mat"] != "A1" else [])
        fk = feat(k)
        best = -1.0
        for n in names + [CHAN_DUNG]:
            if n not in refs_face:
                refs_face[n] = feat(n if os.path.isabs(n) else os.path.join(HS, n))
            if fk is not None and refs_face[n] is not None:
                best = max(best, float(rec.match(refs_face[n], fk, cv2.FaceRecognizerSF_FR_COSINE)))
        r["mat"] = round(best, 2)
        if fk is None:
            r["loi"].append("không tìm thấy mặt dù cảnh phải thấy mặt")
        elif best < 0.363:
            r["loi"].append(f"mặt khác người (điểm {best:.2f} < 0.36)")
            r["cau_sua_en"].append("Use exactly the face of the woman in the face reference images: same eyes, nose, lips and jawline.")
        elif best < 0.50:
            r["yeu"] = True

if GEM and res:
    if not PP.has_key("gemini"):
        sys.exit("GEMINI_API_KEY is not set (run with --khong-gemini to check faces only)")
    key = PP.key("gemini")
    parts, seen_room = [], set()
    for i, r in res.items():
        t = tt(kb["canh"][i - 1])
        ph = t.get("phong") if t.get("phong") != "ngoai" else ""
        if ph and not os.path.isfile(os.path.join(HS, "nha", ph + ".png")):
            ph = ph[:2]  # R1b (with her personal things) falls back to R1
        if ph and ph not in seen_room and os.path.isfile(os.path.join(HS, "nha", ph + ".png")):
            seen_room.add(ph)
            parts += [{"text": f"Reference picture of room {ph} (her apartment, must stay identical):"},
                      {"inline_data": {"mime_type": "image/jpeg", "data": jpg64(os.path.join(HS, "nha", ph + ".png"), 640)}}]
    sheet = (SP.get("ref") or {}).get("sheet")
    if sheet and os.path.isfile(P(sheet)):
        parts += [{"text": f"Reference picture of the real product ({SPK.get('mo_ta_ref', 'the product, its label and contents')}):"},
                  {"inline_data": {"mime_type": "image/jpeg", "data": jpg64(sheet, 768)}}]
    spec = []
    for i, r in res.items():
        if not r.get("khung") or not os.path.isfile(P(r["khung"])):
            continue
        c = kb["canh"][i - 1]
        t = tt(c)
        parts += [{"text": f"START IMAGE OF SCENE {i}:"}, {"inline_data": {"mime_type": "image/jpeg", "data": jpg64(r["khung"])}}]
        spec.append(f"Scene {i}: she will say \"{c['noi']}\". Planned action: {c.get('hanh_dong_en', '')}\n"
                    f"  room: {t.get('phong', '?')} {('(' + t.get('noi_en', '') + ')') if t.get('phong') == 'ngoai' else ''}; time: {t.get('gio', '?')}; "
                    f"camera: {GOC_EN.get(t.get('goc'), '?')}\n  product at the start: {HOP_EN.get(t.get('hop'), '?')}\n"
                    f"  must be in frame: {'; '.join(t.get('co', [])) or '-'}\n  must NOT be in frame: {'; '.join(t.get('khong', [])) or '-'}")
    prompt = f"""You check START IMAGES of a short vertical video before any video is generated from them. Each start image is the first frame of an 8-second clip.
Story: {kb.get('goc', '')}
{chr(10).join(spec)}
Rules: the woman is an AI character, {nv.get('tuoi_en', 'an adult')}; {SPK.get('luat_anh', 'she never eats on camera')}. Images must have no text overlay, no watermark, no other people.
For EACH scene answer strictly:
- room: is it the same room as the matching room reference (same furniture, layout, colours)? Outside rooms ("ngoai") only need to match the description.
- time of day and light match; camera matches (a hands-only or POV frame shows NO face; POV hands enter from the bottom edge only).
- product: {SPK.get('trang_thai_hoi', 'does the product state match its product-at-the-start line exactly?')} is anything listed as NOT in frame visible? is anything required missing?
- {SPK.get('nhan', 'the product keeps the real shape and label; no garbled or invented text.')}
- hands: five natural fingers each; no extra hands; hands come from where a body could be.
- across scenes: scenes in the same room show the same room, light and outfit.
Only report real problems a viewer would notice. For every problem write "cau_sua_en": English sentences to ADD to the image prompt so the next try fixes it.
Reply JSON only: {{"canh": [{{"canh": <n>, "dat": <true|false>, "loi": ["<Vietnamese, short>"], "cau_sua_en": "<English, or empty>"}}]}}"""
    parts.append({"text": prompt})
    body = {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1}}
    rr = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                       params={"key": key}, json=body, timeout=300)
    if rr.status_code != 200:
        print(f"GEMINI {rr.status_code}: {rr.text[:300]} (faces checked only)")
    else:
        j = rr.json()
        txt = "".join(p.get("text", "") for p in j["candidates"][0]["content"]["parts"])
        try:
            g = json.loads(txt)
        except ValueError:
            g = {"canh": []}
            print("GEMINI trả lời không phải JSON:", txt[:300])
        for x in g.get("canh", []):
            r = res.get(int(x.get("canh", 0)))
            if r is None:
                continue
            if not x.get("dat", True):
                r["loi"] += x.get("loi", [])
                if x.get("cau_sua_en"):
                    r["cau_sua_en"].append(x["cau_sua_en"])
        print(f"(Gemini {MODEL}: {j.get('usageMetadata', {}).get('promptTokenCount')} token vào)")

bad = False
md = [f"# Soát khung · {os.path.basename(RD)}", ""] + [f"- KỊCH BẢN: {l}" for l in loi_truoc]
for i, r in res.items():
    r["ket_qua"] = r.get("ket_qua") or ("FAIL" if r["loi"] else "YEU" if r.get("yeu") else "PASS")
    bad |= r["ket_qua"] == "FAIL"
    line = f"cảnh {i}: {r['ket_qua']} · mặt {r.get('mat')} · " + ("; ".join(r["loi"]) or "ổn")
    print(line)
    md.append("- " + line)
    if r["cau_sua_en"]:
        fix = " ".join(r["cau_sua_en"])
        print(f"  SỬA: {fix}")
        md.append(f"  - Thêm vào prompt ảnh: {fix}")
os.makedirs(os.path.join(RD, "qa"), exist_ok=True)
json.dump({"kich_ban": loi_truoc, "canh": list(res.values())}, open(os.path.join(RD, "qa", "soat-khung.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
open(os.path.join(RD, "qa", "soat-khung.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
sys.exit(1 if bad or loi_truoc else 0)
