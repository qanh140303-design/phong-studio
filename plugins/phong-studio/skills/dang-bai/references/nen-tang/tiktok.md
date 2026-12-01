# TikTok: posting playbook (dang-bai)

Written 02-12-2026 for the posting step. It sums up what matters at the moment of posting and points to the deeper files instead of repeating them:
- Craft, retention, search and Vietnamese law: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/tiktok.md` (researched 19–20/10/2026, full source list in its §6).
- Caption, hashtags, link route, pinned comment: `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-tiktok.md`.
- Export spec, safe zones, music files, QA: `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/platform-tiktok.md`.

Where this file and the House rules (`quy-tac-nha`) or `dang-bai/SKILL.md` differ, the House rules and SKILL.md win. `[n]` = source in §10. **(chưa kiểm chứng)** = not verified against a primary source.

## 1. The file and the limits that bite at posting
| Item | Value | Source |
|---|---|---|
| What `dung` delivers | `tiktok <stamp>.mp4` (with music) and `tiktok-khong-nhac <stamp>.mp4`: H.264 High, 1080×1920, 30 fps, AAC 48 kHz, 20–35 s | `dung/references/platform-tiktok.md` |
| Upload limits through the API (what Buffer uses) | MP4/WebM/MOV; H.264 recommended; 23–60 fps; 360–4096 px each side; at most 10 min; at most 4 GB | [1] |
| Caption through the API | at most 2,200 UTF-16 characters. In-app captions are reported at 4,000 **(chưa kiểm chứng)**. Plan for 2,200; the house caption is 100–300 anyway | [2], `noi-dung/references/social/platform-limits.md` |
| API privacy | an unaudited posting app can only post private videos. Whether Buffer's TikTok app is audited is **chưa kiểm chứng**: check that the first scheduled post goes out public | [2] |
| API daily cap | no number published; a `spam_risk_too_many_posts` error appears when the per-user cap is reached | [2] |

**Safe zones:** keep everything load-bearing in x 70–930, y 290–1420; hook, CTA, keyword and offer above y 1260 and left of x 780 below y 840 (TikTok's in-feed template, files 04-2025) [3]. `dung` already checks this; dang-bai only re-checks the cover frame if the owner picks a new cover.

## 2. Length sweet spot
- House length 20–35 s stays. Median retention on 10,000 brand videos: 84% at 1 s, 56% at 3 s, 44% at 5 s, 28% at 10 s (MuseOn, 07-2026) [4]. Most viewers decide in the first 5 s, so length matters less than the opening.
- Engagement by length is U-shaped (lowest at 30–45 s) and views peak at 120–180 s (Socialinsider, 21-08-2026) [5]. A longer cut is an owner-requested test, not a default.

## 3. Caption and hashtags
- Structure (from `noi-dung`): line 1 = hook + main search keyword; 100–300 characters in total; the product named in words. TikTok search "values relevance over video views and engagement" and "irrelevant text stacking will actually negatively affect your video traffic" (Creator Academy, 19-08-2026) [6].
- Hashtags: TikTok recommends "2 to 3 relevant hashtags" [6]. A 5-hashtag cap was reported from 08-2025 (Social Media Today, 17-08-2025) [7] but TikTok never confirmed it **(chưa kiểm chứng)**. House: 3–5, never more than 5, no #fyp / #xuhuong.
- dang-bai copies the caption word for word. It only counts characters and hashtags and reports a breach to `noi-dung`; it never rewrites.

## 4. Link and affiliate notes
- **Store partner link (the room's default):** links in captions are not clickable. Route: comment keyword → the owner DMs the link; the link also goes in the pinned comment; link in bio only if the account is eligible (the owner checks in the app). Keep the push soft: TikTok will "reduce visibility of content directing users to purchase products off-platform in markets where TikTok Shop is available" (stated under LIVE; whether it covers short videos is **chưa kiểm chứng**) [8].
- **TikTok Shop affiliate (only if the owner joins):** 1,000+ followers, 18+, chip CCCD with NFC scan, tax code (Academy, 17-07-2026 and 22-07-2026) [9]. Creator Health Rating 0–1,000 points: deductions of 10–40 per piece of content (unoriginal, minors, AI not disclosed, exaggerated claims); at 150/100/50 points shoppable videos, LIVE and Showcase are blocked for 3/7/14 days [9]. Product-link videos can use only Commercial Music Library tracks [10]. Shop content may not send users off-platform [9]. Whether to use the orange cart is an owner decision (see `viral/tiktok.md` tip 7).

## 5. Disclosure facts (owner's job, not a dang-bai step)
Plain facts so the owner knows them. **Owner's job: switch these on in the TikTok app (or in Buffer's TikTok options) before or at posting.** House rule stays: no disclosure chip on the video and nothing in the caption; the tips file carries one reminder line.
- **Paid partnership / branded content:** TikTok's Branded Content Policy (published 04-08-2026, in force 31-08-2026) counts commission-link content as branded content; commercial content without the content-disclosure setting can lose For You reach, and TikTok gives 24 hours to add it once it detects links, promo codes or "buy now" lines [11]. TikTok's own test on nearly 2 million videos found "no performance difference" from disclosure (2023) [12]. In the API the switches are `brand_content_toggle` (third-party paid partnership) and `brand_organic_toggle` (own business) [2].
- **AI-generated content:** TikTok requires a label on realistic AI people or scenes and may add one automatically when content carries Content Credentials (C2PA); an automatic label cannot be removed (TikTok Newsroom 24-11-2025; Hootsuite 03-11-2026) [13]. "Turning on the AI-generated content setting won't affect the distribution of your video" (Help Center, undated) [14]. API field: `is_aigc` [2]. TikTok Shop VN deducts 20 points for undisclosed AI [9].
- Vietnamese law (Luật 75/2025 ad notice "ngay trước và trong khi"; Luật AI 134/2025 + NĐ 142/2026 labels): summary in `viral/tiktok.md` §4.

## 6. Posting frequency
- TikTok: "Post more often!", but "Frequency helps with momentum, but it doesn't fix a hook problem", and "Check your data over a 4-week window before making a direction change" (Creator Academy, 06–08-2026) [6].
- Buffer (11.4M posts, 08-10-2025): the biggest per-post gain comes from going from 1 to 2–5 posts a week; more posting raises the odds of an outlier, not typical views [15].
- **TikTok Shop VN Content Posting Limit** (24-08-2026): stock text-to-speech over basic overlays, near-identical variants, price-only clips and batches of AI videos count as "repetitive non-engaging"; 5 or more flagged videos in 7 days cap shoppable posts at 7 for the next 7 days [9].
- **Room default:** 5–6 posts a week, at most 1 a day per account, variants of one product on different days (`lich-dang.md`).

## 7. Cross-posting and re-uploads
- Post the clean file from `results/`, never a video downloaded from another app (other apps' watermarks hurt on Instagram [16]; on TikTok, unoriginal or reproduced content "that does not have any new or creative changes" is FYF-ineligible [17]).
- Never re-upload the same render on TikTok. "Deleted videos stop receiving traffic", "Deleting your violative content does not remove the violation" (Creator Academy 16-07-2026; Help Center) [6], and reposting your own video counts as unoriginal on TikTok Shop VN (22-09-2026) [9]. A winner gets a new cut instead (`lich-dang.md` §4).
- Never run one video on several accounts (TikTok Shop VN, 08/09-2026, via `dung/references/platform-tiktok.md`).

## 8. What the system rewards (official)
- Watch time weighs most: "the time spent watching a specific video is generally weighted more heavily than other factors" (EU disinformation-code report, 03-2026) [18]. It also predicts likes, shares, comments, follows, "Finish, skip, or favorite" and "Not Interested" (Transparency Center, undated) [19].
- Very similar videos (for example the same sound) are swapped out of one viewer's feed [19]. No official "first hour" or seed-audience rule exists [19].
- Search ranks on relevance to the typed term [6]. Videos surge in days 1–5; 96% of reach lands within 10 days (Socialinsider, 23-10-2025) [5].

## 9. Best posting times for a Vietnamese audience
- **No Vietnam dataset with a stated sample exists** (checked 19-10-2026 and again 02-12-2026; Vietnamese blogs repeat windows without data) [20].
- Practitioner windows (+07): 06:00–09:00, 11:30–13:30, 18:00/19:00–21:00/22:00, and 22:00–24:00 for Gen Z; post 15–60 minutes before the peak and test for 7–14 days (Huỳnh Quốc Cường 31-03-2025; Ecomobi 30-05-2026) [21]. One vendor says 19:00–22:00 every day (Multilogin, 07-2026, practitioner) [20].
- Global studies disagree (Sprout 31-03-2026 avoids weekends; Buffer and Hootsuite rate Saturday highly) [15].
- **What the room does:** start with **19:30–21:30** (main) and **11:30–13:00** (second), use 07:00–09:00 and 21:30–23:00 as exploration slots, and switch to the owner's own best windows as soon as the tracker has enough rows (method in `README.md` §3). TikTok Analytics → Followers shows when the owner's followers are active; use it as a tie-breaker.
- Plan around sale days: 9.9, 10.10, 11.11, 12.12 and the 6-week Tết season (Metric, via `viral/tiktok.md` §3).

## 10. Sources
1. TikTok for Developers, Content Posting API, Media Transfer Guide, read 02-12-2026. https://developers.tiktok.com/doc/content-posting-api-media-transfer-guide
2. TikTok for Developers, Content Posting API reference (Direct Post), updated 25-11-2026, read 02-12-2026. https://developers.tiktok.com/doc/content-posting-api-reference-direct-post
3. TikTok Ads Help, Auction In-Feed Ads with safe-zone templates (help updated 06-2026; template files 04-2025). https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads
4. MuseOn, "Hooked or skipped", 07-2026. https://museon.ai/blog/hooked-or-skipped
5. Socialinsider, video statistics (21-08-2026) and virality insights (23-10-2025). https://www.socialinsider.io/social-media-benchmarks/social-media-video-statistics
6. TikTok Creator Academy: For You feed, Search, Posting cadence for publishers, Diagnose traffic issues (06–08-2026). https://www.tiktok.com/creator-academy
7. Social Media Today, five-hashtag limit report, 17-08-2025 (TikTok has not confirmed). https://www.socialmediatoday.com
8. TikTok Community Guidelines, Regulated goods and commercial activities (version in force 13-09-2025; newer version released 25-08-2026). https://www.tiktok.com/community-guidelines/en/
9. TikTok Shop VN Seller University: Content Posting Limit (24-08-2026), Creator Health Rating (25-09-2026), Unoriginal content (22-09-2026), Creator requirements (17-07-2026), Identity and tax (22-07-2026), AIGC (27-08-2026). https://seller-vn.tiktok.com/university
10. TikTok Support, Commercial use of music (undated). https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/commercial-use-of-music-on-tiktok
11. TikTok Branded Content Policy, published 04-08-2026, in force 31-08-2026. https://www.tiktok.com/legal/page/global/bc-policy/en
12. TikTok Business Help, "About the content disclosure setting for creators" (undated; cites a 2023 test). https://ads.tiktok.com/help
13. TikTok Newsroom, "More ways to spot, shape and understand AI-generated content", 24-11-2025 (https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-generated-content?lang=en-GB); Hootsuite, AI disclosure policy for TikTok, 03-11-2026 (https://blog.hootsuite.com/ai-disclosure-policy-for-tiktok/).
14. TikTok Help Center, AI-generated content (EN and VI, undated). https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
15. Buffer, How often to post on TikTok (11.4M posts), 08-10-2025, and Sprout Social best times, 31-03-2026, as cited in `viral/tiktok.md` §5 (URLs there; not re-read 02-12-2026).
16. Instagram, "Instagram Ranking Explained", 31-05-2023. https://about.instagram.com/blog/announcements/instagram-ranking-explained/
17. TikTok Community Guidelines, Integrity and Authenticity (FYF ineligible: unoriginal or reproduced content). https://www.tiktok.com/community-guidelines/en/integrity-authenticity/
18. TikTok report under the EU Code of Conduct on Disinformation, QRE 19.1.1, 03-2026. https://disinfocode.eu/reports/tiktok/8
19. TikTok Transparency Center, "Introduction to the TikTok recommendation system" (undated). https://www.tiktok.com/transparency/en/recommendation-system
20. Vietnamese timing blogs, all without data: Mega Digital (https://megadigital.ai/vi/blog/khung-gio-vang-dang-tiktok/), Multilogin 07-2026, Sapo (https://www.sapo.vn/blog/khung-gio-vang-dang-tiktok), read 02-12-2026.
21. Huỳnh Quốc Cường, posting times, 31-03-2025; Ecomobi, khung giờ đăng TikTok, 30-05-2026 (https://ecomobi.com/vi/khung-gio-dang-tiktok-bi-quyet-len-xu-huong-nhanh). Practitioner.
