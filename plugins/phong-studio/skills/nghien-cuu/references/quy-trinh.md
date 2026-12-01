# Research procedure in full

> **Adapted for phong-studio (2026-12-02)** from the studio's research manual `01-research/CLAUDE.md` (Steps 1-6, output, Meta pass, tracker). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

## Before every run

1. Read the brief. It must have the product page URL; if that's missing, stop and say so. A missing affiliate link isn't a blocker: note it, and Content will write `[LINK]`.
2. Check which data routes work today and record them under "Sources & coverage" in the sheet:
   - `agent-reach doctor --json` (YouTube, web, and Facebook and Instagram via the browser bridge).
   - Playwright MCP available (needed for the Facebook Ad Library, TikTok and Threads pages).
   - `SCRAPECREATORS_API_KEY` set or a ScrapeCreators MCP connected? Yes: the API is the first route (see "API first, browser for gaps" in Step 3). No: browser routes only, and say so in the sheet.
3. Create `output/<slug>/`, `output/<slug>/photos/`, `output/<slug>/data/`, `output/<slug>/raw/` (unprocessed API responses) and, for the scrape, `output/<slug>/top3/`.

## Workflow

### Step 1: Product facts & real photos
Read the product page with Jina Reader (`curl -s "https://r.jina.ai/<url>"`), or with Playwright when the page needs JavaScript. Record:
- **Facts:**
  - name, regular and sale price, variants
  - current offers with their exact conditions and expiry
  - sold count, rating and number of reviews (with the date)
  - category and target user
  - the label facts word for word
  - certifications and origin
- **Regulated category?** Health supplement, infant nutrition, cosmetics or medical device. Flag it at the top of the sheet, because it changes what Content may say (see House rules).
- **The three Ps:** the pain, the person (who uses it vs. who pays for it) and the promise. Use only claims the page or the label supports.
- **Real photos:** download the product images from the page into `output/<slug>/photos/` (`01.jpg`, `02.jpg`, …) and list them with their source URLs. Never generate or edit product photos: the Video Director needs the real ones.
- Write every value you add into the brief, marked `(source: <url>, <date>)`.
- **Phone screenshots** of the shop's page: use one context (390×844, `deviceScaleFactor: 3`, `isMobile`, `hasTouch`) and `page.setDefaultTimeout(10000)` for actions (keep long timeouts for page loads). Take all planned screens in one script, then read every PNG at full size in one message and retake only the bad ones. Hide only page clutter (chat bubbles, cookie banners), never the price, offer conditions, stock or warnings. Save what you learn about the shop's page (form selectors, date picker, overlays to hide) in `san-pham/_cua-hang/<shop>.md`, and read it first next time.
- **Screen recording**, only when the brief or bien-kich asks for one, in that same context and with the same clutter rule: use Playwright `recordVideo` when `.phong/moi-truong.txt` shows Playwright's video encoder; otherwise capture a timed screenshot sequence and encode it with ffmpeg.

### Step 2: Search terms
Make a short list of 8–15 terms in the market language: the product name, the brand, the category, the need it serves, pain phrases, "review <product>", "<product> có tốt không", and comparison terms.

Add 3–5 **similar-product terms** too: the best-selling rival products and brands, and nearby product types that solve the same need for the same buyer (e.g. for a hand-held fan: neck fans, mini desk fans, cooling towels). Use them when the exact product has few posts, or when its posts are weak.

Expand it with:
- Google autocomplete: `https://suggestqueries.google.com/complete/search?client=firefox&hl=vi&gl=vn&q=<keyword>`
- YouTube autocomplete: the same URL plus `&ds=yt`

### Step 3: Platform sweeps
Collect **public** data only. For every candidate post, save its URL, the date and the visible metrics in `data/`.

**API first, browser for gaps.** Token cost is the main limit: a page opened in the browser floods the context, an API call saved to a file does not.
1. **Use the `scrapecreators-api` skill first** (read its `SKILL.md` for the endpoint of each platform: keyword and hashtag search, profile posts, Ad Library search, Threads search, transcripts). Use it whenever the run's paid tools include it (the conductor passes it by default: the owner approved it on 2026-10-25); if a run leaves it out, use the free routes below. It costs 1 credit per request, so:
   - Check `/v1/account/credit-balance` once. Plan at most about 40 requests per scrape (the Meta pass included) and log the count under "Sources & coverage".
   - Never call the 26-credit `/v1/tiktok/user/audience`, nor `use_ai_as_fallback=true` / `get_ad_details=true`, without the owner's approval.
   - No key, HTTP 401/402/429, or an empty answer: log it and fall back to the browser routes. Never retry in a loop.
2. **Raw JSON goes to a file, never into the context.** Save each response with `curl -s -H "x-api-key: $SCRAPECREATORS_API_KEY" "<url>" -o "output/<slug>/raw/<platform>-<endpoint>-<term>-<DD-MM-YYYY>.json"`. Do not print it.
3. **Print only extracted fields.** Read the file with a short script (`python -I -X utf8 -c ...`; there is no `jq` on this PC) and print a compact table: link, account, date, format, metrics (views, likes, comments, shares, saves), hook (first line or first 3 s), ad start date and variations. At most 15 rows, text cut at about 300 characters. Rank the rows, then read only the shortlisted posts more deeply. Put the extracted rows in `data/` (with `_source` and `_fetched`) and in the sheet.
4. **Browser only for gaps** the API cannot fill: comments or creative visuals of a shortlisted post, a field the endpoint omits, a platform where the API is empty or blocked. Open the page, read it through a script that returns compact JSON, and close it. Never paste a whole page, snapshot or `extract` dump into the context; keep only the fields you need.

| Platform | How | Notes / stop rules |
|---|---|---|
| **Facebook** | Ad Library via Playwright MCP: `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=VN&q=<keyword>&search_type=keyword_unordered&media_type=all`. Record the advertiser, start date (→ longevity), number of variations, format, text and CTA. Posts, groups and Reels via the browser bridge: `timeout 60 opencli browser research-<platform> open "<url>"`, then `timeout 60 opencli browser research-<platform> extract`, then `timeout 60 opencli browser research-<platform> close`. Public Reels: `yt-dlp --dump-json "<url>"` gives the full caption and metrics. | Read only; never click "Send message" or interact. Never use `opencli browser … wait`. Avoid the `opencli facebook …` adapters (unreliable on this machine). |
| **Instagram** | The same browser-bridge route. `yt-dlp --dump-json` on public Reels. Carousels: `opencli browser research-<platform> screenshot` per slide (max 10). | On HTTP 429 or "login required", **stop this platform and say so**. Don't keep retrying. Never use instagrapi or a logged-in scraper. |
| **TikTok** | Playwright MCP: `https://www.tiktok.com/search?q=<keyword>`, then open the top videos. Metrics on a known URL: `yt-dlp --dump-json --skip-download "<url>"`. TikTok Creative Center (ads.tiktok.com/business/creativecenter): Top Ads, plus trending hashtags and songs for the market. Trending sounds: Higgsfield `tiktok_music_trending`. | If a login wall appears, don't log in with the owner's account; fall back to Creative Center plus yt-dlp on known URLs. yt-dlp's TikTok hashtag, sound and comment extraction is broken. |
| **Threads** | Neither yt-dlp nor opencli has a Threads adapter, so use a browser. Either the bridge (`timeout 60 opencli browser research-<platform> open "https://www.threads.com/search?q=<keyword>"`, then `extract`, then `close`) or Playwright MCP on threads.com search, profile and post pages. Record likes, replies, reposts and shares as shown. | Public posts only. On a login wall or a block, stop this platform and say so; never log in. |
| Marketplaces (optional) | Competitor listings: sold counts, plus review text for pains and objections. | Shopee blocks automation. Use only exports the owner provides; never try to get around the block. |

**Transcripts** (what a video says): `yt-dlp --write-sub --write-auto-sub --sub-lang "vi,en" --skip-download -o "<scratchpad>/%(id)s" "<url>"`. If there are no subtitles, use `agent-reach transcribe "<url>"`.

**Browser rules (several agents share one browser; use it only for the gaps above).** The product facts and the scrape run at the same time on the same Playwright browser and the same opencli bridge.
- In Playwright, do your browser work in `browser_run_code_unsafe`, on a page of your own that the script opens at its start and closes in a `finally` block at its end. Nothing relies on state left by an earlier call. On this PC the Playwright MCP runs on a persistent profile, where `page.context().browser()` is null, so use this snippet; it works either way:
  ```js
  const br = page.context().browser()
  const ctx = br ? await br.newContext({ locale: "vi-VN", timezoneId: "Asia/Ho_Chi_Minh" }) : null
  const p = ctx ? await ctx.newPage() : await page.context().newPage()
  if (!ctx) await p.setExtraHTTPHeaders({ "Accept-Language": "vi-VN,vi;q=0.9" })
  try { /* your pages, through p */ } finally { if (ctx) await ctx.close(); else await p.close() }
  ```
  On the shared profile the timezone stays the machine's: read dates as the page shows them. Never close the shared context. Don't drive the shared tab (`page` itself, `browser_navigate`, `browser_click`, `browser_snapshot`, `browser_take_screenshot`): screenshot your own pages with `p.screenshot()`. Never pick a context or page by its index, and close only your own.
- With opencli, use your own session name: `opencli browser research-<platform> ...` (the product facts use `research-chung`).
- Metric and ID sweeps: visit a list of URLs in ONE script, one page after another, each with its own wait and wall check, and a pause between pages close to the pace of browsing by hand. Return compact JSON (metrics, ids, dates) and save the full JSON to `data/` with `_source` and `_fetched`. Never one page per turn. The stop rules still apply page by page: the script stops at the first login wall, captcha or HTTP 429 and returns what it has. Reading a shortlisted post in depth (caption, what it shows, comments, transcript) may take its own turns.
- yt-dlp `--dump-json`: Facebook and Instagram fetches stay one at a time. Elsewhere run at most 2 at once (`xargs -P 2`), one error file per ID, through a wrapper that exits 255 on HTTP 429 so xargs stops launching new ones; record the 429 under "Sources & coverage".
- From big sweeps and searches, print only the candidate rows and counts; the full output stays in `data/`. Limit what you print, not what you fetch.

### Step 4: Pick the top 3 on the platform
Score every candidate, and say which numbers are estimates:

| Metric | Formula / rule | What it tells you |
|---|---|---|
| Engagement rate (ER) | (likes + comments + shares + saves) ÷ views (for text posts: ÷ followers) | General resonance |
| **Outlier score** | views ÷ median views of the account's recent posts (fallback: ÷ followers, marked as fallback) | Whether the *content* won, not just a big account |
| Share rate / save rate | shares ÷ views, saves ÷ views | The strongest virality signals |
| Buying-intent comments | share of comments asking the price, "xin link", "inbox" or where to buy | Sales potential |
| **Ad longevity** | today − the ad's start date. 30+ days still running usually means it's profitable | Paid winners (Facebook) |

Rank the candidates by **outlier score** (`outlier-post-finder`; the fallback ÷ followers is marked), and keep the **top 3** that are:
- relevant: the idea must carry over to our product (see the match levels below)
- video posts, since the team makes a video (a text or carousel post only when the platform has too few videos, said in the sheet)
- recent (prefer the last 90 days)
- clear of the House rules (a risky post drops out, and the next one moves up)

When two are close, prefer the one that differs in format or hook type: three different winners make a richer framework.

**Match levels.** Tag every post with one:

| Match | What it is | Use it when |
|---|---|---|
| **Same product** | A post about this exact product | Always welcome if it's strong |
| **Competitor** | A rival product of the same type | Freely |
| **Similar product** | Another product for the same need, buyer or use moment (e.g. another baby-care item, another kitchen gadget) | Its hook, format and beats would work with our product swapped in |

A strong post about a competitor or a similar product beats a weak post about the exact product. Don't fill a slot with a weak exact-match post just because it names our product. Skip a post whose idea depends on something our product doesn't have (a feature, a price point, a result).

If a platform has fewer usable posts than that, give what you found and say why.

### Step 5: Describe each post
Give each post an ID by platform and rank: `FB1`–`FB3` · `IG1`–`IG3` · `TT1`–`TT3` · `TH1`–`TH3`. Fill its `top3/<ID>/` folder (see "Your job in the `research` stage"). In the sheet, record for each one:
- **Basics:**
  - the link
  - the account (a brand, shop or creator page, never a private individual)
  - the date
  - the format: UGC review, unboxing, problem → solution, comparison, tutorial, storytime, talking head, faceless text + B-roll, carousel, text post, …
  - **match:** Same product, Competitor (<their product>) or Similar product (<what it is>)
- **Metrics,** with the date checked, plus the outlier score or ad longevity.
- **Hook:**
  - for videos, the first 3 seconds: opening visual, on-screen text, spoken line and sound
  - for text posts, the first line
- **Content:**
  - a quoted caption excerpt of at most ~300 characters
  - 2–3 lines on what the video or post shows, beat by beat
- **Why it works:** 2–3 bullets (hook type, proof, offer, format, comments). Use `video-ad-analysis` for the framework.
- **What to borrow:** the pattern Content can copy (structure, beat timing, hook type, CTA mechanic). Never the wording or the footage.
- **How it fits our product** (Competitor and Similar product posts): one line on how the idea maps to our product, e.g. "same 'before/after in 3 s' hook, shown with our product's real result from the label".
- **Watch out:** any claim or tactic that breaks the House rules. It also goes on the do-not-copy list. For a Competitor or Similar product post, the other product's claims, prices, offers and results never carry over to ours.

### Step 6: Reach signals & customer words
For the scraped platform only (the list below covers each platform), each with its source:
- **Facebook:**
  - hashtags used on the winning posts in this niche
  - the link route the winners use: a native Facebook × Shopee banner, the post, or the first comment (and links that show as plain text, a sign of Meta One's link cap)
  - posting times observed
- **Instagram:** hashtags (broad and niche), trending Reels audio if it's visible, and posting times.
- **TikTok:**
  - trending sounds that fit, each with its link (Creative Center, `tiktok_music_trending`)
  - trending hashtags
  - comment-keyword CTAs seen on winners
- **Threads:**
  - the topic tags the winners use
  - how they place links (in the post or in a reply)
  - the conversation hooks that drew replies

**Customer words:** 5–10 short phrases from the comments and transcripts you already fetched, verbatim and in the market language (pains, doubts, desires). Don't run `comment-mining` for them. Keep them aggregated: no usernames or personal details.

## Output: `output/<slug>/competitor-sheet.md`

```
# Competitor sheet: <product> · <platform> (<date>)
## 0. Product (name · price · offers + expiry · regulated flag · three Ps · photo list · affiliate link, or "[LINK] missing"; points to chung/output/<slug>/product-facts.md)
## 1. Sources & coverage (what worked, what was blocked, gaps, requests and credits used)
## 2. Top 3 by outlier score (one line each: ID · link · outlier score · views · why it ranks; then the posts not kept and why)
## 3. <ID 1> (link · account · date · format · match · metrics · outlier score · hook (first 3 s) · content · why it works · what to borrow · how it fits our product · watch out · paths to top3/<ID>/)
## 4. <ID 2> (same fields)
## 5. <ID 3> (same fields)
## 6. Reach signals for this platform (hashtags / topic tags · sounds · link placement · posting times, with sources)
## 7. Customer words (verbatim phrases, aggregated)
## 8. Do-not-copy list
```

## Meta Ad Library chung (automatic Meta pass)

For Facebook, Instagram and Threads, the `research-<platform>` agent runs this pass **automatically, inside the scrape and before it picks the posts**. TikTok gets no pass. It reads the brief and `chung/output/<slug>/product-facts.md` (or the brief alone while the facts are still being written), and writes only:
- `san-pham/<slug>/nghien-cuu/meta-ad-library.md`: the Meta Ad Library findings.
- `san-pham/<slug>/nghien-cuu/raw/`: the unprocessed API JSON (never printed into the context).

The top 3 may include ads from it. Ads rank by longevity and versions, since the Ad Library shows no reach.

How:
1. Use `ad-library-teardown` (method) with `scrapecreators-api` (`/v1/facebook/adLibrary/search/ads`, `/company/ads`, `/search/companies`, `/ad`). Country VN, active ads first. Search the product and brand, the direct competitors, and 3–5 similar-product terms from Step 2. Browser only for gaps (see Step 3). It shares the scrape's request budget (about 40 in all), logged in the file.
2. Keep ads for all three placements: Facebook, Instagram and Threads. Tag each ad with the placements it runs on (from the API's publisher platforms, else "chưa rõ").
3. For each ad that matters, extract only: library ID and link (`https://www.facebook.com/ads/library/?id=<id>`), advertiser and Page, start date and longevity (today − start date), number of versions, format, placements, primary text (cut at about 300 characters), headline, CTA, destination domain, match level (Same product, Competitor, Similar product), and one line on why it works.
4. Write `meta-ad-library.md` in the brief's market language:
   ```
   # Meta Ad Library: <product> (<date>)
   ## 1. Searches and coverage (term · type · filters · count · requests and credits used · blocks)
   ## 2. Our product's own ads (if any)
   ## 3. Competitors (advertiser · ads · longevity · angles · offers · CTAs)
   ## 4. Similar products (same fields)
   ## 5. Ads by placement (Facebook · Instagram · Threads): the 5–10 strongest per placement, with the fields in step 3
   ## 6. Patterns (angles, hooks, formats and offers that repeat; what the advertisers are testing)
   ## 7. Do-not-copy list
   ```
5. No reach claims: the Ad Library shows dates, not impressions (see the platform manuals). Active and long-running is "likely profitable", never "proven".

**How the scrape uses it.** Take the ad candidates for your placement from `meta-ad-library.md`, then search only for what is missing: organic posts, a term it did not cover, fresher data. List in "Sources & coverage" what came from the file. When a valid `meta-ad-library.md` from an earlier, interrupted run is already there, reuse it and fill only its gaps.

## Fast Meta Ad Library pass (meta-ads-nhanh.py)

Owner 26/10/2026: the Ad Library pass by hand was slow (many tool calls, one ad at a time). **Use the script for steps 1–5 of the pass above** (searches, dedupe, ranking, images, tags). It needs `SCRAPECREATORS_API_KEY` in the environment, `ffmpeg`/`ffprobe`, and numpy (so run it without `-I`; never print the key).

```
python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/research/meta-ads-nhanh.py --slug <slug> --terms "<product>;<brand>;<competitor term>;<similar term>" --n 15 --max-requests 15
```
Useful flags: `--brands "x;y"` (company search, then that page's ads; 2 requests each), `--country VN`, `--status ACTIVE`, `--media ALL` (adds video ads; their preview image is used), `--pages 2` (30 ads per page), `--min-days 14`, `--niche <slug>` (reports whether `_nganh-hang/<niche>/meta-ad-library.md` is fresh), `--allow "a;b"` / `--deny "a;b"` (keep or drop pages by name, to remove chance matches), `--search-type keyword_exact_phrase` and `--strict` (only ads whose text has the term as an exact phrase), `--reuse` (use today's raw files: no request, no credit, for a re-run or a resume). It stops at once on HTTP 401, 402 or 429 and never retries; then fall back to the browser routes (Step 3).

What it writes in `chung/output/<slug>/`: `raw/meta-*.json` (never print them), `data/meta-ads.csv` (every kept ad: rank, link, page, run days, copies, format, placements, text, headline, CTA, domain, hook angles, image tags, `_source`, `_fetched`), `meta-ads/<rank>-<id>.jpg` and `meta-ads/swipe-sheet.png` (the top N, numbered by rank, with days run and copies), and `meta-ad-library.md` with sections 1–5 filled. It prints at most 15 lines.

**Then you only read and write:**
1. Read `meta-ads/swipe-sheet.png` (one image, not 15). Open a single file in `meta-ads/` only when a tile needs a closer look.
2. Read `meta-ad-library.md`; open `data/meta-ads.csv` with a short `python -I -X utf8` script only for the rows you need.
3. Write sections **6 Patterns** and **7 Do-not-copy list** in `meta-ad-library.md`. In section 6, also mark each shortlisted ad's match level (same product, competitor, similar product) and name the brand's own ads (section 2). Fix a search that clearly returned noise (rank is by run days, so old chance matches float up): rerun with `--strict`, `--deny`, `--allow` or `--search-type keyword_exact_phrase` and `--reuse` (free).
4. Keep the script's numbers as they are: requests, credits before and after, and the term table. Add the script's request count to the scrape's budget (about 40 in all) under "Sources & coverage".

Limits to remember: the ranking is active first, then exact-phrase matches, then run days, then copies, so it still shows "likely profitable", never reach. Image tags (colours, brightness, contrast, text area, centre-object share) are estimates, not measurements. A search with no result still costs 1 credit. Ads can show real children: the images are reference only, and nothing is saved beyond the ad image itself.

## Ongoing jobs

- **Creative tracker:** the tracker is `results/creative-tracker/<platform>.csv`. Edit Video (dung) appends one row per delivered video, and the owner adds the results.
  - Columns: `date, slug, platform, post_url, angle, hook_id, hook_text, format, length_s, models, credits, cost_usd, affiliate_link, views_24h, views_7d, likes, comments, shares, saves, link_clicks, orders, commission, notes`
  - When the owner asks, join it with the affiliate dashboard (clicks, orders, commission) and report which angles and hooks win.

## Done checklist
- [ ] Product facts sourced and written into the brief; regulated flag set; real photos saved in `photos/`.
- [ ] "Sources & coverage" lists what worked and what was blocked.
- [ ] Only the platform the run names was scraped. The top 3 by outlier score (or the reason there are fewer), each with a working link, date, match level, metrics, outlier score, hook, content, why it works and what to borrow; Competitor and Similar product posts also say how they fit our product.
- [ ] Each post has `top3/<ID>/post.md`, `transcript.txt` and the first-3-s frames at 2 fps (or "frames: not available" with the reason); downloads only in `data/`, never in `results/`.
- [ ] Reach signals for that platform, with sources; customer words verbatim and anonymous.
- [ ] Do-not-copy list written; raw data in `data/` with source URLs.
- [ ] The API was tried first; raw JSON is in `raw/`, and only extracted fields reached the context and the sheet. The browser was used only for gaps, with no whole pages pasted.
- [ ] No login was used, and no request cost more than 1 credit without approval; requests and credits are logged.

