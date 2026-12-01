"""Second judge (owner approved 01/12/2026): Gemini watches the finished video and reports continuity / logic / identity / speech
problems with timestamps. Treat its answers as evidence to check by eye, not as a verdict.
- Uploads the video to the Gemini Files API (the clip goes to Google: owner OK 01/12/2026), fps 8, plus the reference portrait.
- Context from the run's kich-ban.json: the story, each scene's line and intended action.
- Character (portrait, description) from kol/<nv>/nhan-vat.json; product rules from san-pham/<slug>/san-pham.json "kiem_en".
- Writes <out>/giam-khao.json and <out>/giam-khao.md. Key from the GEMINI_API_KEY env var (never printed).
usage: python -X utf8 giam_khao.py <video.mp4> <run dir> <out dir> [--pov] [--model gemini-pro-latest]"""
import base64, json, os, sys, time
import requests
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "common"))
import phong_paths as PP  # noqa: E402

V, RD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
POV = "--pov" in sys.argv
MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "gemini-pro-latest"
_kb0 = json.load(open(os.path.join(RD, "kich-ban.json"), encoding="utf-8"))
NV = PP.nhan_vat(_kb0["nhan_vat"])
SPK = PP.san_pham(PP.san_pham_slug(_kb0)).get("kiem_en") or {}
REF = PP.chan_dung(_kb0["nhan_vat"])
TEN = NV.get("ten", _kb0["nhan_vat"])
KEY = PP.key("gemini")
BASE = "https://generativelanguage.googleapis.com"
os.makedirs(OUT, exist_ok=True)

# 1. upload (resumable)
size = os.path.getsize(V)
r = requests.post(f"{BASE}/upload/v1beta/files", params={"key": KEY}, timeout=60,
                  headers={"X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
                           "X-Goog-Upload-Header-Content-Length": str(size), "X-Goog-Upload-Header-Content-Type": "video/mp4",
                           "Content-Type": "application/json"},
                  json={"file": {"display_name": os.path.basename(V)[:100]}})
r.raise_for_status()
up = r.headers["X-Goog-Upload-URL"]
with open(V, "rb") as f:
    r = requests.post(up, headers={"X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"}, data=f, timeout=600)
r.raise_for_status()
fi = r.json()["file"]
for _ in range(120):
    if fi.get("state") == "ACTIVE":
        break
    time.sleep(3)
    fi = requests.get(f"{BASE}/v1beta/{fi['name']}", params={"key": KEY}, timeout=30).json()
if fi.get("state") != "ACTIVE":
    sys.exit(f"file not active: {fi.get('state')}")

# 2. context
kb = json.load(open(os.path.join(RD, "kich-ban.json"), encoding="utf-8"))
scenes = "\n".join(f"Scene {i}: says \"{c['noi']}\" | intended action: {c.get('hanh_dong_en', '')}" for i, c in enumerate(kb["canh"], 1))
rules = [
    f"The character is {TEN}, {NV.get('mo_ta_en', 'an AI-generated adult Vietnamese woman')}; the attached portrait is her reference face.",
    *(SPK.get("luat") or []),
    f"Burned-in Vietnamese subtitles, a music bed and {SPK.get('cat_xen', 'short real-product cutaways (close-ups of the real product, no person)')} are intended.",
    "The video was sped up 1.2x on purpose.",
]
if POV:
    rules.append("This video is first-person POV: the camera is her eyes; no face should ever appear; at most her two hands, entering from the bottom or lower sides.")
if kb.get("dong_ho"):
    rules.append("A small vlog clock in the lower right is intended and jumps forward between scenes on purpose.")
if kb.get("bam_gio"):
    rules.append("A large stopwatch at the top is intended; it fast-forwards during the wait on purpose.")
prompt = f"""You are a strict video QA judge for short TikTok ads. Watch the whole video frame by frame (it is sampled at 8 fps) and listen to the audio.
Story: {kb.get('goc', '')}
{scenes}
Rules: {' '.join(rules)}

Report every problem a careful viewer would notice, with the time in seconds. Check:
Q1 camera: impossible jumps of camera position, height or lens inside a shot.
Q2 hands and bodies: extra hands, hands from impossible places, mismatched sleeves.
Q3 sides: anyone or anything acting from the wrong side of a door or wall.
Q4 objects: an object present before the story allows it, objects appearing, vanishing or teleporting between adjacent frames.
Q5 continuity between shots: room, light, clothes, props, time of night.
Q6 identity: whenever her face is visible, is it the same woman as the reference portrait in every shot? Name the shots where the face shape, eyes, nose or jaw changes.
Q7 product: {SPK.get('giam_khao_q7', 'the product keeps its real shape and label; no morphing letters.')}
Q8 physics: switches, lids, water, steam behave as the action says.
Q9 speech: repeated words, stutters, swallowed words, wrong words compared with the scene lines; voice consistency.
Q10 anything else that looks AI-generated or unnatural (eyes rolling, frozen face, warped fingers).
For EVERY problem give a detailed, ready-to-apply fix (owner rule 01/12/2026: no bare "fix the hand"). Our edit can do, for free:
cat (cut seconds out, give exact start/end), che (cover the moment with a real-food cutaway or another shot, give start/end),
anh_tinh (freeze a clean frame of the same clip, give the frame time and how long), am_thanh (cut or replace a word/sound, give times);
and, costing credits: lam_lai_anh_khung (remake the start image) or lam_lai_clip (remake the 8 s Flow clip). Prefer free fixes when they fully solve it.
When a remake is needed, write "prompt_sua": the exact English sentences to ADD to that clip's Flow prompt (what must happen, what must NOT be in frame, camera/body logic, face lock), and "canh": the scene number.
Reply in JSON only: {{"tong_quan": "<one-paragraph overall verdict in Vietnamese>", "diem": <0-10 overall quality>, "loi": [{{"t": <seconds>, "den": <seconds>, "canh": <scene number or null>, "loai": "Q1..Q10", "muc": "chan|nang|nhe", "mo_ta": "<Vietnamese, what is wrong>", "cach_sua": "cat|che|anh_tinh|am_thanh|lam_lai_anh_khung|lam_lai_clip", "sua": "<Vietnamese, step by step: exact times, what to cut/cover/freeze, or what to remake and why>", "ton_credit": <true|false>, "prompt_sua": "<English sentences to add to the Flow prompt, or empty>"}}]}}. "chan" = must fix before posting. Do not invent problems; say nothing about intended elements listed in the rules."""

ref_b64 = base64.b64encode(open(REF, "rb").read()).decode()
body = {"contents": [{"role": "user", "parts": [
    {"text": f"Reference portrait of {TEN}:"}, {"inline_data": {"mime_type": "image/png", "data": ref_b64}},
    {"file_data": {"mime_type": "video/mp4", "file_uri": fi["uri"]}, "video_metadata": {"fps": 8}},
    {"text": prompt}]}],
    "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}
r = requests.post(f"{BASE}/v1beta/models/{MODEL}:generateContent", params={"key": KEY}, json=body, timeout=600)
if r.status_code != 200:
    sys.exit(f"generateContent {r.status_code}: {r.text[:400]}")
res = r.json()
txt = "".join(p.get("text", "") for p in res["candidates"][0]["content"]["parts"])
try:
    data = json.loads(txt)
except Exception:
    data = {"raw": txt}
usage = res.get("usageMetadata", {})
data["_model"], data["_tokens_in"], data["_tokens_out"] = MODEL, usage.get("promptTokenCount"), usage.get("candidatesTokenCount")
json.dump(data, open(os.path.join(OUT, "giam-khao.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
lines = [f"# Giám khảo Gemini · {os.path.basename(V)}", f"Model {MODEL} · {data['_tokens_in']} token vào", "",
         f"**Điểm:** {data.get('diem', '?')}/10", "", data.get("tong_quan", data.get("raw", "")), ""]
for e in data.get("loi", []):
    lines.append(f"- [{e.get('muc')}] {e.get('t')}–{e.get('den')} s · cảnh {e.get('canh')} · {e.get('loai')}: {e.get('mo_ta')}")
    lines.append(f"  - Cách sửa ({e.get('cach_sua')}{', TỐN CREDIT' if e.get('ton_credit') else ', 0 credit'}): {e.get('sua')}")
    if e.get("prompt_sua"):
        lines.append(f"  - Thêm vào prompt Flow: {e.get('prompt_sua')}")
open(os.path.join(OUT, "giam-khao.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))
requests.delete(f"{BASE}/v1beta/{fi['name']}", params={"key": KEY}, timeout=30)  # do not keep the clip on Google's side
