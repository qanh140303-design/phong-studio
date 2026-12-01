> **Adapted for phong-studio (2026-12-02)** from the studio's research manual for instagram. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# nghien-cuu · Research · Instagram

This manual narrows `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md` to Instagram. Read the shared manual first. Where this file is more specific, it wins, but it never overrides the House rules.

## 1. Scope
- The owner named **Instagram** as the one platform to scrape. You find its top 3 posts or ads and its reach signals, nothing for other platforms.
- **Read:** product facts from `san-pham/<slug>/nghien-cuu/product-facts.md` and the real photos in `chung/output/<slug>/photos/`. They are written at the same time as your scrape: if `product-facts.md` isn't there yet, work from the brief and the product page, never write it yourself, read it again just before you write the sheet, and say so in section 1.
- **Meta Ad Library first (automatic):** for Instagram, the `research` stage starts with the Meta Ad Library pass (shared manual, "Meta Ad Library chung"). It writes `san-pham/<slug>/nghien-cuu/meta-ad-library.md` and its `raw/` folder, the only files you write in `chung/`. Take the Instagram-placement ads from it; the top 3 may include ads, ranked by longevity and versions because the Ad Library shows no reach.
- **Write** only inside `san-pham/<slug>/nghien-cuu/instagram/`:
  - `output/<slug>/competitor-sheet.md`: the shared Gọn template (0 Product · 1 Sources & coverage · 2 Top 3 · 3–5 the three posts · 6 Reach signals · 7 Customer words · 8 Do-not-copy). Section 0 points to `chung/output/<slug>/product-facts.md`.
  - `output/<slug>/top3/<ID>/` for each pick: `post.md`, `transcript.txt`, `frames/` (the first 3 s at 2 fps), as the shared manual says.
  - `output/<slug>/data/` and `raw/`, with `_source` and `_fetched` in every file. Downloaded videos stay in `data/` for analysis only: never in `results/`, never reused (House rule 6).
- **Post IDs:** `IG1`–`IG3`, ranked by proof of reach (the outlier score, or ad longevity and versions for ads), or fewer with the reason.
- **No review round follows** (the owner wants exactly two, both later): end with the self-check list in your task, and fix what fails before you return.
- **Search terms:** build the Step 2 list in Vietnamese (or reuse the autocomplete file of the product facts step).
- **Before sweeping:** record `agent-reach doctor --json`, whether Playwright is available, and whether a ScrapeCreators key is set (the API is the first route).

## 2. Where to look, in order
Expect a login wall. In past runs, Instagram search went to the login page on the very first try. So use the API first, plan the fallback from the start, and keep the browser attempts short.

0. **Shared file, then API.** If `chung/output/<slug>/meta-ad-library.md` exists, read it first and take the Instagram-placement ads from it; search only for what is missing. Then use `scrapecreators-api`: `/v2/instagram/reels/search`, `/v1/instagram/search/hashtag`, `/v1/instagram/user/reels`, `/v2/instagram/user/posts` (real account median for the outlier score) and `/v1/facebook/adLibrary/search/ads` for the placement fallback. Save raw JSON to `output/<slug>/raw/` and print only the extracted fields (shared manual, Step 3 "API first, browser for gaps"; about 40 requests per run, logged in section 1).

1. **Organic in the browser, one try, only if the API left a gap:** the bridge (`timeout 60 opencli browser research-instagram open "<url>"`, then `extract`, then `close`) or Playwright, on `https://www.instagram.com/explore/search/keyword/?q=<term>` or on a known public profile or Reel.
   - If you see "Log in", "Something went wrong", a redirect to `/accounts/login`, or HTTP 429, stop all Instagram browsing for the run.
   - Never use instagrapi, a logged-in scraper or the owner's session.
2. **Known public Reel and post URLs:** `yt-dlp --dump-json "<url>"` gives the caption, likes, comments, uploader, timestamp, and the views when Instagram exposes them. If yt-dlp asks for a login on a URL, treat it as a login wall for this route.
   - Since 07-2025, public posts from professional (business and creator) accounts can be indexed by Google and Bing. Try 2–3 WebSearch/Exa queries such as `instagram.com/reel <Vietnamese term>`. Past runs found few Vietnamese results, so don't spend long on it.
   - Also check whether strong TikTok or Facebook creators in the niche post the same idea on Instagram (same handle, link in bio).
3. **Fallback: Meta Ad Library with the Instagram placement.** Read the shared file and the API first; open the browser only for gaps. Use the Facebook search URL plus `&publisher_platforms[0]=instagram` (Playwright or the bridge).
   - These are paid placements, not organic Reels: there are no views or likes, and no Instagram post URL. The Ad Library link `https://www.facebook.com/ads/library/?id=<id>` is the working link.
   - Label each one "Quảng cáo chạy trên Instagram (Ad Library)".
   - Prefer Instagram-native formats: a 9:16 Reel, a carousel, a 4:5 image.
4. **Carousels:**
   - Organic ones load only without a login wall. Then use `opencli browser research-instagram screenshot`, one per slide (max 10).
   - For ads, read the slides from the card images.
   - Quote the slide text in the sheet. Screenshots stay in the scratchpad; they are never assets for Content.
5. **More API endpoints** (comments of shortlisted posts): section 6.

**Stop rules (House rule 8):**
- Stop at the first login wall or 429. Don't retry, don't switch accounts, and don't dismiss a dialog to read what is under it.
- Read only: never like, follow, comment or DM.
- A tool error is not a block: move to the next route.

## 3. Proof of reach
**Reels:**
- Views, likes, comments, and shares where shown, each with the date checked.
  - Instagram now reports "views" for every format. API play counts are Instagram-only (cross-posted Facebook views are not included).
  - Creators can hide likes. Saves are never public.
- ER = (likes + comments + shares) ÷ views.
- Outlier = views ÷ the median views of the account's last 10+ Reels. The profile grid needs a login, so you will usually use ÷ followers instead, marked as fallback (or the paid `/v1/instagram/user/reels`).

**Carousels and photos:** ER = (likes + comments) ÷ followers. Note the slide count.

**Ads (fallback):**
- Longevity in days, "vẫn chạy ngày <date>", the number of ads using the creative, and the placements, as in the Facebook manual.
- Write "chưa chứng minh reach trên Instagram": an ad's longevity proves the idea paid off somewhere in Meta, not on Instagram.
- If every pick is an ad, open section 3 with the warning: "Không xem được Instagram organic (login wall); các bài dưới đây là quảng cáo có vị trí Instagram, không có view/like."

**For every pick:** prefer the last 90 days. Dates DD-MM-YYYY, times +07.

## 4. Reach signals to collect
- **Hashtags:** Instagram limits posts and Reels to **5 hashtags** (Instagram announcement, 18-12-2025, rolled out gradually; Mosseri says hashtags label the topic but "don't significantly increase your reach"). Content checks the limit in the composer.
  - Search runs on text: Instagram matches what people type against usernames, bios, captions, hashtags and places. So also record the Vietnamese phrases winners use in the first caption line, on-screen text, account name and bio (3–5 phrases in a "từ khóa tìm kiếm" line).
  - Collect 5–8 Vietnamese candidates from the winners: broad ones plus niche or need ones.
  - Hashtag pages need a login, so the volume is usually "chưa kiểm chứng trên Instagram". Never present TikTok post counts as Instagram counts.
  - Prefer Vietnamese tags over English ones. Flag a rival's campaign tags and any tag that implies a claim.
- **Audio:** trending Reels audio (marked ↗ in the in-app audio picker) is visible only in the app.
  - If you can't see it, write "không có dữ liệu; owner chọn audio trending trong app".
  - For organic winners, record the audio name and its type: a licensed song from Instagram's library, Meta Sound Collection, voice-only original audio, or another creator's "original audio" (never to reuse). The licensed library is for personal, non-commercial use, so a winner carried by a chart song doesn't transfer to our commercial post.
  - dung bakes a licensed music track into every video and also delivers a no-music file for in-app audio.
- **Link placement:** organic captions are not clickable. Since Meta One launched (15-09-2026), clickable links in Instagram posts and Reels are a paid allowance (Meta help text as quoted 12-10-2026: Advanced 4 posts + 4 Reels a month, Expert 8 + 8, Max 12 + 12; any free allowance unclear). Don't count on it; note it if a winner shows a clickable link.
  - Since 01-07-2026, creators in Vietnam can link Shopee Affiliate to an Instagram professional account and tag Shopee products in Reels and Feed posts (shopping icon, label "đủ điều kiện nhận hoa hồng"; Shopee/Meta announcement). Record whether winners use these tags. Eligibility rules aren't public: the owner checks in the app.
  - Record what the winners use: product tags, link in bio, a Story link sticker, "Comment '<KEYWORD>' để nhận link" followed by a DM (note what the keyword promises and whether replies like "check inbox" show), or a link-in-bio page.
  - Ads have a CTA button and clickable caption links (for example a list of "📍 link Shopee"). Organic posts can't copy that mechanic: say so.
- **Posting times:** from organic timestamps converted to +07. Ads have none ("không có dữ liệu").
- **Format details:** Reel length as a band (<15, 15–30, 30–45, 45–60, 60–90 s) and the second the product or answer first shows, the text on the cover, carousel slide count with slides 1 and 2 quoted verbatim (does slide 2 stand alone?), and the first-line hook before the "… thêm/more" cut (about 125 characters).
- **Customer words:** Instagram comments (without a login, usually only the first few load). If you get none, say so. Words borrowed from other platforms must name their source.

## 5. Instagram red flags for Vietnam
Put the ones that apply in each post's "Watch out" and in section 8.
- **Disclosure:** use Meta's branded-content "Paid partnership" label where eligible, plus visible text (House rule 3), placed **before** the "more" cut. Rival creator posts and affiliate carousels often have no label; ours must. Luật 75/2025/QH15 (in force 01-01-2026) requires a clear sign that separates ads from other content (words, symbol, image or sound, Điều 23), announced "ngay trước và trong khi" by an influencer (Điều 15a); "Quảng cáo" is our standard word for it. Fines under Nghị định 87/2026 (from 15-05-2026) reach 100 million VND for an individual.
- **Product documents (Luật 75 Điều 15a, 20):** an influencer must check the product's documents and must not recommend what they haven't used or don't understand. Find and cite in section 8: the cosmetic "phiếu công bố", the registered or self-declared product for food or nutrition for children up to 36 months, or the approved ad content for a health supplement (TPBVSK; Nghị định 15/2018 Điều 27). Missing → "Cần owner". Complementary food for under 24 months must open with the two sentences of Nghị định 342/2025 Điều 6 khoản 2 ("Sản phẩm này là thức ăn bổ sung…", "Sữa mẹ là thức ăn tốt nhất…").
- **Before/after and edited skin:** "X tháng trước" transitions, filters and retouched results. A filter is not proof, so never copy one as a result. For ad placements, Meta restricts before/after and wording about personal attributes ("Bạn đang bị…?").
- **Claims:** aesthetic and treatment wording ("trị", "dọn sạch", "thải độc", "phác đồ", "an toàn tuyệt đối") and first-person results. List them in section 8. Instagram also doesn't recommend content that promotes cosmetic procedures, makes exaggerated health claims or sells on health claims, so a winner built on one may owe its reach to followers or ads.
- **Experts and medical looks:** clinics, doctors, white coats, lab backdrops. For health supplements they are banned (House rule 2).
- **Children:** real children used as proof, or a feed built around a child. Flag it (House rule 7).
- **AI:** Meta's "AI info" label applies to photoreal AI images and video. Vietnam's AI Law (134/2025/QH15, in force 01-03-2026) requires visible labels on AI that imitates real people or voices; Nghị định 142/2026 Điều 18 (from 01-05-2026) says the label must be clear and shown before or as the viewer meets the content, on the content, in the caption, in the platform UI or by audio. An AI person is never a real customer.
- **Re-ups:** Instagram doesn't recommend reposted videos that carry another platform's watermark, and since 30-04-2026 accounts that mostly post reels, photos or carousels they didn't create or materially edit lose recommendations (rolling 30 days, shown in Account Status). Mark each pick "original / re-up / unknown". We never reuse footage, audio, slide designs or a creator's likeness. Note for Content when the only photos are the shop's: used as-is they are our originality weak spot.
- **Comment-keyword DMs:** the owner sends the DMs, never Research. Note it if a winner depends on automated DMs. Instagram doesn't recommend posts that ask for a specific word just to raise engagement, but a keyword that delivers a real resource is fine (Instagram, 05-06-2024).

## Viral playbook (Instagram, 2025–2026)
What to look for so Content gets patterns that travel. Detail, sources and caveats: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/instagram.md` (§2.1, §3, §4).
1. **Rates, not totals.** Next to ER, give likes ÷ views and shares ÷ views and the post's age in days. Mosseri's top signals are watch time, likes and sends (sends weigh more for non-followers), and he tells creators to judge engagement rates, not totals. Compare posts of similar age: 70% of views arrive in the first 3 days. *official 22-01-2025 · 24-09-2026; study (Metricool) 06-2026*
2. **Trait check per Reel:** another app's watermark, black bars or borders, mostly text, low resolution, no audio, re-upload. Instagram shows such Reels less, so their reach came from elsewhere; don't suggest them as the tick. *official 31-05-2023*
3. **Original or re-up** (§5): pick originals; Content gets the idea, never the asset. *official 30-04-2026*
4. **Recommendation risk:** note "rủi ro đề xuất: none / low / high" when the hook sells a health outcome, a weight change, a procedure or uses a doctor look. High → the tick needs a reframed angle. *official (Instagram recommendation guidelines, checked 19-10-2026)*
5. **Length band and payoff second** (§4): the average Reel is watched 8.5 s, so the second the product shows matters more than the length. Our Reels stay 15–30 s. *study (Metricool) 06-2026*
6. **Carousel slides 1 and 2** (§4): Instagram often re-shows an unswiped carousel from slide 2, so winners usually have a second hook there. *official (Mosseri) 17-10-2024*
7. **Search phrases over hashtags** (§4): hashtag studies conflict (Metricool: posts with ≥ 1 tag got 31.7% fewer views; Fanpage Karma: exactly 5 tags did best). Treat tags as labels. *study 2025–2026*
8. **Audio rights and link path** (§4): licensed song vs Sound Collection vs voice; product tags vs keyword vs bio. *official 2026*
9. **Collab and partner:** mark Collab posts (two or more handles). Emplifi measured 3.4× engagement for extra-small and 2.7× for small brands in Collabs. *study 03-2025*
10. **Child-centred accounts:** Meta limits adult-run accounts built around a real child (strict DMs, less discovery). Flag them; the House rule already bans copying. *official 07-2025*
11. **Documents before the pick** (§5): no phiếu công bố, product declaration or approved TPBVSK ad content → flag "Cần owner"; recommending without them is a fineable breach. *official (Luật 75, Nghị định 87/2026)*
12. **Owner results:** when the owner shares Insights, note skip rate (scrolled past in the first 3 s), share rate and views over time in the tracker notes; never estimate them. *official 26-04-2026*
13. **Posting times:** with no organic timestamps, give the test windows (+07) Wed/Thu 19:00–22:00, Wed 11:30–13:00, Sun 20:00–22:00, marked "khung thử, chưa kiểm chứng cho VN" (Buffer global data, evenings strongest, Friday and Saturday weakest). *study 01-2026*

## 6. Platform skills
Shared references in `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/` (Gọn uses only these):
- `scrapecreators-api`: the first route: `/v1/instagram/reels/trending`, `/v2/instagram/reels/search`, `/v1/instagram/search/hashtag`, and `/v2/instagram/post/comments` only for the 3 picks (customer words).
- `ad-library-teardown`: the method of the Meta Ad Library pass (angles, offers, CTAs).
- `outlier-post-finder`: `/v1/instagram/user/reels` and `/v2/instagram/user/posts` for a real account median instead of the follower fallback.
- `transcript-intelligence`: `/v2/instagram/media/transcript`, Reels under 2 minutes.
- The song-Reels endpoint is deprecated, so the API gives no trending-audio data either.

Platform-only skills: in `./.claude/skills/`:
- `trend-instagram`: an Explore, Reels, audio and hashtag harvest with dated 2025–2026 rules (5-hashtag cap, originality limits, Trial Reels), from github.com/Muvon/octomind-tap (Apache-2.0). Read its local note first: our House rules win, so never sign in or bypass a login wall.

## 7. Done checklist additions (Instagram)
- [ ] Section 1 records the organic attempt and its result (login wall or not), the web-index queries, and the Ad Library searches with their filters and counts.
- [ ] Each pick says whether it is an **organic** post (link, views/likes/comments, ER, outlier, fallback marked) or an **Ad Library placement** (library-ID link, start date, longevity, versions, "chưa chứng minh reach trên Instagram").
- [ ] Hashtag candidates are within the 5-tag cap, Vietnamese first, and marked "chưa kiểm chứng" when you couldn't see their volume.
- [ ] Audio and posting times are filled in, or written as "không có dữ liệu" with the reason.
- [ ] Link placement says how organic posts can carry the link (Shopee product tags if eligible, bio, story sticker, comment keyword + DM).
- [ ] Each pick has the trait check, "original / re-up", the recommendation-risk note, the length band with the payoff second, and the share and like rates with the post's age.
- [ ] Product documents (phiếu công bố, product declaration, approved TPBVSK ad content) are cited in section 8 or flagged "Cần owner".
- [ ] The section 5 red flags that apply are in "Watch out" and section 8.
- [ ] The top 3 are ranked by proof of reach (outlier score, or longevity and versions for ads), each easy to replicate (no real face, no before/after, no other brand named) or flagged, with its `top3/<ID>/` folder.
