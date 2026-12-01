# Facebook: posting playbook (dang-bai)

Written 02-12-2026 for the posting step. Deeper material, not repeated here:
- Distribution, groups, Vietnamese audience and law: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/facebook.md` (researched 19/10/2026, sources in its §6).
- Caption, link route, pinned comment: `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-facebook.md`.
- Export spec, safe zones, music, QA: `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/platform-facebook.md`.

House rules (`quy-tac-nha`) and `dang-bai/SKILL.md` win where they differ. `[n]` = source in §10. **(chưa kiểm chứng)** = not verified against a primary source.

## 1. The file and the limits that bite at posting
| Item | Value | Source |
|---|---|---|
| What `dung` delivers | `facebook <stamp>.mp4`: H.264 High, 1080×1920, 30 fps, AAC 48 kHz, 20–40 s, one file with music | `dung/references/platform-facebook.md` |
| Reels via the API (what a scheduler uses) | 9:16; 1080×1920 recommended, minimum 540×960; 24–60 fps; **3 to 90 seconds**; AAC-LC 48 kHz stereo, 128 kbps+; H.264/H.265 | [1] |
| API cap | 30 API-published Reels per Page in a moving 24 hours | [1] |
| In the app | since 06-2025 all Facebook videos are shared as Reels, with no length or format limit | [2] |
| Post text | 63,206 characters **(chưa kiểm chứng)**; the house caption is much shorter | `noi-dung/references/social/platform-limits.md` |

**90-second rule for scheduling:** a Reel sent through the API must be 3–90 s [1]. Our 20–40 s cut fits; a 60–120 s test cut longer than 90 s must be posted in the app by the owner.

**Safe zones:** load-bearing box x 70–930, y 290–1420; a Reel shown in Feed can be cropped towards 4:5 (y 285–1635) and the box fits inside it (`dung/references/platform-facebook.md`).

## 2. Length sweet spot
- House length 20–40 s stays the default.
- Meta (07-10-2025): Reels over 1 minute are more than 50% of Facebook watch time [3]. Socialinsider (39M videos, 2025; published 27-04-2026) finds Reels engagement rising up to 120–180 s [4]. Correlational: a 60–120 s story cut is a test the owner asks for, posted in the app (see the 90-second rule).

## 3. Caption and hashtags
- Facebook's Recommendation Guidelines make "long captions unrelated to the core content" ineligible for recommendation [5]. The caption is about the video; long is fine only when the story is the content.
- Engagement bait ("explicitly request engagement (such as votes, shares, comments, tags, likes…)") is demoted [6]. One real question that draws a short story works with Meta's comment-length and relevance inputs [7].
- Hashtags: no Meta statement says they lift reach; keep 1–3 real ones, without diacritics as typed (`viral/facebook.md` §3.4, myth 13).
- dang-bai copies `noi-dung`'s caption word for word and never rewrites it.

## 4. Link and affiliate notes
- **Facebook × Shopee affiliate banner (live in Vietnam since 22-10-2025):** link the owner's Page or professional profile to one Shopee Affiliate account, then tag one product per post or Reel. Reported requirements: product visible, Reel longer than 10 s, posted natively on Facebook (cross-posts from Instagram don't carry the banner), not available in Groups or Live (VietNamNet 22-10-2025; Metricool 06-05-2026) [8]. This is the first choice for Shopee partner links.
- **Link quota (Meta One):** some Pages and professional accounts are limited to 2 posts with external links per month unless they pay for Meta One (test since 12-2025; widened 15/17-09-2026) [9][10]. Reported details: links in comments count; links through Facebook's affiliate partnerships, links to Meta apps and ads are exempt (Blotato 23-09-2026; NC State 05-10-2026) [11] **(chưa kiểm chứng in Meta's own text)**. A Social Media Examiner report of 12-11-2026 says the limit now also covers personal profiles **(chưa kiểm chứng)** [12]. Plan: banner first; a pinned-comment link only when the owner has quota left; extra links show as plain text.
- **Groups:** banners don't work there; follow each group's rules; real profile only; 1–2 posts a week per group, 3–5 days apart, at most 2 groups a day (practitioner playbook kept in `viral/facebook.md` §3.2). Group posting is the owner's own act, never scheduled by the room.
- **Spam standard:** no cloakers, chains of shorteners or redirects to a "substantially different domain" [13].

## 5. Disclosure facts (owner's job, not a dang-bai step)
Plain facts so the owner knows them. **Owner's job: switch these on in the Facebook app (or in the scheduler's Facebook options where offered) before or at posting.** House rule stays: no disclosure chip on the video and nothing in the caption; the tips file carries one reminder line.
- **Paid partnership (Branded content tool):** Meta's branded content rules ask creators to tag the business partner when there is an exchange of value; the tag shows "Paid partnership" (Branded content on Reels, 17-10-2022) [14]. Whether a pure commission link with no agreement with the brand counts is not stated by Meta **(chưa kiểm chứng)**.
- **AI info:** Meta requires self-disclosure for organic content with "photorealistic video or realistic-sounding audio" that was digitally created or altered, and may apply penalties when it is missing (Labeling AI Content, 19-02-2025) [15]. A realistic TTS voice counts as realistic-sounding audio.
- Vietnamese law (Luật 75/2025, Luật AI 134/2025): summary in `viral/facebook.md` §4.

## 6. Posting frequency
- Buffer (4.8M channel-weeks, ~161,000 profiles): weeks with no post underperform an account's own growth baseline; reach per post falls at very high frequency (15.7M posts) (State of Social Media Engagement 2026, 05-03-2026) [16].
- Meta's Spam standard bans very high-frequency and repetitive posting [13].
- Meta surfaces 50% more same-day Reels (07-10-2025): fresh posts get a push [3].
- **Room default:** 4–5 Reels a week on the Page, at most 1 a day, different products or angles on consecutive days (`lich-dang.md`).

## 7. Cross-posting and re-uploads
- Meta's originality rules (13-03-2026): content "filmed or produced directly by" the Page owner is original; re-uploads and "low-value changes" (borders, inserted captions, speed changes) are deprioritized, and accounts that mostly post them can become non-recommendable and lose monetization [17].
- Upload the clean `facebook <stamp>.mp4` natively. Don't use Instagram's "share to Facebook" for affiliate Reels: the Shopee banner needs a native Facebook post [8].
- Never re-upload the same file on the Page. A winner gets a new cut (`lich-dang.md` §4).

## 8. What the system rewards (official)
- For unconnected content Meta predicts sharing, private sharing via Messenger and WhatsApp, and screenshots; since 07-10-2025 saves feed Reels recommendations [3][18].
- The Feed model lists average comment length and comment relevance as inputs, and predicts each user's chance of clicking an outside link (Feed AI system card, updated 06-10-2026) [7].
- Unoriginal content, unrelated long captions, coordinated comment networks, weight-loss product selling and cosmetic-surgery promotion are not recommended [5].

## 9. Best posting times for a Vietnamese audience
- **No Vietnam dataset with a stated sample exists.** Vietnamese agency guides converge on **11:00–13:00** and **19:00–22:00**, with mothers often online about 21:00–23:00 after children sleep; none shows data, and OneZ Digital (31-03-2026) calls its windows starting hypotheses [19].
- Global studies disagree: Buffer (14M posts, 19-10-2026) weekday mornings 6–11 a.m., Thursday 9 a.m. best, Saturday worst [20]; Sprout Social (~2B engagements, 31-03-2026) Tuesday–Wednesday 12–8 p.m., weekends worst [21]. All in local time, mostly Western accounts.
- **What the room does:** start with **11:30–12:30** and **20:00–21:30**, use 07:00–09:00 and 21:30–23:00 as exploration slots, check Meta Business Suite "when your followers are online" as a tie-breaker, and switch to the owner's own best windows once the tracker has enough rows (`README.md` §3). Post when the owner can reply in the next 2–4 hours.

## 10. Sources
1. Meta for Developers, Reels Publishing API guide, read 02-12-2026. https://developers.facebook.com/docs/video-api/guides/reels-publishing
2. Meta Newsroom, "Making it easier to create videos on Facebook", 17-06-2025. https://about.fb.com/news/2025/06/making-it-easier-create-videos-facebook/
3. Meta Facebook Reels and Feed update, 07-10-2025, via TechCrunch. https://techcrunch.com/2025/10/07/facebook-updates-its-algorithm-to-give-users-more-control-over-which-videos-they-see/
4. Socialinsider, "How long can a video be on Facebook" (39M videos, 2025), 27-04-2026. https://www.socialinsider.io/blog/how-long-can-a-video-be-on-facebook/
5. Facebook Help Center, Recommendation Guidelines, checked 19-10-2026. https://www.facebook.com/help/1257205004624246
6. Meta Transparency Center, Content Distribution Guidelines: Engagement Bait, checked 19-10-2026. https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/
7. Meta Transparency Center, Facebook Feed AI system, updated 06-10-2026. https://transparency.meta.com/features/explaining-ranking/fb-feed/
8. VietNamNet, Shopee and Meta launch affiliate tools for Vietnamese creators, 22-10-2025 (https://vietnamnet.vn/en/shopee-and-meta-launch-affiliate-tools-for-vietnamese-creators-2455262.html); Metricool, Facebook affiliate marketing 2026, 06-05-2026 (https://metricool.com/facebook-affiliate-marketing/).
9. TechCrunch, Facebook tests a link-posting limit, 17-12-2025. https://techcrunch.com/2025/12/17/facebook-is-testing-a-link-posting-limit-for-professional-accounts-and-pages
10. Social Media Today, "Facebook Pages get charged for link posts", 17-09-2026. https://www.socialmediatoday.com/news/facebook-pages-get-charged-for-link-posts/
11. Blotato, Meta One link limits, 23-09-2026 (https://www.blotato.com/blog/meta-one-link-limits); NC State Extension, 05-10-2026 (https://marketing.ces.ncsu.edu/news/new-facebook-link-limits-what-you-need-to-know/); Meta Help, About Meta One plans (https://www.meta.com/help/subscriptions/960854640235758/).
12. Social Media Examiner news roundup, 12-11-2026 (search result, page not opened). https://www.socialmediaexaminer.com
13. Meta Community Standards: Spam, checked 19-10-2026. https://transparency.meta.com/policies/community-standards/spam/
14. Adweek, Branded content on Facebook Reels rolls out globally, 17-10-2022. https://www.adweek.com/social-marketing/branded-content-on-facebook-reels-rolls-out-globally/
15. Meta Transparency Center, Labeling AI Content, 19-02-2025. https://transparency.meta.com/governance/tracking-impact/labeling-ai-content/
16. Buffer, State of Social Media Engagement 2026 (52M+ posts), 05-03-2026. https://buffer.com/resources/state-of-social-media-engagement-2026/
17. Meta, "Rewarding Original Creators on Facebook", 13-03-2026 (PublicNow mirror https://www.publicnow.com/view/58F9890D7361818ABAACF0B81F332996267588B3; TechCrunch https://techcrunch.com/2026/03/13/facebook-makes-it-easier-for-creators-to-report-impersonators/).
18. Meta Transparency Center, Facebook Reels AI system, updated 19-06-2026. https://transparency.meta.com/features/explaining-ranking/fb-reels/
19. OneZ Digital, Tối ưu giờ vàng Facebook 2026, 31-03-2026. https://onezdigital.vn/blog/toi-uu-gio-vang-facebook-2026 (practitioner, no data)
20. Buffer, Best time to post on Facebook (14M posts), 19-10-2026. https://buffer.com/resources/best-time-to-post-on-facebook/
21. Sprout Social, Best times to post on Facebook 2026, 31-03-2026. https://sproutsocial.com/insights/best-times-to-post-on-facebook/
