> **Adapted for phong-studio (2026-12-02)** from the studio's research manual for tiktok. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# nghien-cuu · Research · TikTok

This manual narrows `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md` to TikTok. Read the shared manual first. Where this file is more specific, it wins, but it never overrides the House rules.

## 1. Scope
- The owner named **TikTok** as the one platform to scrape. You find its top 3 posts and its reach signals, nothing for other platforms.
- **Read:** product facts from `san-pham/<slug>/nghien-cuu/product-facts.md` and the real photos in `chung/output/<slug>/photos/`. They are written at the same time as your scrape: if `product-facts.md` isn't there yet, work from the brief and the product page, never write it yourself, read it again just before you write the sheet, and say so in section 1.
- **Write** only inside `san-pham/<slug>/nghien-cuu/tiktok/`:
  - `output/<slug>/competitor-sheet.md`: the shared Gọn template (0 Product · 1 Sources & coverage · 2 Top 3 · 3–5 the three posts · 6 Reach signals · 7 Customer words · 8 Do-not-copy). Section 0 points to `chung/output/<slug>/product-facts.md`.
  - `output/<slug>/top3/<ID>/` for each pick: `post.md`, `transcript.txt`, `frames/` (the first 3 s at 2 fps), as the shared manual says.
  - `output/<slug>/data/` and `raw/`, with `_source` and `_fetched` in every file. Downloaded videos stay in `data/` for analysis only: never in `results/`, never reused (House rule 6).
- **Post IDs:** `TT1`–`TT3`, ranked by proof of reach (the outlier score), or fewer with the reason.
- **No review round follows** (the owner wants exactly two, both later): end with the self-check list in your task, and fix what fails before you return.
- **Search terms:** build the Step 2 list in Vietnamese, the way people type into TikTok search ("review …", "… có tốt không", "cách dùng …").
- **Before sweeping, record:**
  - that Playwright MCP is available
  - the `yt-dlp --version`, and whether `curl_cffi` is installed
  - whether the owner's TikTok account is connected in Higgsfield (`tiktok_accounts`: a read-only call, no credits)
  - whether a ScrapeCreators key is set (the API is the first route)

## 2. Where to look, in order
0. **API first.** Use `scrapecreators-api`: `/v1/tiktok/search/keyword`, `/search/hashtag`, `/v3/tiktok/profile/videos` (real account median), `/v1/tiktok/video/comments`, `/v1/tiktok/hashtags/popular`, `/v1/tiktok/songs/popular`, `/v2/tiktok/video` (metrics) and `/v1/tiktok/video/transcript` for shortlisted videos of shortlisted videos. Save raw JSON to `output/<slug>/raw/` and print only the extracted fields (shared manual, Step 3 "API first, browser for gaps"; about 40 requests per run, logged in section 1). Steps 1–7 below are the browser and yt-dlp routes, for gaps only.
1. **Find candidates:**
   - **Discover pages:** open discover URLs found in WebSearch/Exa results (`tiktok.com/discover/...`) or in a page's suggested searches. These public pages list videos with their links. Don't build slugs yourself: a made-up slug redirects to search. Only if those routes find none, try 2–3 slugs built from the main keyword (the Vietnamese words joined by hyphens).
   - **Search:** `https://www.tiktok.com/search?q=<keyword>` in Playwright. Logged out, it often stays empty or shows a captcha.
   - **Web index:** WebSearch (with `allowed_domains: tiktok.com`) and Exa, for video URLs.
   - **Tag pages:** `https://www.tiktok.com/tag/<tag>`. Logged out, they show only the post count, which is still useful for section 4.
2. **Metrics on a known video URL,** in this order:
   - `yt-dlp --dump-json --skip-download "<url>"`. It needs `curl_cffi` (browser impersonation). The error "Unexpected response from webpage request" means `curl_cffi` is missing. Installing it is the owner's call: note it and move on.
   - **Playwright:** open the public video page and read the server JSON `__UNIVERSAL_DATA_FOR_REHYDRATION__` → `webapp.video-detail` → `itemInfo.itemStruct`. Useful fields:
     - `stats`: playCount, diggCount, commentCount, shareCount, collectCount
     - `authorStats.followerCount`
     - `music`, `createTime`, `isAd`, `anchors`, `suggestedWords`
     - the auto-subtitles
   - **Jina Reader:** `https://r.jina.ai/<url>` with the header `X-Return-Format: html` returns the same JSON for a public page.
   - **oEmbed:** `https://www.tiktok.com/oembed?url=<url>` gives the caption and author only.
   - Plain `curl` on a video page now gets a JS "Please wait" page. That means you need a real browser; it isn't a block to fight.
3. **Upload date:** decode it from the video ID: `id >> 32` = Unix seconds, then convert to +07. It matches `createTime`.
4. **Comments:** read the first page of comments the public video page loads in Playwright. Keep the text only, never usernames. If the comments need a login or the request is blocked, write "không lấy được comment".
5. **Transcript:** use the auto-subtitles in the page JSON (vie-VN ASR), or the shared yt-dlp subtitle command, or `agent-reach transcribe "<url>"`. ASR text is approximate: mark it so.
6. **Creative Center** (`https://ads.tiktok.com/business/creativecenter/`, region VN): logged out, it shows only the top 3 hashtags, Top Ads ignores the keyword, and the songs page redirects. Read what is shown, and never log in.
7. **Trending sounds:** if Higgsfield shows a connected account, call `tiktok_music_trending`. It takes a country (VN), a date range (7DAY or 30DAY) and a genre filter, but no keyword search. It lists the **Commercial Music Library** chart. If no account is connected, write "owner có thể kết nối TikTok trong Higgsfield để lấy danh sách".
8. **API endpoints** are route 0 (section 6).

**Stop rules (House rule 8):**
- A slider or puzzle captcha, a "Log in to continue" modal over the results, or HTTP 429 stops **that page type** for the rest of the run. For example: a captcha on search means no more search pages; keep going only with discover pages that load without a wall and with known video URLs.
- Never solve a captcha, never log in with the owner's account, and never change your IP or user agent or add cookies to get through.
- yt-dlp's TikTok hashtag, sound and comment extraction is broken; don't use it.

## 3. Proof of reach
- **Engagement:** views, likes, comments, shares and saves from the page JSON, with the date checked.
  - ER = (likes + comments + shares + saves) ÷ views.
  - Watch time is TikTok's heaviest signal but isn't public (EU Code report, 03-2026). Of the public numbers, share rate and save rate are the strongest; saves ("favorite") are an official predicted action. A high save rate means "lưu lại để tra / làm theo".
- **Outlier score** = views ÷ the median views of the account's last 10+ videos.
  - The profile grid needs a login, so you will usually use views ÷ followers instead, marked as fallback.
  - The fallback inflates small accounts (a 500-follower account with 60K views scores 120×). Say so, and never rank on it alone.
- **Account type:** a brand, shop or creator page only. A private individual's personal account is never a pick, even with great numbers. You may describe its pattern in section 6 without the handle.
- **Recency:** prefer the last 90 days. If nothing recent is strong, an older winner may fill the slot, labelled "cũ hơn 90 ngày" with the reason and the newer candidates that lost.
- **Sales mechanics:**
  - Note `isAd` (paid partnership).
  - Note TikTok Shop anchors ("giỏ hàng vàng"). If the winner sells through a TikTok Shop basket and our program isn't TikTok Shop, say that its CTA mechanic doesn't carry over.
- **Buying-intent comments:** "giá", "xin link", "link đâu", "mua ở đâu", "ib".

## 4. Reach signals to collect
- **Sounds:** for each winner, record `music.title`, the author, the id, the link `https://www.tiktok.com/music/<slug>-<id>`, and the number of videos using it (from the public music page). Collect `music.id`, the title and the link in the same page-JSON pass that reads the views. Then classify it:
  - **"âm thanh gốc – <creator>"** (original sound, usually the creator's voice). It is evidence that voice-led videos win; never reuse it.
  - **A user upload ("nhạc nền – <user>"):** not library music, rights unclear. Never reuse it.
  - **Commercial Music Library tracks** from `tiktok_music_trending`: the candidates for our posts. List the name, artist, chart rank and clip id, shortlisting tracks whose mood fits.
    - They are for in-app use only. Never download previews into `output/`. The CML holds about 1 million songs (TikTok Ads Help, 07-2026), and a product-link video can only pick CML songs.
    - dung bakes a licensed bed into `tiktok.mp4` and also delivers `tiktok-khong-nhac.mp4`; your CML shortlist is for the owner to add in the app to the no-music file. Music sticks only on a direct post, not on a draft.
  - A sound that only appears on videos older than 90 days is not a current trend: say so.
- **Hashtags:** 5–8 candidates, each with its post count from `tiktok.com/tag/<tag>` and the date. Include the tags that recur on winners, plus the Creative Center top 3 if they fit. Content uses 3–5.
  - Flag a rival's campaign tags and any tag that implies a claim.
  - Mark generic tags (#xuhuong, #fyp) as low value. TikTok itself recommends "2 to 3 relevant hashtags" (Creator Academy, 08-2026).
- **Search keywords:** TikTok indexes speech, on-screen text and captions. Record the `suggestedWords` ("Mọi người cũng tìm kiếm") from the page JSON and the keywords repeated on screen. They become Content's keywords for the first 5 seconds.
- **Comment patterns and comment-keyword CTAs** seen on winners, with counts. For example: "comment … của bạn", "để lại comment em làm tập 2", "Trả lời @…" reply videos, or "32/34 comment là người xem tự gõ số của mình".
- **Link placement:**
  - link in bio (it needs 1,000 followers or a registered business account; the owner checks this in the app)
  - a pinned comment
  - a comment keyword followed by a DM
  - a TikTok Shop basket

  Research never DMs anyone. TikTok says it reduces "visibility of content directing users to purchase products off-platform in markets where TikTok Shop is available" (Vietnam is one; written for LIVE, scope for videos unverified), and comments with links can be sorted lower as spam. Note which route each winner uses, and whether the store also sells on TikTok Shop (the cart is the stronger mechanic there; that is the owner's call).
- **Posting times:** from the IDs of the winners and close runners-up (+07), with the sample size.

## 5. TikTok red flags for Vietnam
Put the ones that apply in each video's "Watch out" and in section 8.
- **AI label:** TikTok requires the AI-generated label on realistic AI images, audio and video (a realistic AI voice counts on its own), and auto-labels files that carry C2PA data. Unlabelled AI can be removed. Vietnam's AI Law (134/2025/QH15, in force 01-03-2026) and ND 142/2026 (in force 01-05-2026) require a visible label, shown before or at viewing, on AI that imitates real people or voices.
- **Disclosure:** affiliate videos switch on Content disclosure ("Your brand" / "Branded content") and carry visible text (House rule 3). Branded content requires an adult account. Commission-link content counts as branded content, and the product must be identifiable without the profile or a link (Branded Content Policy, in force 31-08-2026). Luật 75/2025 Art. 15a: announce the ad before and during it.
- **Category gate (every run, before searching):** write "Cổng danh mục: được phép / hạn chế (lý do) / cấm → dừng" at the top of the sheet. TikTok's Branded Content Policy prohibits medical devices, infant formula and supplements for under-2s, teeth whitening, hair growth, cosmetics making medicinal claims, and weight-loss or weight-management products. Vitamin supplements in Vietnam are 18+ and need an approved brand's invitation through TikTok One; OTC medicines are not allowed. Vietnamese law also bans feeding bottles and teats, and needs papers before any ad: the cosmetic notification slip, the TPBVSK ad-content approval, the device circulation number. List the papers the brief must supply; any the product run marked missing in `product-facts.md` stay "Cần owner" here too (House rule 2, category gate).
- **The 2026 Advertising Law** (Luật 75/2025/QH15): the person who carries an ad must have used or understood the product. An AI presenter never says "mình đã dùng" (House rule 4).
- **Health claims:** TikTok removes medical misinformation. Health-supplement videos need the disclaimer on screen **and** in the voiceover (House rule 2).
- **Presenters:** doctor, pharmacist and nutritionist personas ("bs.", "ds.", "Cô … Dinh Dưỡng") are common in Vietnamese health TikTok. Flag them.
- **Before/after and body focus:** flag them; never copy.
- **Children:** a real child as proof (weight logs, growth, "xin vía" comments) builds engagement that never carries over (House rule 7).
- **Originality:** re-ups and stitched footage without a real change are not eligible for the For You feed. Never reuse a winner's footage, voice, sound or face.
- **"Trả lời @<name>" stickers** show a real viewer's name. If Content uses the reply-video format, it must use a real comment from our own account, with the name hidden.

## 6. Platform skills
Shared references in `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/` (Gọn uses only these):
- `scrapecreators-api`: the endpoints in §2 step 0 (keyword and hashtag search, popular hashtags and songs, video metrics, and comments only for the 3 picks).
- `outlier-post-finder`: `/v3/tiktok/profile/videos` for a real account median instead of the follower fallback.
- `transcript-intelligence`: `/v1/tiktok/video/transcript`. `use_ai_as_fallback=true` costs +10 credits, so ask first.
- Never call `/v1/tiktok/user/audience` (26 credits) without a specific approval.

Platform-only skills: in `./.claude/skills/`:
- `trend-tiktok`: a step-by-step TikTok One Creative Suite (Creative Center) harvest: what to record per post, how to judge momentum, a Commercial Music Library rights check, and a recommend / watch / reject decision. From github.com/Muvon/octomind-tap (Apache-2.0). Read its local note first. As of 2026 the Creative Center redesign removed the public trending-songs list; the trends URL is `ads.tiktok.com/creative/creativeCenter/trends/hashtag?countryCode=VN&period=7`.

## Viral playbook (TikTok, 2025–2026)
Detail, numbers and sources: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/tiktok.md` §2.1. MediaLabs figures are US TikTok Shop sales per view (1.00 = average), one month, associations: directions, not Vietnam rules.
1. **Category gate first** (§5). A prohibited product stops the run before any sweep. · official, Branded Content Policy 08-2026; ND 342/2025
2. **Score each pick's first second, opener, audio and tone.** Add four fields: on screen in second 1 (face / hands / product / text); opener (price-deal, bold claim, question, demo-first, unboxing reveal); audio (on-camera speech, voiceover, music only, trending sound); tone (enthusiastic, informative, calm, funny, emotional). Face + product + text in second 1 sold 1.08× vs 0.88× with one; price-deal openers 1.53×; speech 1.14× and voiceover 1.05× vs trending sound 0.76×; emotional tone 0.50×. · study, MediaLabs 10-2026
3. **Reach is not sales.** Say whether a pick's proof is reach (views, shares) or buying (intent comments, cart anchor, a save rate above its tier). Between close candidates, prefer the voice-led one. · study, MediaLabs 10-2026
4. **Judge against baselines, and keep older winners.** Brand ER by views ran 3.75–4.40% by follower tier in 2025; 51.9% of all TikTok posts get no comments; selling videos had a median age of 11 days and 27.6% of revenue came from videos over 30 days old. Record each pick's age. · study, Socialinsider 04-2026; Steel et al. 2025; MediaLabs 10-2026
5. **Penalised formats go in "Watch out", even on winners:** mostly still images or screenshots, a still image over 50% of the screen, turntable displays, price-only clips, stock TTS over basic overlays, near-identical batches, the same video on several accounts, sympathy stories, AI "after" effects. · official, TikTok Shop VN 08/09-2026
6. **Official signals:** watch time weighs most; likes, shares, comments, saves, profile visits, follows and sound taps are predicted actions; near-identical videos (e.g. same sound) replace each other in a feed; there is no official "first hour" or seed-pool rule. · official, Transparency Center; EU Code report 03-2026
7. **Search words as buyers type them.** Search ranks on relevance, not views. Keep `suggestedWords` and any linked search phrase on the page; logged-out results are one personalised sample. TikTok Shop VN search revenue grew 55% in 2025. · official, Creator Academy 08-2026; TikTok VN 07-2026
8. **Posting times:** no Vietnam study with a sample exists and global studies contradict. Report ID-decoded times with n; if n < 5, add "giả thuyết 11:30–13:00 hoặc 19:00–22:00 (+07), cần thử". · study (Krevio, 50 Thai Shop channels, 05-2026) / practitioner
9. **Record the offer form** (combo, gift, free shipping, price) and whether our brief has a true equivalent: 73% of TikTok Shop VN orders above 200k VND were combos. · study, Sapo × Kalodata 09-2026
10. **Classify the proof:** real demo / real comment / label fact / staged scene / personal result. 54% of Vietnamese shoppers trust ordinary users over KOLs; "real world testing" is rising and "staged scenarios" fading. · study, Q&Me; official, TikTok Next 2026
11. **Record visible AI and the AI label.** Fully AI videos made 0.8% of top-seller sales; an AI-heavy winner is weak support for an AI-led plan. · study, MediaLabs 10-2026
12. **Vietnamese legal red flags go on the do-not-copy list, with the article:** "review không PR / không ai book", "bé nhà mình dùng" from a paid account (Art. 15a), comparisons without proof (Art. 8.10), "nhất / số một" (Art. 8.11), disease words for non-drugs (ND 87/2026 Art. 69). · official, Luật 75/2025

## 7. Done checklist additions (TikTok)
- [ ] "Cổng danh mục" line at the top of the sheet, with the papers the brief must supply.
- [ ] Each pick has the four first-second / opener / audio / tone fields, its age, and reach vs buying proof.
- [ ] Section 1 lists each route with its result: discover/search pages, yt-dlp (`curl_cffi` yes/no), page JSON, Jina, Creative Center, Higgsfield connection, and comments.
- [ ] Every pick has: its link; account type (brand, shop or creator); the date decoded from the ID; views, likes, comments, shares and saves with the date; ER, share rate and save rate; and the outlier score, with any fallback marked.
- [ ] Each pick says whether it is a paid partnership (`isAd`) or sells through a TikTok Shop basket.
- [ ] Sounds are listed with link, id, usage count and class (original voice, user upload, or CML). CML picks come from `tiktok_music_trending`, or the sheet says why there are none.
- [ ] 5–8 hashtag candidates with post counts and dates; `suggestedWords`; comment-CTA patterns with counts; posting times with the sample size.
- [ ] Customer words come from real comments (text only), or the sheet says comments were not reachable.
- [ ] The top 3 are ranked by proof of reach (outlier score), each easy to replicate (no real face or child, no before/after, no other brand named) or flagged, with its `top3/<ID>/` folder.
