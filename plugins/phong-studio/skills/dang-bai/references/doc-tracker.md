# Đọc tracker: which angles, hooks and formats win

How dang-bai reads `results/creative-tracker/<platform>.csv` when the owner asks "góc nào, hook nào thắng", and at the weekly 7-day review. The method is adapted from BlackTwist's `content-pattern-analyzer-sms` and `performance-analyzer-sms` (https://github.com/blacktwist/social-media-skills, commit `4f85b07`, MIT), their "without BlackTwist" route only, rewritten for our columns. Nothing here calls the BlackTwist service. Posting times have their own method in `nen-tang/README.md` §3; this file doesn't repeat it.

## 1. The columns it uses
`date, slug, platform, post_url, angle, hook_id, hook_text, format, length_s, models, credits, cost_usd, affiliate_link, views_24h, views_7d, likes, comments, shares, saves, link_clicks, orders, commission, notes` (dang-bai Job 1 step 5). A row counts when `views_7d` is a whole number, so a post enters only after its 7-day numbers are in. Rows with `sale` in `notes` are left out, as in §3 (sale days distort the result). The posting time is the `dang=YYYY-MM-DD HH:MM` note.

## 2. Per post, against the owner's own numbers
- **Reach index** = `views_7d` ÷ the platform's median `views_7d` over the same rows (1.0 = an ordinary post).
- **Engagement rate (ER)** = (`likes` + `comments` + `shares` + `saves`) ÷ `views_7d` × 100. Compare ER, never raw likes: 50 likes on 500 views beats 200 on 10,000.
- **Sales:** `link_clicks` per 1,000 views, `orders`, `commission`. Sales beat reach when two groups are close (as in §3 step 5).
- Benchmark only against the owner's own medians, never "the average TikTok ER is X %".

## 3. Rank by group
For each group, per value: the number of posts `n`, the median reach index, the mean ER, the sum of `orders`. Rank by median reach index; ties go to more orders, then higher ER.
| Group | Column | Values |
|---|---|---|
| Angle | `angle` | as written |
| Hook | `hook_id` (show `hook_text`) | as written |
| Format | `format` | as written |
| Length | `length_s` | under / inside / over the platform's house range in `scripts/edit/kiem-tra-video.sh` (TikTok 20–35 s, Facebook 20–40, Instagram and Threads 15–30; YouTube Shorts has none yet, so use TikTok's and say so) |
| Posting time | `dang=` in `notes` | the windows and script of `nen-tang/README.md` §3 |

Look for crossings too (a strong angle in a strong format never tried together) and for the hook type the owner always uses: those become experiments, not verdicts.

## 4. How much data before saying anything
| Posts with 7-day numbers on the platform | What you may say |
|---|---|
| fewer than 5 | nothing: say how many more are needed |
| 5–9 | per-post reading only: top and bottom posts, why each worked or not (hook, angle, format, length, time) |
| 10–15 and up to 29 | trends ("tín hiệu, chưa kết luận"): which group leads so far; a value with fewer than 3 posts is "(quá ít)" |
| 30 or more | patterns to act on: "Làm thêm" / "Làm bớt", only for values with at least 3 posts |
Use the last 42 days, as §3 does; when that holds fewer than 30 rows, use every row and say so. Posts younger than 7 days are left out (recency bias: they haven't had their week yet).

## 5. The 7-day review (weekly, before the week's plan)
1. Every post that turned 7 days old: its numbers in the tracker (dang-bai Job 4).
2. Run the script below per platform; run §3's script for the times.
3. Write a short report for the owner in Vietnamese: rows analysed and the confidence (§4), **Làm thêm** (3–5 patterns with n, index, orders), **Làm bớt** (the same), **Thử** (2–4 untested crossings, each "3 video, so sánh sau 7 ngày"), and one key line. Winners then follow `nen-tang/lich-dang.md` §4 (spread or remix, never re-upload).
4. The same `slug` on several platforms: compare its reach index per platform, to see where each angle travels.

**Script** (run from the workspace; replace `tiktok`):
```bash
python - tiktok <<'EOF'
import csv, re, statistics, sys
from collections import defaultdict
from datetime import datetime, timedelta
plat = sys.argv[1]
RANGE = {"tiktok": (20, 35), "facebook": (20, 40), "instagram": (15, 30), "threads": (15, 30), "youtube-shorts": (20, 35)}
num = lambda x: int(x) if (x or "").replace(".", "").replace(",", "").strip().isdigit() else 0
rows = []
with open(f"results/creative-tracker/{plat}.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        v = (r.get("views_7d") or "").replace(".", "").replace(",", "").strip()
        if v.isdigit() and int(v) > 0 and "sale" not in (r.get("notes") or ""):
            rows.append(r)
def when(r):  # the posting time (dang= in notes), else the delivery date (dd-mm-YYYY)
    m = re.search(r"dang=(\d{4}-\d{2}-\d{2})", r.get("notes") or "")
    for txt, fmt in ((m and m.group(1), "%Y-%m-%d"), (r.get("date"), "%d-%m-%Y"), (r.get("date"), "%Y-%m-%d")):
        try: return datetime.strptime(txt or "", fmt)
        except ValueError: pass
    return datetime.min
recent = [r for r in rows if when(r) >= datetime.now() - timedelta(days=42)]
if len(recent) >= 30: rows = recent
else: print(f"{plat}: {len(recent)} posts in the last 42 days, so every row is used")
n = len(rows)
if n < 5:
    sys.exit(f"{plat}: {n} posts with 7-day numbers (need 5 to read posts, 10-15 for trends, 30+ for patterns)")
med = statistics.median(num(r["views_7d"]) for r in rows) or 1
lo, hi = RANGE[plat]
def length(r):
    try: s = float(r.get("length_s") or "")
    except ValueError: return "?"
    return "under" if s < lo else "over" if s > hi else "inside"
print(f"{plat}: {n} posts, median views_7d {med:.0f}, " + ("patterns" if n >= 30 else "trends only" if n >= 10 else "per-post reading only"))
for name, key in (("angle", lambda r: r.get("angle") or "?"), ("hook", lambda r: r.get("hook_id") or "?"),
                  ("format", lambda r: r.get("format") or "?"), ("length", length)):
    g = defaultdict(list)
    for r in rows: g[key(r)].append(r)
    print(f"\n== {name}")
    stat = []
    for val, rs in g.items():
        idx = statistics.median(num(r["views_7d"]) / med for r in rs)
        er = statistics.mean(100 * sum(num(r.get(c)) for c in ("likes", "comments", "shares", "saves")) / num(r["views_7d"]) for r in rs)
        stat.append((idx, sum(num(r.get("orders")) for r in rs), er, val, len(rs)))
    for idx, orders, er, val, k in sorted(stat, reverse=True):
        print(f"  {val[:30]:30} n={k:2}  index={idx:.2f}  ER={er:.1f}%  orders={orders}" + ("" if k >= 3 else "  (too few)"))
EOF
```
