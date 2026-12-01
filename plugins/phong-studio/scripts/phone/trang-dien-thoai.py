"""Phone page: every delivered results folder (video + caption + tips) on one private claude.ai page.

The conductor runs it after each delivery (dang-bai, after Cổng 4; $S = <plugin>/scripts, run in the workspace):
  python -I -X utf8 $S/phone/trang-dien-thoai.py --missing     list files not uploaded yet (makes a smaller
                                                               viewing copy of any video over 20 MiB)
  (upload those files with the Artifact tool: asset: true, url = "url" in .phong/trang-dien-thoai.json, or
   .phong/config.json "phone_page_url" when that file has none)
  python -I -X utf8 $S/phone/trang-dien-thoai.py --add "<path from --missing>=<returned url>" [--add ...]
  python -I -X utf8 $S/phone/trang-dien-thoai.py               build .phong/trang-dien-thoai.html
  (then republish that file to the same url)
Folders it reads: results/<platform>/<fb|ig|tt|th> <label> (<DD-MM-YYYY HHhMM>)/ with "1 caption …txt",
"2 tips-trick …txt", "<platform> <stamp>.mp4", "<platform>-khong-nhac <stamp>.mp4", "instagram-bia <stamp>.jpg".
"""
import datetime, glob, html, json, os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))  # -I drops the script folder from sys.path; this adds only common/
import phong_paths as PP  # noqa: E402

TEAM = PP.workspace()
RESULTS = PP.ws("results")
STATE = PP.ws(".phong", "trang-dien-thoai.json")
PAGE = PP.ws(".phong", "trang-dien-thoai.html")
SMALL = PP.ws(".phong", "_trang-tam")  # viewing copies of videos over the asset limit
LIMIT = 20 * 1024 * 1024
PLATS = [("tiktok", "tt", "TikTok"), ("facebook", "fb", "Facebook"), ("instagram", "ig", "Instagram"), ("threads", "th", "Threads")]
HEADERS = ["CẦN LÀM TRƯỚC KHI ĐĂNG", "FILE ĐỂ ĐĂNG", "LINK + BÌNH LUẬN GHIM / REPLY 1", "MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN", "GIỜ ĐĂNG",
           "HASHTAG / CHỦ ĐỀ", "NHÃN QUẢNG CÁO + NHÃN AI", "NHẠC", "ẢNH BÌA", "THEO DÕI SỐ LIỆU (24 giờ / 7 ngày)", "KHÁC"]
COPYABLE = {"LINK + BÌNH LUẬN GHIM / REPLY 1", "MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN"}
FOLDER = re.compile(r"^(fb|ig|tt|th) (.+) \((\d\d-\d\d-\d{4} \d\dh\d\d)\)$")
E = lambda s: html.escape(s, quote=True)


def load():
    try:
        st = json.load(open(STATE, encoding="utf-8"))
    except FileNotFoundError:
        st = {"url": "", "assets": {}}
    if not st.get("url"):
        st["url"] = PP.config().get("phone_page_url") or ""
    return st


def rel(p):
    return os.path.relpath(p, RESULTS).replace("\\", "/")


def since_date():
    """Optional "since": "DD-MM-YYYY" in trang-dien-thoai.json (owner, 27/11/2026): show only deliveries from that day on.
    The older results folders stay on disk; they are just left off the page."""
    s = load().get("since")
    return datetime.datetime.strptime(s, "%d-%m-%Y") if s else None


def folders():
    """[(platform, abbr, name, [(label, stamp, folder), newest first])]"""
    out, since = [], since_date()
    for pl, ab, name in PLATS:
        rows = []
        for d in glob.glob(os.path.join(RESULTS, pl, f"{ab} * (*)")):
            m = FOLDER.match(os.path.basename(d))
            if m and os.path.isdir(d):
                if since and datetime.datetime.strptime(m.group(3), "%d-%m-%Y %Hh%M") < since:
                    continue
                rows.append((m.group(2), m.group(3), d))
        rows.sort(key=lambda r: datetime.datetime.strptime(r[1], "%d-%m-%Y %Hh%M"), reverse=True)
        out.append((pl, ab, name, rows))
    return out


def media(pl, stamp, d):
    """Posting files of one folder, as (results-relative path, button label)."""
    items = [(f"{pl} {stamp}.mp4", "Tải video"), (f"{pl}-khong-nhac {stamp}.mp4", "Tải bản không nhạc"),
             (f"instagram-bia {stamp}.jpg", "Tải ảnh bìa")]
    return [(rel(os.path.join(d, f)), lbl) for f, lbl in items if os.path.exists(os.path.join(d, f))]


def missing(state):
    os.makedirs(SMALL, exist_ok=True)
    todo = []
    for pl, ab, name, rows in folders():
        for label, stamp, d in rows:
            for r, _ in media(pl, stamp, d):
                if r in state["assets"]:
                    continue
                src = os.path.join(RESULTS, r)
                if os.path.getsize(src) > LIMIT and src.endswith(".mp4"):
                    small = os.path.join(SMALL, os.path.basename(src))
                    if not os.path.exists(small):
                        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src, "-c:v", "libx264", "-crf", "26",
                                        "-preset", "veryfast", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", small], check=True)
                    print(f"{r}\t{small}\t(viewing copy: original is over 20 MiB)")
                else:
                    print(f"{r}\t{src}")
                todo.append(r)
    print(f"{len(todo)} file(s) to upload" if todo else "nothing to upload")


def dur(p):
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                    capture_output=True, text=True).stdout.strip())
    except ValueError:
        return 0.0


def tips_sections(text):
    out, cur = [], None
    for line in text.splitlines():
        if line.strip() in HEADERS:
            cur = [line.strip(), []]
            out.append(cur)
        elif cur is None:
            cur = ["", [line]]
            out.append(cur)
        else:
            cur[1].append(line)
    return [(h, "\n".join(b).strip("\n")) for h, b in out if "\n".join(b).strip()]


def card(pl, ab, label, stamp, d, state, newest):
    key = re.sub(r"[^a-z0-9]+", "-", f"{ab} {label} {stamp}".lower()).strip("-")
    cap_f = glob.glob(os.path.join(d, "1 caption *.txt"))
    tip_f = glob.glob(os.path.join(d, "2 tips-trick *.txt"))
    cap = open(cap_f[0], encoding="utf-8").read().strip("\n") if cap_f else "(chưa có file 1 caption)"
    tips = open(tip_f[0], encoding="utf-8").read() if tip_f else ""
    files = media(pl, stamp, d)
    main = files[0][0] if files and files[0][0].endswith(f"{pl} {stamp}.mp4") else ""
    url = state["assets"].get(main, "")
    video = (f'<video controls playsinline preload="metadata" src="{E(url)}"></video>' if url
             else '<div class="ph">Video chưa được tải lên trang</div>')
    btns = "".join(f'<button type="button" class="btn" data-save="{E(state["assets"].get(r, ""))}" data-name="{E(os.path.basename(r))}"'
                   f'{"" if state["assets"].get(r) else " disabled"}>{E(lbl)}</button>' for r, lbl in files)
    cover = next((state["assets"].get(r) for r, _ in files if r.endswith(".jpg") and state["assets"].get(r)), "")
    cover_html = f'<img class="cover" alt="Ảnh bìa" src="{E(cover)}">' if cover else ""
    tip_html = []
    for i, (h, body) in enumerate(tips_sections(tips)):
        tid = f"tip-{key}-{i}"
        copy = f'<button type="button" class="btn ghost sm" data-copy="{tid}">Chép đoạn này</button>' if h in COPYABLE else ""
        tip_html.append(f'<section class="tip"><div class="tip-h"><h4>{E(h or "GHI CHÚ")}</h4>{copy}</div><pre id="{tid}">{E(body)}</pre></section>')
    secs = dur(os.path.join(RESULTS, main)) if main else 0
    when = stamp.replace("h", ":", 1).replace("-", "/")
    return f'''
<article class="card" id="{key}">
  <div class="media">{video}{cover_html}</div>
  <div class="body">
    <p class="meta"><span class="tag{' new' if newest else ''}">{E(label)}</span><span>{E(when)}</span><span class="num">{secs:.1f} s</span></p>
    <div class="btns">{btns}</div>
    <div class="cap-h"><h3>Caption để dán</h3><button type="button" class="btn sm" data-copy="cap-{key}">Chép caption</button></div>
    <pre class="cap" id="cap-{key}">{E(cap)}</pre>
    <details class="tips"><summary>Tips &amp; trick khi đăng</summary>{"".join(tip_html)}</details>
  </div>
</article>'''


def build_tests(state):
    """Optional "tests" in trang-dien-thoai.json (owner, 27/11/2026): show only these folders, one section per test, in order.
    Each item: {"ten": "Test 1", "folder": "<platform>/<results folder>", "mo_ta": "one line"}."""
    sections, nav = [], []
    for i, t in enumerate(state["tests"]):
        d = os.path.join(RESULTS, t["folder"])
        m = FOLDER.match(os.path.basename(d))
        pl = t["folder"].split("/")[0]
        ab, name = next((a, n) for p, a, n in PLATS if p == pl)
        sid = f"test-{i + 1}"
        nav.append(f'<a href="#{sid}"><i class="dot {ab}"></i>{E(t["ten"])}</a>')
        desc = f'<p class="meta">{E(t.get("mo_ta", ""))}</p>' if t.get("mo_ta") else ""
        sections.append(f'<section class="plat" id="{sid}"><h2><i class="dot {ab}"></i>{E(t["ten"])} · {name}</h2>{desc}'
                        f'{card(pl, ab, m.group(2), m.group(3), d, state, i == len(state["tests"]) - 1)}</section>')
    return sections, nav, len(sections)


def build(state):
    sections, nav, n = [], [], 0
    if state.get("tests"):
        sections, nav, n = build_tests(state)
    for pl, ab, name, rows in ([] if state.get("tests") else folders()):
        if not rows:
            continue
        nav.append(f'<a href="#{pl}"><i class="dot {ab}"></i>{name}</a>')
        cards = "".join(card(pl, ab, lb, st, d, state, i == 0) for i, (lb, st, d) in enumerate(rows))
        n += len(rows)
        sections.append(f'<section class="plat" id="{pl}"><h2><i class="dot {ab}"></i>{name}</h2>{cards}</section>')
    title = E(state.get("title") or "Video đã giao")  # optional "title" in .phong/trang-dien-thoai.json
    page = TEMPLATE.replace("{{TITLE}}", title).replace("{{NAV}}", "".join(nav)).replace("{{SECTIONS}}", "".join(sections))
    open(PAGE, "w", encoding="utf-8").write(page)
    print(f"{PAGE}: {n} folders, {len(state['assets'])} assets; republish it to {state.get('url') or '(no url yet: first publish)'}")


TEMPLATE = '''<title>{{TITLE}}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;800&display=swap">
<style>
/* layout: one column of platform sections; each card = 9:16 video beside caption + tips, stacking on phones */
:root {
  --bg: #f4f7f9; --surface: #ffffff; --ink: #14202b; --muted: #5a6876; --line: #d9e1e8;
  --accent: #0b7f72; --accent-ink: #ffffff; --soft: #e3f2ef;
  --fb: #1877f2; --ig: #d62976; --tt: #14202b; --th: #59636e;
  --font: "Be Vietnam Pro", "Segoe UI", system-ui, sans-serif;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #0e151b; --surface: #151f28; --ink: #e6edf2; --muted: #9aa8b4; --line: #26333f;
  --accent: #39c2ad; --accent-ink: #062520; --soft: #133a35; --tt: #e6edf2; --th: #a9b4bf; color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #0e151b; --surface: #151f28; --ink: #e6edf2; --muted: #9aa8b4; --line: #26333f;
  --accent: #39c2ad; --accent-ink: #062520; --soft: #133a35; --tt: #e6edf2; --th: #a9b4bf; color-scheme: dark }
* { box-sizing: border-box }
body { background: var(--bg); color: var(--ink); font: 15px/1.55 var(--font);
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 20px 48px }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--bg) }
.wrap { max-width: 980px; margin: 0 auto; display: grid; gap: 28px }
header h1 { font-size: clamp(24px, 5vw, 34px); line-height: 1.15; margin: 0 0 8px; font-weight: 800; text-wrap: balance }
header p { margin: 0; color: var(--muted); max-width: 65ch }
.note { background: var(--soft); border-radius: 12px; padding: 12px 14px; font-size: 14px; display: grid; gap: 4px }
nav { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg); display: flex; gap: 8px; flex-wrap: wrap; padding-block: 8px }
nav a { color: var(--ink); text-decoration: none; border: 1px solid var(--line); background: var(--surface); border-radius: 999px; padding: 6px 12px; font-weight: 600; font-size: 14px; display: inline-flex; align-items: center; gap: 6px }
.dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block }
.dot.fb { background: var(--fb) } .dot.ig { background: var(--ig) } .dot.tt { background: var(--tt) } .dot.th { background: var(--th) }
.plat { display: grid; gap: 14px; scroll-margin-top: 64px }
.plat h2 { margin: 0; font-size: 22px; font-weight: 800; display: flex; align-items: center; gap: 10px }
.card { background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px; display: grid; grid-template-columns: minmax(0, 300px) minmax(0, 1fr); gap: 18px }
@media (max-width: 720px) { .card { grid-template-columns: minmax(0, 1fr) } }
.media { display: grid; gap: 10px; justify-items: center; align-content: start }
video, .ph { width: 100%; max-width: 300px; aspect-ratio: 9 / 16; border-radius: 10px; background: #000; display: block }
.ph { display: grid; place-items: center; color: #cfd8df; font-size: 14px; text-align: center; padding: 12px }
.cover { width: 96px; border-radius: 8px; border: 1px solid var(--line) }
.body { min-width: 0; display: grid; gap: 12px; align-content: start }
.meta { margin: 0; display: flex; flex-wrap: wrap; gap: 8px 12px; align-items: center; color: var(--muted); font-size: 14px }
.num { font-variant-numeric: tabular-nums }
.tag { font-weight: 600; border-radius: 999px; padding: 2px 10px; font-size: 13px; border: 1px solid var(--line); color: var(--ink) }
.tag.new { background: var(--accent); color: var(--accent-ink); border-color: var(--accent) }
.btns { display: flex; flex-wrap: wrap; gap: 8px }
.btn { font: 600 14px var(--font); border: 0; border-radius: 10px; padding: 10px 14px; background: var(--accent); color: var(--accent-ink); cursor: pointer }
.btn.sm { padding: 6px 10px; font-size: 13px }
.btn.ghost { background: transparent; color: var(--accent); border: 1px solid var(--line) }
.btn:disabled { opacity: .45; cursor: default }
.btn:focus-visible, nav a:focus-visible, summary:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px }
.cap-h, .tip-h { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap }
h3 { margin: 0; font-size: 15px } h4 { margin: 0; font-size: 12px; letter-spacing: .06em; color: var(--muted) }
pre { margin: 0; white-space: pre-wrap; word-break: break-word; font: 14px/1.6 var(--font) }
.cap { background: var(--bg); border: 1px solid var(--line); border-radius: 10px; padding: 12px }
details > summary { cursor: pointer; font-weight: 600; padding-block: 6px }
.tips { border-top: 1px solid var(--line); padding-top: 6px }
.tip { display: grid; gap: 6px; padding-block: 10px; border-bottom: 1px dashed var(--line) }
.tip:last-child { border-bottom: 0 }
.toast { position: fixed; left: 50%; transform: translateX(-50%); bottom: calc(16px + env(safe-area-inset-bottom, 0px)); background: var(--ink); color: var(--bg);
  padding: 10px 16px; border-radius: 999px; font-size: 14px; max-width: calc(100% - 32px) }
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth } }
</style>
<div class="wrap">
  <header>
    <h1>{{TITLE}}</h1>
    <p>Mỗi nền tảng xếp các lần giao từ mới đến cũ; nhãn màu là bản mới nhất. Video là file gốc để đăng (1080×1920). Bấm <b>Tải video</b> để lưu về máy, <b>Chép caption</b> để dán vào ô đăng bài.</p>
  </header>
  <div class="note">
    <span><b>Trước khi đăng:</b> nghe lại video một lần có tiếng; chỗ cần nghe kỹ nằm ở mục "Cần làm trước khi đăng" trong Tips.</span>
    <span><b>Link</b> đã điền đúng link owner gửi. Nếu trang đối tác cho link có mã (?aff=…), thay vào trước khi đăng.</span>
    <span>Bật nhãn quảng cáo (Paid partnership / Branded content) và nhãn nội dung AI như Tips hướng dẫn.</span>
  </div>
  <nav aria-label="Nền tảng">{{NAV}}</nav>
  {{SECTIONS}}
</div>
<div class="toast" id="toast" hidden></div>
<script>
const toast = (msg) => { const t = document.getElementById("toast"); t.textContent = msg; t.hidden = false; clearTimeout(toast.h); toast.h = setTimeout(() => (t.hidden = true), 2600); };
const dlReady = (async () => { try { return window.claude && window.claude.use ? await window.claude.use("downloads") : null; } catch (e) { return null; } })();
function selectText(el) { const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); }
document.addEventListener("click", async (ev) => {
  const c = ev.target.closest("[data-copy]");
  if (c) {
    const el = document.getElementById(c.dataset.copy);
    try { await navigator.clipboard.writeText(el.innerText); toast("Đã chép"); }
    catch (e) { selectText(el); toast("Đã chọn chữ, bấm Sao chép trên điện thoại"); }
    return;
  }
  const b = ev.target.closest("[data-save]");
  if (!b || b.disabled) return;
  const dl = await dlReady;
  if (!dl) { toast("Không tải được ở chế độ xem này. Mở trang bằng app Claude hoặc claude.ai."); return; }
  b.disabled = true; const label = b.textContent; b.textContent = "Đang chuẩn bị…";
  try {
    const blob = await (await fetch(b.dataset.save)).blob();
    const r = await dl.save({ filename: b.dataset.name, data: blob });
    toast(r && r.status === "delivered" ? "Đã gửi file" : "Đã lưu: " + b.dataset.name);
  } catch (e) {
    const code = e && e.code;
    toast(code === "declined" ? "Đã huỷ tải" : code === "too_large" ? "File quá lớn cho chế độ xem này" : code === "rate_limited" ? "Đang có một lượt tải, thử lại sau giây lát" : "Chưa tải được, thử lại");
  } finally { b.disabled = false; b.textContent = label; }
});
</script>
'''

def asset_url(v):
    """Git Bash rewrites an argument like /_blob/<id> into C:/Program Files/Git/_blob/<id> (26/10/2026: every
    test 3 video showed as unplayable). Keep only the /_blob/<id> part of such a value."""
    m = re.search(r"(/_blob/[0-9a-f]{32})$", v.strip())
    return m.group(1) if m else v.strip()


if __name__ == "__main__":
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    st = load()
    bad = {k: v for k, v in st["assets"].items() if asset_url(v) != v}
    if bad:
        st["assets"].update({k: asset_url(v) for k, v in bad.items()})
        json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"repaired {len(bad)} url(s) that a shell had rewritten into a local path")
    adds = [a.split("=", 1) for i, a in enumerate(sys.argv) if i and sys.argv[i - 1] == "--add"]
    if adds:
        for k, v in adds:
            st["assets"][k.strip()] = asset_url(v)
        json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"saved {len(adds)} url(s) to {STATE}")
    elif "--missing" in sys.argv:
        missing(st)
    else:
        build(st)
