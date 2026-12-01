# Threads: posting playbook (dang-bai)

Written 02-12-2026 for the posting step. Deeper material, not repeated here:
- Ranking, Vietnamese audience, culture and law: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/threads.md` (researched 10/2026, numbered sources in its §6).
- Main post, reply chain, link route: `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-threads.md`.
- Export spec, safe zones, captions burned in: `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/platform-threads.md`.

House rules (`quy-tac-nha`) and `dang-bai/SKILL.md` win where they differ. `[n]` = source in §10. **(chưa kiểm chứng)** = not verified against a primary source.

## 1. The post and the limits that bite at posting
| Item | Value | Source |
|---|---|---|
| What `dung` delivers | `threads <stamp>.mp4`: H.264 High, 1080×1920, 30 fps, AAC 48 kHz, 15–30 s, one file with music, captions burned in | `dung/references/platform-threads.md` |
| Text | at most **500 characters** per post; a text attachment can add up to 10,000 | [1][2] |
| Links | at most **5 links per post**; more fails with `THREADS_API__LINK_LIMIT_EXCEEDED` (enforced since 22-12-2025) | [3] |
| Video via the API | at most 5 min, at most 1 GB, 23–60 fps, 9:16 recommended | [1] |
| Images, carousels | JPEG/PNG up to 8 MB; carousels 2–20 items | [1] |
| API caps | 250 published posts and 1,000 replies per profile in a rolling 24 hours | [1] |
| Topic tag | one per post; "Posts with topics tend to get more views" (@threads, 27-05-2025) | [4] |
| Native scheduling | available to all users since 01-2025, up to 75 days ahead (TechCrunch 23-01-2025; MacRumors 24-01-2025) | [5] |

On Threads the text is the post and the video proves one claim in it. Videos autoplay muted and Threads has no closed or auto captions (UC Berkeley, updated 16-03-2026) [6], so the burned-in captions from `dung` are required.

## 2. Length sweet spot
- House length 15–30 s stays. The head of Threads said (16-06-2026) he will not add a vertical video tab and runs Threads as a "quiet app" (TBPN interview, via `viral/threads.md` tip 7). Video supports the text; it is not the show.
- Format explained only about 0.16% of the variation in engagement within the same account (Buffer, ~1.85M posts, 26-02-2026) [7].

## 3. Main post and topic tag
- The main post is `1 caption threads <stamp>.txt`, ≤ 500 characters counted with emoji. One Vietnamese topic tag chosen from live Vietnamese posts (`viral/threads.md` C9).
- No engagement bait: "comment 'có' để nhận link", "tag 3 người", "share để nhận quà" and the like (Recommendation Guidelines, via `viral/threads.md` §4.1).
- dang-bai copies `noi-dung`'s text word for word and only counts characters and links.

## 4. Link and affiliate notes
- Links are not down-ranked but people engage with them little (Mosseri 11-2024); in 06-2025 he said link posts are now "ranked properly" (via Social Media Today, 08-06-2025) [8]. Buffer's 2025 data still puts link posts last on engagement rate (05-03-2026) [9]. Reply 1 with the link is fine.
- Use only the affiliate program's own link: Shopee's rules ban wrapping links, third-party shorteners and link-conversion tools (Shopee notice via Tuổi Trẻ/PLO 05-10-2024; anti-fraud notice 09-09-2026, via `viral/threads.md` §3.5).
- Never drop the link under other people's posts. Taiwan shows organised backlash against undisclosed affiliate self-replies (`viral/threads.md` R7).
- Treat Threads as a conversation and trust channel: Vietnamese practitioners report "reach cao nhưng tỉ lệ chuyển đổi hên xui" (anecdote, 03-10-2025, via `viral/threads.md` §3.5).

## 5. Disclosure facts (owner's job, not a dang-bai step)
Plain facts so the owner knows them. **Owner's job: switch these on in the Threads app before or at posting.** House rule stays: no disclosure chip on the video and nothing in the post; the tips file carries one reminder line.
- **"Mark as paid partnership"** exists on Threads posts (Social Media Today, 16-10-2023) [10].
- **AI label:** Meta's AI labelling covers Threads; realistic video and realistic-sounding audio need the owner's disclosure (Meta Newsroom 06-02-2024) [11]. The Threads "AI label" switch is described in Instagram Help 407718162047721 (via a secondary summary, 12-10-2026) **(chưa kiểm chứng live)** [12].
- Vietnamese law summary: `viral/threads.md` §4.2.

## 6. Posting frequency
- Metricool's average for Threads accounts was 6.46 posts a week (Social Media Study 2026, 10-12-2025) [13]. Buffer: top performers post more, but reach per post can fall (05-03-2026) [9].
- Replies matter: Buffer (128,000+ posts, 24-02-2026) found replying to comments linked to more engagement [14]; the ranking system reads reply depth over the past hour and 6 hours (§8).
- **Room default:** 3 video posts a week, at most 1 a day. The owner may add his own text posts; the room never writes or posts replies for him.

## 7. Cross-posting and re-uploads
- Threads says unoriginal content limits distribution (@threads, 21-10-2024, via `viral/threads.md` §4.1). Instagram's 30-04-2026 rule (watermarks and credits are not edits) may apply too **(chưa kiểm chứng for Threads)**.
- Don't use Instagram's "share to Threads" for the room's posts: the Threads post needs its own text, topic tag and reply-1 link.
- Upload the clean file; never a video downloaded from another app.

## 8. What the system rewards (official)
- Meta's Threads feed system card lists engagement on a post's replies-to-replies ("descendants within level 2") over the past hour and the past 6 hours, and a prediction of how likely a viewer is to reply (updated 07-03-2025) [15]. No thresholds or weights are published.
- Recommendation Guidelines exclude clickbait, engagement bait, contests, exaggerated health claims, health-claim product selling and cosmetic procedures (via `viral/threads.md` tip 4). Check Account Status when reach collapses.

## 9. Best posting times for a Vietnamese audience
- **No large Vietnamese posting-time dataset exists.** Closest evidence: Taiwan (QSearch, 36.5M posts, 2025; published 25-02-2026) peaks on weekday evenings 20:00–22:00, Thursday 20:00 first [16]; a small Vietnamese Gen Z survey (ZLab, n=206 convenience sample, 13-05-2025) reports evening and late-night use [17]; Buffer's global sample (2.5M posts, 04-02-2026) favours weekday mornings 6–11 a.m. and finds 6–11 p.m. weakest [18]. A Vietnamese vendor suggests 07:00–09:00, 11:30–13:30 and 19:00–22:00 (TangFollow, 28-08-2026; sells follower services, low weight) [19].
- **What the room does:** start with **Tue–Thu 20:00–22:00** and **11:30–13:00**, use 07:00–09:00 as the exploration slot, compare views and replies at 24 h and 48 h, and switch to the owner's own best windows once the tracker has enough rows (`README.md` §3). Post when the owner can answer replies in the first hour.

## 10. Sources
1. Meta for Developers, Threads API overview (limits and media specs), read 02-12-2026. https://developers.facebook.com/docs/threads/overview
2. Meta for Developers, Threads text attachments. https://developers.facebook.com/documentation/threads/create-posts/text-attachments
3. Meta for Developers, Threads API changelog (5-link limit from 22-12-2025). https://developers.facebook.com/docs/threads/changelog
4. @threads, "Posts with topics tend to get more views…", 27-05-2025. https://www.threads.com/@threads/post/DKKd8RZA05z
5. TechCrunch, Threads rolls out a post scheduler, 23-01-2025 (https://techcrunch.com/2025/01/23/threads-rolls-out-a-post-scheduler-markup-feature-and-more); MacRumors, 24-01-2025 (https://www.macrumors.com/2025/01/24/threads-now-lets-you-schedule-posts).
6. UC Berkeley Digital Accessibility, Video caption support for social media platforms, updated 16-03-2026 (via `viral/threads.md` source 46).
7. Buffer (J. Winternheimer), "Threads: does post format matter?", 26-02-2026 (via `viral/threads.md` source 38).
8. Social Media Today, Meta says link posts are ranked properly on Threads, 08-06-2025. https://www.socialmediatoday.com/news/meta-says-link-posts-ranked-properly-threads-reach/750126/
9. Buffer, The State of Social Media Engagement in 2026 (52M+ posts), 05-03-2026. https://buffer.com/resources/state-of-social-media-engagement-2026/
10. Social Media Today, Threads adds "Mark as paid partnership", 16-10-2023 (via `viral/threads.md` source 24).
11. Meta Newsroom, "Labeling AI-Generated Images on Facebook, Instagram and Threads", 06-02-2024. https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/
12. Instagram Help, "Label AI content on Threads" (help.instagram.com/407718162047721), as summarised by ScrubPhoto, 12-10-2026 (secondary).
13. Metricool, Social Media Study 2026 (39.8M posts), 10-12-2025. https://metricool.com/press-release-2026-social-media-study/
14. Buffer, replying to Threads comments (128,000+ posts), 24-02-2026 (via `viral/threads.md` source 40).
15. Meta Transparency Center, Instagram Threads Feed AI system, updated 07-03-2025. https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/
16. QSearch via BusinessNext, Taiwan Threads posting times (36,465,742 posts), 25-02-2026 (via `viral/threads.md` source 42).
17. ZLab, "Bắt vibe Gen Z khi lướt Threads" (n=206), 13-05-2025 (via `viral/threads.md` source 59).
18. Buffer, The Best Time to Post on Threads in 2026 (2.5M posts), 04-02-2026 (via `viral/threads.md` source 39).
19. TangFollow, "Khung giờ đăng Threads", 28-08-2026 (vendor, via `viral/threads.md` source 58).
