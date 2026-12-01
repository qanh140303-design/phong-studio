# nen-tang: platform playbook for dang-bai

One file per platform with what matters at the moment of posting, each fact dated and sourced (written 02-12-2026):

| File | Use it for |
|---|---|
| `tiktok.md`, `facebook.md`, `instagram.md`, `threads.md`, `youtube-shorts.md` | file and upload limits, length, caption and hashtag limits, link and affiliate routes, disclosure facts for the owner, posting frequency, cross-posting, what the system rewards, start windows for Vietnam |
| `lich-dang.md` | the week: 3 posts a day across platforms, avoiding repetition, reposting a winner |
| this README | how dang-bai uses them, the pre-post check, and how to learn the owner's own best times |

They sit on top of the room's deeper manuals and never repeat them: `nghien-cuu/references/viral/<platform>.md` (research with full sources), `noi-dung/references/captions-<platform>.md` (caption, link and comment rules), `dung/references/platform-<platform>.md` (export spec, safe zones, QA). YouTube Shorts has no manual elsewhere yet. The House rules (`quy-tac-nha`) and `dang-bai/SKILL.md` win where anything differs.

## 1. Where each file enters the procedure
- **Job 1 · posting pack, step 4 (suggested time):** §3 below first; if the tracker has too little data, the platform file's §9 start window, placed in the week's slot from `lich-dang.md` §2. Write the source next to the time: "khung tracker (chỉ số 1.4, n=6)" or "khung thử, chưa kiểm chứng cho VN".
- **Before Cổng 4:** the pre-post check in §2.
- **Cổng 4 message:** the weekly table from `lich-dang.md` §5 when the conductor runs the weekly mode.
- **After posting:** write `dang=YYYY-MM-DD HH:MM` (Vietnam time) into the tracker row's `notes` the moment the post is live (Buffer's scheduled time, or the time the owner says he posted). Without it the time analysis can't use the row.
- **At 7 days:** the winner test and remix timing in `lich-dang.md` §4.
- **Which angles, hooks, formats and lengths win:** `../doc-tracker.md` (ranking by group, minimum sample sizes, the weekly 7-day review).
- **Disclosure facts (each platform file §5)** are information for the owner. Switching on paid-partnership and AI labels is **the owner's job, before or at posting**. dang-bai does not check them and never blocks on them; the tips file keeps its one reminder line, and nothing goes on the video or in the caption.

## 2. Pre-post check (per platform, before Cổng 4)
Report any miss to the conductor for the maker to fix (`dung` for files, `noi-dung` for text); dang-bai never edits the video or rewrites the caption.
| Check | TikTok | Facebook | Instagram | Threads | YouTube Shorts |
|---|---|---|---|---|---|
| File exists, AAC mp4, 1080×1920 (`ffprobe`) | yes | yes | yes | yes | yes |
| Length fits the posting route | ≤ 10 min via API | **3–90 s via API**; longer only in the app | 3 s–15 min via API; > 3 min not recommended | ≤ 5 min | ≤ 3 min; **< 60 s if it carries baked-in music** |
| Caption length (count it) | ≤ 2,200 via API (house 100–300) | house rules | ≤ 2,200 | **≤ 500** | title ≤ 100 |
| Hashtags / topic tag | 3–5, never > 5 | 1–3 | ≤ 5 | 1 topic tag | 1–3 (> 60 voids all) |
| Links | none clickable in caption | budget: banner first, Meta One quota | product tags or bio | **≤ 5 per post**, link in reply 1 | none clickable in Shorts |
| `[LINK]` still in the text | flag in CẦN LÀM TRƯỚC KHI ĐĂNG | same | same | same | same |
| Same file already posted on this platform | stop (never re-upload) | stop | stop | stop | stop |

## 3. Learning the owner's best times from the tracker
No Vietnamese posting-time dataset with a stated sample exists for any of the five platforms (each file §9). The owner's own numbers decide.

**Method (run weekly, per platform, before the week's plan):**
1. Take the rows of `results/creative-tracker/<platform>.csv` from the last 42 days that have `dang=` in `notes` and a whole number in `views_24h`. Skip rows tagged `sale` (sale days distort the result). YouTube Shorts uses `youtube-shorts.csv` with the same columns.
2. Put each post in a window by its posting hour: sáng 06–09 · giữa sáng 09–11 · trưa 11–14 · chiều 14–17 · chiều muộn 17–19 · tối 19–21 · khuya 21–24 · đêm 00–06.
3. Divide each post's `views_24h` by the platform's median `views_24h` over the same rows. The median of these ratios per window is the window's index (1.0 = an ordinary post).
4. Trust a window only with **at least 3 posts**, and the platform only with **at least 10 posts** in total. A window becomes a default when its index is ≥ 1.0 and it is in the top two **in two weekly runs in a row** (TikTok advises judging direction over 4 weeks, `tiktok.md` §6).
5. Ties: prefer the window with more `link_clicks` and `orders` (sales over reach), then higher `views_7d`.
6. Keep one post in five in a window with fewer than 3 posts, so the map keeps learning.
7. Read it with care: the hook decides far more than the hour; compare like with like (same format and length band). The platform's own audience-activity view (TikTok Analytics → Followers, Meta Business Suite, Instagram Insights, YouTube Studio → Audience) is the tie-breaker.

**Script** (run from the workspace folder; replace `tiktok` with the platform):
```bash
python - tiktok <<'EOF'
import csv, re, statistics, sys
from collections import defaultdict
from datetime import datetime, timedelta
WIN = [(0, 6, "dem 00-06"), (6, 9, "sang 06-09"), (9, 11, "giua-sang 09-11"), (11, 14, "trua 11-14"),
       (14, 17, "chieu 14-17"), (17, 19, "chieu-muon 17-19"), (19, 21, "toi 19-21"), (21, 24, "khuya 21-24")]
plat = sys.argv[1]
since = datetime.now() - timedelta(days=42)
data = []
with open(f"results/creative-tracker/{plat}.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        notes = r.get("notes") or ""
        m = re.search(r"dang=(\d{4}-\d{2}-\d{2} \d{1,2}:\d{2})", notes)
        v = (r.get("views_24h") or "").replace(".", "").replace(",", "").strip()
        if not m or not v.isdigit() or "sale" in notes:
            continue
        t = datetime.strptime(m.group(1), "%Y-%m-%d %H:%M")
        if t >= since:
            data.append((next(n for a, b, n in WIN if a <= t.hour < b), int(v)))
if len(data) < 10:
    sys.exit(f"{plat}: only {len(data)} usable rows (need 10): use the start windows in nen-tang/{plat}.md section 9")
med = statistics.median(v for _, v in data) or 1
by = defaultdict(list)
for w, v in data:
    by[w].append(v / med)
for w, xs in sorted(by.items(), key=lambda kv: -statistics.median(kv[1])):
    print(f"{w:17} n={len(xs):2}  index={statistics.median(xs):.2f}" + ("" if len(xs) >= 3 else "  (too few)"))
EOF
```

## 4. Keeping these files current
Platforms change monthly. Re-check a file when a platform announces a change that touches posting, and all five every 3 months: update the fact, its date and source, and keep **(chưa kiểm chứng)** on anything not read in a primary source. The research behind `viral/` dates from 19–20/10/2026; the posting facts here were checked on 02-12-2026.
