# Instagram: posting playbook (dang-bai)

Written 02-12-2026 for the posting step. Deeper material, not repeated here:
- Ranking, carousels, Vietnamese audience and law: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/instagram.md` (researched 10/2026, sources [S…] [V…] [L…] in its §6).
- Caption, comment keyword, DM templates: `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-instagram.md`.
- Export spec, safe zones, music files, QA: `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/platform-instagram.md`.

House rules (`quy-tac-nha`) and `dang-bai/SKILL.md` win where they differ. `[n]` = source in §10. **(chưa kiểm chứng)** = not verified against a primary source.

## 1. The file and the limits that bite at posting
| Item | Value | Source |
|---|---|---|
| What `dung` delivers | `instagram <stamp>.mp4` and `instagram-khong-nhac <stamp>.mp4`: H.264 High, 1080×1920, 30 fps, AAC 48 kHz, 15–30 s | `dung/references/platform-instagram.md` |
| Reels via the API (what a scheduler uses) | MOV/MP4, moov atom first; H.264 or HEVC; 23–60 fps; at most 1920 px wide; 9:16 recommended; **3 s to 15 min**; at most 300 MB; AAC up to 48 kHz | [1] |
| Caption via the API | at most 2,200 characters, 30 hashtags, 20 @tags (API doc); the app caps hashtags at **5** since 18-12-2025, so use 5 or fewer | [1][2] |
| In the app | Reels up to 20 minutes, rolled out gradually; "Reels over 3 minutes won't be recommended to new audiences" (in-app alert) (Buffer, 12-11-2026; Instagram's own help text **chưa kiểm chứng**) | [3] |
| Covers | Feed shows a 4:5 crop (y 285–1635); profile grid a 3:4 crop (y 240–1680) since 01-2025; the load-bearing box x 70–930, y 290–1420 fits both | `dung/references/platform-instagram.md` |

## 2. Length sweet spot
- House length 15–30 s stays.
- Buffer (2.73M Reels, 01-01 to 15-08-2026, published 12-11-2026): below 90 s, length barely matters (every band within about 3% of the account's baseline); 90–179 s gave +4–7% reach; 180 s and longer gave the most engagement but −49% reach [3].
- Average Reel watch time is 8.5 s (Metricool 2026 study, 16-06-2026) [4]: land problem, product and promise by about 8 s.

## 3. Caption and hashtags
- At most 5 hashtags (Instagram, via Social Media Today 18-12-2025) [2]. Put search keywords in the caption, not in comments (`viral/instagram.md` §2.1).
- "Comment a keyword" is fine only when it names a real deliverable: Instagram won't recommend posts that ask for a specific word just to hack reach (via Social Media Today, 05-06-2024) [5].
- About 125 characters show before "more" **(chưa kiểm chứng)** (`noi-dung/references/social/platform-limits.md`).
- dang-bai copies `noi-dung`'s caption word for word and never rewrites it.

## 4. Link and affiliate notes
- **Shopee product tags (Vietnam, since 01-07-2026):** link Shopee Affiliate to the Instagram professional account and tag products in a Reel or Feed post (shopping icon, label "đủ điều kiện nhận hoa hồng"); rolling out gradually to eligible accounts (Vietstock/Bizhub and Thị trường Tài chính Tiền tệ, 01-07-2026, via `viral/instagram.md` [V9][V16]). First choice for Shopee partner links when the account has it.
- **Clickable links in posts and Reels** are a paid Meta One allowance since 15-09-2026 (Meta help text as quoted, 12-10-2026) [6]. Otherwise: link in bio, a Story link sticker, or the honest keyword → DM route.
- Reply fast: 70% of a post's views come in its first 3 days (Metricool, 16-06-2026) [4].
- **Music:** the licensed music library is for personal, non-commercial use; Meta Sound Collection is cleared for commercial use (via SirenCY 01-10-2026) [7]. That is why `dung` ships a no-music file for an in-app Sound Collection track.

## 5. Disclosure facts (owner's job, not a dang-bai step)
Plain facts so the owner knows them. **Owner's job: switch these on in the Instagram app (or the scheduler's Instagram options where offered) before or at posting.** House rule stays: no disclosure chip on the video and nothing in the caption; the tips file carries one reminder line.
- **Paid partnership label:** Meta's branded content tool adds "Paid partnership" and tags the partner. Mosseri said sponsored posts are not down-ranked (via Social Media Today, 11-11-2024) [8].
- **AI info:** Meta asks for self-disclosure of photorealistic video or realistic-sounding audio that was made or changed digitally, and may apply penalties if it is missing; labels apply across Facebook, Instagram and Threads (Meta Newsroom 06-02-2024; Labeling AI Content 19-02-2025) [9].
- Vietnamese law summary: `viral/instagram.md` §3.4.

## 6. Posting frequency
- Buffer (2.1M posts, 102K accounts, 13-08-2025): against 1–2 posts a week, 3–5 posts gave about 12% more reach per post, 6–9 about 18%, 10+ about 24%; follower growth rose with frequency; Buffer calls 3–5 a week the sustainable sweet spot [10].
- **Trial Reels** (public accounts with 1,000+ followers) show a Reel to non-followers first, report 24-hour metrics, and can be scheduled (via Social Media Today, 13-07-2025 and 02-04-2026) [11]. Use them for hook variants and winner remixes, so followers don't see near-duplicates.
- **Room default:** 3–4 Reels a week, at most 1 a day (`lich-dang.md`).

## 7. Cross-posting and re-uploads
- Instagram shows Reels "less visible" when they are low-resolution, watermarked, muted, bordered, mostly text, or "content already posted on Instagram" (Instagram Ranking Explained, 31-05-2023) [12]. Upload the clean file; never a TikTok download with its watermark.
- Originality (30-04-2026): accounts that mostly post reels, photos or carousels they didn't create or materially edit stop being recommended to new audiences, judged over a rolling 30 days and shown in Account Status; watermarks or credits don't count as edits [13].
- Don't use "also share to Facebook" for affiliate Reels when the Facebook post should carry the Shopee banner (banner needs a native Facebook post, see `facebook.md` §4).

## 8. What the system rewards (official)
- Top three signals: watch time, likes, sends; sends weigh a little more for non-followers, likes for followers (Mosseri, via Social Media Today 22-01-2025) [14].
- Mosseri (09-2026): originality, recency ("matters a lot"), small creators tested on non-followers, and "focus on engagement rates, not total views or likes" (via Social Media Today 24-09-2026) [15].
- Insights now show skip rate (share who scroll past in 3 s), share rate and views over time (04-2026) (`viral/instagram.md` §2.1).

## 9. Best posting times for a Vietnamese audience
- **No Vietnam-specific Instagram timing data was found** (`viral/instagram.md` §3.2, rechecked 02-12-2026). Vietnam's digital-entertainment peak is 19:00–23:00 (Appota × SOI, 05-06-2025, not Instagram-specific) [16].
- Buffer (9.6M posts, local time, 21-01-2026): evenings 18:00–23:00 strongest; Wednesday and Thursday best; Friday and Saturday weakest; Thursday 9:00 the one strong morning [17].
- **What the room does:** start with **Wed/Thu 19:30–21:30** and **Sun 20:00–22:00**, use 11:30–13:00 and Thu 08:00–09:00 as exploration slots ("khung thử, chưa kiểm chứng cho VN"), check Instagram Insights → most active times as a tie-breaker, and switch to the owner's own best windows once the tracker has enough rows (`README.md` §3).

## 10. Sources
1. Meta for Developers, Instagram Graph API, IG User Media reference (Reel specifications; caption limits), read 02-12-2026. https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media
2. Social Media Today, Instagram implements new limits on hashtag use, 18-12-2025. https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/
3. Buffer, "How long should Instagram Reels be? We analyzed 2.7 million Reels", 12-11-2026. https://buffer.com/resources/instagram-reels-length
4. Metricool, 2026 Instagram Study (24.4M posts), press release 16-06-2026 (via `viral/instagram.md` [S40]; URL not recorded there).
5. Social Media Today, Instagram clarifies advice on single-word CTAs, 05-06-2024. https://www.socialmediatoday.com/news/instagram-clarifies-advice-single-word-ctas-longer-reels/718151/
6. Meta One link allowances for Instagram posts and Reels, Meta help text quoted by Michael Tsai / Nick Heer, 12-10-2026 (via `viral/instagram.md` [S32]); Meta Help, About Meta One plans. https://www.meta.com/help/subscriptions/960854640235758/
7. SirenCY summary of Meta's licensed music library and Sound Collection rules, 01-10-2026 (via `viral/instagram.md` [S30]).
8. Social Media Today, Mosseri on sponsored posts and watermarks, 11-11-2024 (via `viral/instagram.md` [S12]). https://www.socialmediatoday.com
9. Meta Newsroom, "Labeling AI-Generated Images on Facebook, Instagram and Threads", 06-02-2024 (https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/); Meta Transparency Center, Labeling AI Content, 19-02-2025 (https://transparency.meta.com/governance/tracking-impact/labeling-ai-content/).
10. Buffer, How often to post on Instagram (2.1M posts), 13-08-2025. https://buffer.com/resources/how-often-to-post-on-instagram/
11. Social Media Today, Trial Reels (13-07-2025) and Trial Reels scheduling (02-04-2026) (via `viral/instagram.md` [S15][S16]).
12. Instagram, "Instagram Ranking Explained", 31-05-2023. https://about.instagram.com/blog/announcements/instagram-ranking-explained/
13. Instagram, "Rewarding original creators on Instagram", 30-04-2026. https://creators.instagram.com/blog/rewarding-original-creators-on-instagram
14. Social Media Today, Instagram shares algorithm insights, 22-01-2025. https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/
15. Social Media Today, Instagram chief shares algorithm insights and posting tips, 24-09-2026. https://www.socialmediatoday.com/news/instagram-chief-shares-algorithm-insights-and-posting-tips/831326/
16. Appota × SOI.Pro, Vietnam digital entertainment 2024–2025, 05-06-2025 (via `viral/instagram.md` [V14]).
17. Buffer, Best Time to Post on Instagram in 2026 (9.6M posts), 21-01-2026 (via `viral/instagram.md` [S42]; URL not recorded there).
