> **Adapted for phong-studio (2026-12-02)** from the studio's team excerpt `ad-library-teardown/references/ad-ranking.md` (sources credited inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Ranking Meta Ad Library ads without impressions

Used in the Meta Ad Library pass (${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md, "Meta Ad Library chung") and by `${CLAUDE_PLUGIN_ROOT}/scripts/research/meta-ads-nhanh.py`. It answers one question: which competitor ads are the advertiser most likely paying to keep running?

Sources, ideas only, rewritten in our own words:
- **advertising-ops** by charlesdove977 (`skill/frameworks/apify-ad-scraping.md`, commit 980cd60, MIT): the "still active and started at least 60 days ago" winner floor. Its Apify actor and installer are not used.
- **spy-competitor-ads** by Arcads (arcads-ai/skills, commit 07052fd). That repo has **no licence**, so nothing is copied; only three ideas are restated here: rank by recurring copies then recency, drop same-name advertisers, drop tiny images.

## 1 · Why there is no reach number
For commercial ads (anything not political or social-issue), the Ad Library hides impressions, reach and spend outside the EU and UK. ScrapeCreators returns the fields (`impressions_with_index`, `reach_estimate`, `spend`), but they are empty or null for Vietnamese shop ads. Never rank by them and never write a reach figure for an ad.

What the API does give, per ad: `is_active`, `start_date` (epoch seconds) and `start_date_string`, `end_date`, `collation_id` and `collation_count`, `page_name`, `page_id`, `publisher_platform`, and `snapshot` (`body.text`, `title`, `cta_text`, `link_url`, `images[]`, `videos[]`, `cards[]`, `page_categories`).

## 2 · Clean the set first
1. **Active only** for ranking. Stopped ads may go in the sheet as history, never as winners: a dead ad that ran 90 days was switched off, which says nothing good about it.
2. **Drop keyword pollution.** A brand or keyword search often returns another company with the same or a similar name (a different shop called "Lotte…", a clinic with the product's name). Keep an ad only when its Page name, its destination domain (`snapshot.link_url`) or its copy matches the real competitor or the product type. Log what you dropped and why in "Searches and coverage".
3. **One row per creative group.** Ads with the same `collation_id` are versions of one creative. Keep one row per group (the oldest active one) and carry `collation_count` with it.
4. **Drop tiny images.** An "image" of 200 px or less on either side is a Page avatar or an icon, not an ad creative. ScrapeCreators gives no image size, so check after download:
   `ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "data/<file>"`
   and drop anything with width or height ≤ 200.

## 3 · Rank
Within the cleaned, active set:
1. **`collation_count`, highest first.** Many live copies of one creative means the advertiser is putting more money behind it. This is the best public stand-in for spend.
2. **Then recency:** for equal counts, the ad that started more recently first. A fresh copy shows the advertiser is still investing in that idea now.
3. **Tag each ad with its age label** from `hook-lab-vn.md` §3 (`chay-ben-60`, `tren-30`, `dang-len`, `moi-thu`, `chua-ro`).

**The winner floor (advertising-ops).** An ad counts as a *likely winner* only when it is **still active and started at least 60 days ago** (`is_active` true and today − start ≥ 60 days, label `chay-ben-60`). When the API takes a date filter, the floor is "started on or before today − 60 days" combined with active status; filtering on a *later* start date would cut out exactly the old ads you want.

**Picking ads for the top 3.** Prefer `chay-ben-60` ads, in rank order. Use `tren-30` ads when there are not enough. A `moi-thu` ad is a test: report it under "what they are testing", not as a top-3 winner. When two candidates are close, the House preference still applies: different format or hook type beats a third ad of the same kind.

## 4 · How to word it in the sheet
- "Active 74 days, 6 live versions: likely profitable." Never "proven", "best-selling ad" or a guessed reach.
- Give the numbers you used: start date, days, `collation_count`, active or stopped, date read.
- A repeated hook across several advertisers (see `hook-lab-vn.md` §4) is a stronger pattern than one ad with many copies.

## 5 · Budget
Ranking costs nothing: it runs on the JSON already in `raw/`. Fetch details (`/v1/facebook/adLibrary/ad`) or transcripts only for the ads that made the shortlist, within the scrape's request budget (about 40 requests in all).
