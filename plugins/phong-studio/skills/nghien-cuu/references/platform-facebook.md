> **Adapted for phong-studio (2026-12-02)** from the studio's research manual for facebook. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# nghien-cuu · Research · Facebook

This manual narrows `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md` to Facebook. Read the shared manual first. Where this file is more specific, it wins, but it never overrides the House rules.

## 1. Scope
- The owner named **Facebook** as the one platform to scrape. You find its top 3 posts or ads and its reach signals, nothing for other platforms.
- **Read:** product facts from `san-pham/<slug>/nghien-cuu/product-facts.md` and the real photos in `chung/output/<slug>/photos/`. They are written at the same time as your scrape: if `product-facts.md` isn't there yet, work from the brief and the product page, never write it yourself, read it again just before you write the sheet, and say so in section 1.
- **Meta Ad Library first (automatic):** for Facebook, the `research` stage starts with the Meta Ad Library pass (shared manual, "Meta Ad Library chung"). It writes `san-pham/<slug>/nghien-cuu/meta-ad-library.md` and its `raw/` folder, the only files you write in `chung/`. Take the Facebook-placement ads from it; the top 3 may include ads, ranked by longevity and versions because the Ad Library shows no reach.
- **Write** only inside `san-pham/<slug>/nghien-cuu/facebook/`:
  - `output/<slug>/competitor-sheet.md`: the shared Gọn template (0 Product · 1 Sources & coverage · 2 Top 3 · 3–5 the three posts · 6 Reach signals · 7 Customer words · 8 Do-not-copy). Section 0 points to `chung/output/<slug>/product-facts.md`.
  - `output/<slug>/top3/<ID>/` for each pick: `post.md`, `transcript.txt`, `frames/` (the first 3 s at 2 fps), as the shared manual says.
  - `output/<slug>/data/` and `raw/`, with `_source` and `_fetched` in every file. Downloaded videos stay in `data/` for analysis only: never in `results/`, never reused (House rule 6).
- **Post IDs:** `FB1`–`FB3`, ranked by proof of reach (the outlier score, or ad longevity and versions for ads), or fewer with the reason.
- **No review round follows** (the owner wants exactly two, both later): end with the self-check list in your task, and fix what fails before you return.
- **Search terms:** build the Step 2 list in Vietnamese (8–15 terms plus 3–5 similar-product terms), or reuse the autocomplete file if the product facts step saved one.
- **Before sweeping:** run `agent-reach doctor --json`, check that Playwright MCP is available, and check whether a ScrapeCreators key is set (the API is the first route). Record all three in section 1.

## 2. Where to look, in order
0. **Shared file, then API.** If `chung/output/<slug>/meta-ad-library.md` exists, read it first and take the Facebook-placement ads from it; search only for what is missing (a term it did not cover, organic posts, fresher data). Then use `scrapecreators-api`: `/v1/facebook/adLibrary/search/ads`, `/company/ads`, `/ad`, and `/v1/facebook/profile/posts` and `/profile/reels` for organic. Save raw JSON to `output/<slug>/raw/` and print only the extracted fields (shared manual, Step 3 "API first, browser for gaps"; about 40 requests per run, logged in section 1).
1. **Meta Ad Library in the browser, only for gaps** the file and the API leave (public, no login; e.g. a card's creative, a term with no API result). Return compact fields from a script; never paste a page. Use Playwright MCP, or the bridge: `timeout 60 opencli browser research-facebook open "<url>"`, then `extract`, then `close`.
   - Start URL: `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=VN&q=<keyword>&search_type=keyword_unordered&media_type=all`. Add `&publisher_platforms[0]=facebook` to keep Facebook placements only.
   - Unordered search is noisy: common words return tens of thousands of cards. For the core terms, switch to `search_type=keyword_exact_phrase` with the phrase in quotes. That usually leaves tens or hundreds of cards.
   - On each card, record:
     - the library ID, and the Page name and link
     - "Ngày bắt đầu chạy" (start date) and the status
     - the "N ads use this creative" count, and the placement icons
     - the format, primary text and headline
     - the CTA button ("Gửi tin nhắn", "Tìm hiểu thêm", "Mua ngay") and the destination domain
   - Open the advertiser's full list (`view_all_page_id=<page id>`). It shows how many ads the Page runs and the sister versions of the same idea.
   - The sheet link is `https://www.facebook.com/ads/library/?id=<library id>`. For image ads, `?id=` sometimes redirects to the advertiser's list. If it does, quote the text from the search card and say so.
2. **Video ads:** `yt-dlp --dump-json "https://www.facebook.com/ads/library/?id=<id>"` gives the duration, title and video file. Image ads return "No video formats found".
   - `like_count` here is the **Page's** likes, not the ad's. Never report it as engagement.
   - Download the video into `output/<slug>/data/` only (for frames and the transcript), never into `results/`, and never reuse it. Transcript: `agent-reach transcribe "<file or url>"`.
3. **Organic posts and Reels** (public Pages only): the bridge as above, or Playwright.
   - Public Reels: `yt-dlp --dump-json "<reel url>"` gives the caption, views, reactions, comments and upload time.
   - Find Reel URLs on the Page's Reels tab, or with WebSearch/Exa (`facebook.com/reel` + a Vietnamese term).
4. **Public groups,** for customer words only (aggregated, no names). Never private groups.
5. **More API endpoints** (comments, transcripts of shortlisted posts): section 6.

**Stop rules (House rule 8):**
- Stop that route for the run when you hit any of these:
  - a login wall (a "Đăng nhập" page, or a dialog that hides the content)
  - a checkpoint
  - "Bạn tạm thời bị chặn"
  - HTTP 429
- Then close the tab and log it in section 1. Don't dismiss a dialog to read what is under it, don't retry in a loop, and never log in.
- Read only: never click "Gửi tin nhắn", and never like, follow, comment or share.
- Never use `opencli browser … wait`, and avoid the `opencli facebook …` adapters.
- A tool error (a yt-dlp format error, a timeout) is not a block: move to the next route.

## 3. Proof of reach
**Ads** (most Facebook picks):
- The Ad Library shows no impressions, reach or spend for commercial ads in Vietnam. It shows them only for ads delivered in the EU and for political or social-issue ads. Prove strength with these instead:
  - **Ad longevity** = check date − start date, in days, written with "vẫn chạy ngày <date>". An ad still running after 30+ days is usually profitable. Under 30 days, write "hợp ý tưởng, chưa chứng minh reach".
  - **Number of ads using the creative** (a sign of scaling), and how many of the advertiser's active ads carry the same idea.
  - **Placements** (Facebook + Instagram + Threads + Messenger). These show budget, not performance.
- An active ad is not proven to win. Write "still running after N days", never "this ad converts".

**Organic posts and Reels:**
- Views (Reels), reactions, comments and shares, each with the date checked.
- ER = (reactions + comments + shares) ÷ views. For photo and text posts, divide by the Page's followers instead and mark it.
- Outlier = views ÷ the median views of the Page's last 10+ Reels. If you can't load them, use ÷ followers and mark it as fallback.

**For every pick:**
- **Buying intent:** the share of visible comments that ask "giá bao nhiêu", "xin link", "ib", "inbox" or "mua ở đâu".
- **Recency:** prefer the last 90 days. An ad that started earlier but is still active today counts as current; still give its start date.
- **Format:** dates DD-MM-YYYY, times in +07.

## 4. Reach signals to collect
- **Hashtags:** the tags the winning posts actually use, and how many. Facebook winners often use none, or only branded tags; if that's what you find, say so. Content uses 2–4.
  - Flag a rival's campaign or branded tags, and any tag that implies a claim: Content must not use them.
- **Link placement:** where the winners put the link:
  - in the caption, or on the CTA button
  - through Messenger or Zalo ("Gửi tin nhắn" ads sell by chat)
  - "link ở comment" (note whether the link is still clickable or shows as plain text)
  - a native affiliate product banner (a tagged product with a button on the post or Reel)

  Context for Content: in 12-2025 Meta tested capping organic link posts for some Pages, with comment links exempt. Since Meta One (15-09-2026), Pages in the test get 2 link posts **or comments** a month without a subscription, and extra links show as plain text. Exempt: links through Facebook's affiliate partnerships (Shopee Affiliate in Vietnam since 22-10-2025), links to Meta apps, ads. Rollout is uneven. Report what you observed.
- **Posting times:** the Ad Library shows dates, not times. For organic posts, use the post timestamp (yt-dlp `timestamp`, or the date tooltip) converted to +07. With no timestamps, write "không có dữ liệu".
- **Formats that recur** across the advertiser's active ads: a talking head "trả lời bình luận", a static callout image, a screen recording, a motion poster.
- **Customer words:**
  - comments on public organic posts and Reels (the Ad Library doesn't show ad comments)
  - public group posts
  - a comment a seller displays inside its own ad. Mark it "do người bán chọn, không đại diện".

## 5. Facebook red flags for Vietnam
Put the ones that apply in each post's "Watch out" and in section 8.
- **Claims:** rival ads often use absolute or treatment claims ("trị", "100%", "không kích ứng", "an toàn tuyệt đối"). Meta's Advertising Standards also restrict many of them. List each one on the do-not-copy list.
- **Personal attributes:** Meta's ad policy bans text that asserts or implies the viewer's health or body ("Bạn đang bị…?", "Da bạn đang…?"). Flag such hooks, because the owner may boost the post as an ad.
- **Before/after:** common in Vietnamese beauty and health ads ("BAN ĐẦU → SAU 1 LỌ", "X tháng trước"). It never carries over (House rules). Meta's ad rules ban appearance-shaming lines and fat-pinch close-ups and allow before/after only in 18+ cosmetic ads, so it is no safe model either way.
- **Medical authority:** doctors, pharmacists, white coats, pharmacy shelves or clinics as the presenter. Banned for health supplements (House rule 2), and a risk in every category.
- **Children:** real babies or children used as proof (weight, growth, feeding). Flag them; the infant-nutrition rules apply (House rule 2).
- **Disclosure:** rival affiliate posts often carry no ad label. Ours must have one (House rule 3), plus Meta's "Paid partnership" branded-content tool where it applies. Under the amended Advertising Law (Luật 75/2025/QH15, in force 01-01-2026), an influencer must check the product documents, must not introduce what they haven't used or don't clearly understand (Art. 15a.3a) and must announce the ad right before and during it (Art. 15a.3b); social-network users must mark ads or sponsored content (Art. 23.2đ).
- **AI:** Meta adds "AI info" to AI images and requires self-disclosure of photorealistic AI video and realistic-sounding AI audio. Vietnam's AI Law (134/2025/QH15, in force 01-03-2026) requires visible labels on AI content that imitates real people or voices.
- **Unoriginal content:** Meta's originality guidelines (13-03-2026) deprioritize re-uploads, watch-along reactions, stitched clips and low-value edits (added borders, inserted captions, speed changes); accounts that mostly post them can become non-recommendable. Note it when a winner looks like a re-up (TikTok watermarks, someone else's footage).
- **Engagement bait:** Meta demotes posts that explicitly ask for comments, reactions, shares, tags or votes outside a specific call to action ("comment 'có' để nhận link", "tag 3 mẹ", "share để nhận quà", "thả tim nếu…"). Flag any of these, comment-keyword CTAs included, as a risk for organic posts.
- **Posing as the shop:** ads that sell by inbox speak as the shop. We are an independent partner (House rule 5).

## Viral playbook (Facebook, 2025–2026)
What makes a Facebook post spread and sell, turned into things to record. Detail, sources and myths: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/facebook.md` (§2A, §3, §5). Tag = evidence strength, date = source date.
1. **Score send- and save-worthiness.** Add shares ÷ reactions to each pick and say whether people would forward, keep or screenshot it (checklist, comparison, age or size table, price-per-use maths). Meta's recommender for unconnected Feed content predicts shares, Messenger/WhatsApp shares and screenshots, and saves now tune Reels recommendations. *(official, 24-06-2026 and 07-10-2025)*
2. **Read comment quality, not only counts.** Note the share of on-topic story or question comments versus one-word or tag comments; a thread of "có" is bait-driven. Meta's Feed model uses average comment length and comment relevance. *(official, 06-10-2026)*
3. **Record the link route** of every winner (§4 list): banner, caption, comment (clickable or plain text), Messenger/Zalo, none. *(official + practitioner, 22-10-2025 and 09–10-2026)*
4. **Ask the owner two account facts** (agents never log in) and write them in section 1: does the owner's Page or professional profile show a monthly link-limit notice, and is it linked to a Facebook affiliate partner (e.g. Shopee Affiliate)? Content picks the link route from these. *(official, Meta One plans, checked 19-10-2026)*
5. **Grade originality:** "original / remix with something new / re-up" for each pick. A winner built on borrowed footage is a weak model, because Meta now deprioritizes it. *(official, 13-03-2026)*
6. **Weigh formats by the owner's Page size** in the top-3 ranking. Jan–Sep 2026 brand data: albums lead engagement under 5K followers, text posts at 5–50K, Reels above 50K; Reels get roughly 4–6× the views of other formats at every size. *(study, Socialinsider, 15-10-2026)*
7. **Log time, format and follower tier** with every timestamp in the tracker. Meta surfaces 50% more same-day Reels, and large studies disagree on the best hour (Buffer: weekday mornings; Sprout: Tue–Wed 12–20 h), so our own log decides. *(official 07-10-2025; study 03/10-2026)*
8. **Flag recommendation blockers**, not only ad blockers: a caption unrelated to the media, weight-loss selling, cosmetic-surgery promotion, comment networks and re-ups make a post ineligible for recommendation to non-followers. *(official, Recommendation Guidelines, checked 19-10-2026)*
9. **Note trust cues in customer words:** real photos or videos, detailed use notes, doubts like "review ảo", "ảnh mạng", "seeding". Vietnamese buyers rate photos/video (69%) and detail (60%) above stars (51%), and 54% trust ordinary users over KOLs. *(study, Q&Me, undated, n=200)*
10. **Group table for Content** (public groups only): members, approved posts per day, admin activity, promo rules (bans, set promo days, approval), anonymous or nickname posting, links allowed. A workable bar: more than 5,000 members, more than 10 approved posts a day, an active admin, rules that allow it. *(practitioner, Vietnamese seeding playbook, 2026; group nicknames since 24-11-2025)*. That playbook's persona accounts, seller-written reviews and staged threads stay banned here (House rule 4).

## 6. Platform skills
Shared references in `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/` (Gọn uses only these):
- `scrapecreators-api`: the first route; `/v1/facebook/post/comments` only for the 3 picks (customer words).
- `ad-library-teardown`: the method of the Meta Ad Library pass (cluster the angles, offers and CTAs; see what the advertiser is testing), with its endpoints `/v1/facebook/adLibrary/...` through `scrapecreators-api`.
- `outlier-post-finder`: `/v1/facebook/profile/posts` and `/profile/reels`. The API returns only 3 posts per page, so a baseline takes several calls.
- `transcript-intelligence`: `/v1/facebook/post/transcript`, videos under 2 minutes.

Platform-only skills: in `./.claude/skills/`: none yet.

## 7. Done checklist additions (Facebook)
- [ ] Section 1 lists each Ad Library search (term, search type, filters, result count, URL) and every organic route tried, with the blocks hit.
- [ ] Every ad pick has its library-ID link, start date, "vẫn chạy ngày <date>", longevity in days, number of ads using the creative, and placements. No engagement number is invented, and Page likes are never shown as ad likes.
- [ ] Organic picks have views, reactions, comments and shares with the date, plus ER and outlier, with any fallback marked.
- [ ] Picks with under 30 days of longevity and no organic proof are labelled "chưa chứng minh reach".
- [ ] Facebook reach signals are filled in: hashtags seen (or "none"), link placement, posting times (or "không có dữ liệu"), recurring formats.
- [ ] Section 1 has the owner's two account facts (link-limit notice; affiliate partner linked), or "chưa hỏi được owner".
- [ ] Each pick has its originality grade, shares ÷ reactions and a note on comment quality (playbook 1, 2, 5).
- [ ] The section 5 red flags that apply to each pick are in its "Watch out" and in section 8.
- [ ] The top 3 are ranked by proof of reach (outlier score, or longevity and versions for ads), each easy to replicate (no real face, no before/after, no other brand named) or flagged, with its `top3/<ID>/` folder.
- [ ] Downloaded rival videos stay in `data/` for analysis only; nothing of theirs goes to `results/` or into our video.
