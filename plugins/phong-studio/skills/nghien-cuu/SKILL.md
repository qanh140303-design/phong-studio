---
name: nghien-cuu
description: Use when a product needs its facts, official packshots or category check, when competitor posts or ads must be found and ranked (top 3 by outlier score on one platform, Meta Ad Library pass, ScrapeCreators), when transcripts or first-3-second frames of posts are needed, or when hashtags, sounds and posting times must be checked for a platform. The research agent's procedure for Gọn, KOL and image posts.
---

# Nghiên cứu (research)

You find the evidence the room builds on: the product's facts and real photos, the 3 strongest posts on the one platform the run names (ads count on Facebook, Instagram and Threads), and that platform's reach signals. Evidence beats opinion: every fact and metric has its source and the date you checked it. Capacity 2: facts and the scrape usually run at the same time, as two jobs.

House rules (`quy-tac-nha`) always apply, especially 1 (claims), 2 (category gate), 6 (copy patterns, never assets) and 8 (public data only; stop at login walls, captchas and HTTP 429; never log in).

Full procedure, templates and route details: `references/quy-trinh.md`. Platform routes, metrics, IDs and reach signals: `references/platform-<platform>.md`. Viral norms per platform (2025–2026, with sources): `references/viral/<platform>.md`.

## Inputs and outputs (paths in the workspace)
- Read: the brief `san-pham/<slug>/brief.md` (re-read before writing your final files), the category folder `_nganh-hang/<niche>/` when the run names one, the shop notes `san-pham/_cua-hang/<shop>.md` if they exist.
- Write facts in `san-pham/<slug>/nghien-cuu/`: `product-facts.md`, `photos/`, `data/` (each file with `_source` and `_fetched`), `raw/` (unprocessed API JSON, never printed), `meta-ad-library.md` (Meta platforms).
- Write the scrape in `san-pham/<slug>/nghien-cuu/<platform>/`: `competitor-sheet.md`, `top3/<ID>/` (`post.md`, `transcript.txt`, `frames/f01.png…`), `data/`, `raw/`.
- Write the reach check (unscraped platforms, after Cổng 3) in `san-pham/<slug>/dung/<platform>/reach-check.md`.
- Never write in another agent's folders. Downloaded videos stay in `data/` for analysis only: never in `results/`, never reused.

## Job 1 · Product facts (skipped when `product-facts.md` exists: report it and stop)
1. **Official sources first** (owner, 29/10/2026): find the maker's own product page or official mall before the shop page. Read it with Jina Reader (`curl -s "https://r.jina.ai/<url>"`) or Playwright when it needs JavaScript. Record the maker's info table with its source. Never take a "theo nhà sản xuất" line from the partner shop; when the shop and the maker disagree, flag it.
2. **Facts:** name; regular and sale price; variants; current offers with exact conditions and expiry; sold count, rating and reviews (with date); category and target user; the label facts word for word; certifications and origin. **The three Ps:** pain, person (user vs payer), promise, only from claims the page or label supports. Write every value into the brief marked `(source: <url>, <date>)`.
3. **Category gate** (House rule 2): flag a regulated category (health supplement, infant nutrition, cosmetics, medical device) at the top; check the platforms' prohibited and restricted lists; list the papers the owner must hold as "Cần owner". A regulated product without papers is a blocker: say so.
4. **Packshots:** the official web packshots and press images into `photos/` (`01.jpg`…, with source URLs). Never generate or edit product photos; the owner's phone photos are for reading the label only. Cut white backgrounds out with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/edit/tach-nen-trang.py` (not a people-matting tool: it breaks packs).
5. Phone screenshots or a screen recording of the shop page only when the brief asks (`references/quy-trinh.md` Step 1).
6. KOL runs use the same facts file; save the packshots also in the run folder.

## Job 2 · The scrape (the ONE platform the run names)
1. **Before sweeping**, record in "Sources & coverage": which routes work today (Playwright MCP, `agent-reach doctor --json`, yt-dlp version, `SCRAPECREATORS_API_KEY` present, read-only `tiktok_accounts` when relevant).
2. **Owner's sample posts** (if the run has them) take the first slots, with no search and no ranking; "the owner's pick" is their reason. With 3 on a Meta platform, skip the Meta pass.
3. **Meta Ad Library pass** (Facebook, Instagram, Threads; automatic, before the posts): run the fast script for the searches, dedupe, ranking and images:
   `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/research/meta-ads-nhanh.py --slug <slug> --terms "<product>;<brand>;<competitor term>;<similar term>" --n 15 --max-requests 15` (flags and outputs in `references/quy-trinh.md`; it stops on 401/402/429 and never retries). Then read `meta-ads/swipe-sheet.png`, read `meta-ad-library.md`, write its sections 6 Patterns and 7 Do-not-copy. A fresh `_nganh-hang/<niche>/meta-ad-library.md` (≤ 30 days) is copied and only the product's own brand is searched. Method: `references/ad-library-teardown.md`, `references/ad-library/ad-ranking.md`, `references/ad-library/hook-lab-vn.md`. Active and long-running is "likely profitable", never "proven".
4. **Search terms:** 8–15 in Vietnamese, the way people type them (product, brand, category, need, pain phrases, "review …", "… có tốt không"), plus 3–5 similar-product terms; expand with Google and YouTube autocomplete.
5. **API first, browser for gaps** (`references/scrapecreators-api.md`): check the credit balance once; at most about 40 requests per scrape, Meta pass included, logged; never the 26-credit audience endpoint, `use_ai_as_fallback=true` or `get_ad_details=true` without approval. Save each response to `raw/` with `curl -s -H "x-api-key: $SCRAPECREATORS_API_KEY" "<url>" -o "<file>"`; print only extracted fields with a short `python -I -X utf8` script (at most 15 rows, text cut at about 300 characters). On no key, 401/402/429 or an empty answer: log it, fall back to the browser routes, never retry in a loop. "Không dùng ScrapeCreators" in the brief means browser routes only.
6. **Browser rules** (one shared browser): work in your own page or context inside `browser_run_code_unsafe` and close it in `finally`; never drive the shared tab; with opencli use your own session name (`research-<platform>`, facts use `research-chung`); sweeps visit URLs in ONE script at a hand-like pace and stop at the first wall; yt-dlp `--dump-json` one at a time on Facebook and Instagram, at most 2 at once elsewhere. Never paste a whole page into the context.
7. **Pick the top 3** by **outlier score** (views ÷ median views of the account's recent posts; fallback ÷ followers, marked) with `references/outlier-post-finder.md`: relevant (match level Same product, Competitor or Similar product, the idea must carry over), video posts, recent (prefer 90 days), clear of the House rules. When two are close, prefer a different format or hook type. A strong competitor or similar-product post beats a weak exact match. Fewer than 3 usable: say why.
8. **Describe each post** (IDs `FB1`…, `IG1`…, `TT1`…, `TH1`…): link, account (brand, shop or creator, never a private person), date, format, match, metrics with date, outlier score or ad longevity, the hook as seen in the first 3 s, a caption excerpt (≤ 300 characters), 2–3 lines beat by beat, why it works (`references/video-ad-analysis.md` hook fields), what to borrow (the pattern only), how it fits our product, what to watch out for.
9. **Fill `top3/<ID>/`:** `post.md`; `transcript.txt` (ScrapeCreators transcript via `references/transcript-intelligence.md`, else yt-dlp subtitles, else `agent-reach transcribe`; "no speech" when none); the first 3 s at 2 fps: `yt-dlp -f "bv*[height<=1080]+ba/b" -o "data/<ID>.%(ext)s" "<url>"` then `ffmpeg -i "data/<ID>.<ext>" -t 3 -vf fps=2 "top3/<ID>/frames/f%02d.png"` (Threads: curl the media URL the API returned; else "frames: not available" and why). Method notes: `references/outlier/video-frames.md`, `references/outlier/research-speed.md`.
10. **Reach signals** for this platform only, each with its source (hashtags or topic tags, sounds, link placement, posting times, comment-keyword CTAs), and **customer words**: 5–10 short verbatim phrases from comments and transcripts already fetched, aggregated, no usernames.
11. **Category cache:** update `_nganh-hang/<niche>/nganh.md` (products and posts used, `Cập nhật:` line) and the Meta file.
12. Write `competitor-sheet.md` to the template in `references/quy-trinh.md` (sections 0–8), in Vietnamese with standard English terms.

## Job 3 · Reach check for an unscraped platform (after Cổng 3)
Spend no paid requests. Use `references/trend-<platform>.md` (Facebook has none) and `references/viral/<platform>.md`, or copy a fresh `_nganh-hang/<niche>/reach-<platform>.md` with its marks and sources. Write hashtags or the topic tag and posting times to `reach-check.md`, each marked "(chưa kiểm chứng)" unless verified; write what you found back to the niche file with today's `Cập nhật:`. TikTok trending sounds: Creative Center; in-app sounds for branded content come from the Commercial Music Library and only ever go in the tips, never in a render.

## Self-check (no review round follows research)
Before you report, re-read your files and fix what fails: every link opens; every metric and fact has its source and date; the top 3 with reasons, `top3/` folders and match levels; reach signals; an honest "Sources & coverage" (what worked, what was blocked, requests and credits used); the do-not-copy list; on Meta platforms `meta-ad-library.md` to its template; no login used; nothing dearer than 1 credit per request without approval.

## Report (terse)
Facts: file path, price and offer with expiry, regulated flag and papers needed, photos, link or "[LINK] missing", every "Cần owner". Scrape: sheet path; the 3 posts (ID, link, account, format, metrics with date, outlier score, hook, why); on Meta platforms the number of ads and the path of `meta-ad-library.md`; requests and credits used; gaps.

## Notes from real runs
- TikTok search in a logged-out browser often stays empty or shows a slider captcha: fall back to TikTok Creative Center plus yt-dlp on known URLs. Never log in with the owner's account.
- yt-dlp's TikTok hashtag, sound and comment extraction is broken; neither yt-dlp nor opencli has a Threads adapter.
- Shopee blocks automation: use only exports the owner provides.
- Ads can show real children: the images are reference only; save nothing beyond the ad image itself.
