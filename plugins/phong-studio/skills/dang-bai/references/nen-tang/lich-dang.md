# Lịch đăng: 3 posts a day across the platforms

Written 02-12-2026. This file decides **what goes out where and when** in a week. How the approved plan is put into Buffer is in `../lich-buffer.md` (another builder's file); the conductor's weekly mode reads this plan. Nothing here goes out without Cổng 4 (House rule 9). Platform facts and sources are in the platform files next to this one; times follow their §9 start windows until the tracker knows better (`README.md` §3).

## 1. Weekly quota (21 posts)
| Platform | Posts a week | Why this share |
|---|---|---|
| TikTok | 7 (one a day) | Main affiliate platform in Vietnam; TikTok says "Post more often!" and the biggest per-post gain in Buffer's data is from 1 to 2–5 a week, with more posts raising the odds of an outlier (`tiktok.md` §6) |
| Facebook | 5 | Largest Vietnamese reach; weeks without posts underperform, reach per post falls only at very high frequency (`facebook.md` §6) |
| Instagram | 3 | Small Vietnamese audience (11.7M ad reach); 3–5 a week is Buffer's sweet spot (`instagram.md` §6) |
| Threads | 3 | Small, conversation-first; the owner may add his own text posts (`threads.md` §6) |
| YouTube Shorts | 3 | Optional; Shorts resurface for days, so fewer posts still compound (`youtube-shorts.md` §6, §9) |

Without YouTube Shorts, its three slots go to Instagram (Fri 19:30), Threads (Sat 19:30) and Facebook (Sun 19:30): TikTok 7, Facebook 6, Instagram 4, Threads 4.

## 2. Template week (Vietnam time, +07)
**Daily times: 12:00 · 19:30 · 21:15.** These are the recommended `lich_khung_gio` for the weekly schedule (`scripts/lich_tuan.py`, config `.phong/config.json`), replacing its placeholder 11:30 · 19:30 · 21:30. Why: 11:30–13:00 and 19:00–22:00 are the windows Vietnamese guides give for TikTok and Facebook; 19:30–22:00 is the start window for Instagram, Threads and YouTube Shorts; 21:00–23:00 is when mothers are online after children sleep (each platform file §9). None of these is proven for Vietnam: they are starting hypotheses until the tracker decides (`README.md` §3).

| Day | 12:00 | 19:30 | 21:15 |
|---|---|---|---|
| Mon | Facebook | TikTok | Threads |
| Tue | TikTok | Threads | Facebook |
| Wed | Facebook | Instagram | TikTok |
| Thu | Threads | TikTok | Instagram |
| Fri | Facebook | YouTube Shorts | TikTok |
| Sat | TikTok | YouTube Shorts | Facebook |
| Sun | TikTok | YouTube Shorts | Instagram |

- In `lich_tuan.py` each cell is one slot with one platform (`T2-1` = Monday 12:00, `T2-2` = Monday 19:30, …).
- Every platform sits in its start windows: TikTok rotates lunch, evening and late evening so the tracker sees all three; Facebook gets lunch and the late mothers' window; Instagram Wed/Thu/Sun evenings; Threads Tue–Thu evening and lunch; YouTube Shorts Friday and weekend evenings (Buffer's best Shorts days).
- **Exploration:** once a week the conductor moves one slot to a window nobody has tried yet (07:30, or 17:30–18:00 for Friday's YouTube Short), so the tracker keeps learning. Once `README.md` §3 gives a platform two proven windows, move its slots there and keep one slot in five as exploration.
- The gaps (12:00 → 19:30 → 21:15) leave the owner time to answer comments in the first hour of each post.
- **One video on several platforms in one slot** (allowed by `lich_tuan.py`): use it only when the owner wants fewer videos. Pick 19:30 or 21:15, which sit in every platform's start window; 12:00 does not suit Instagram or YouTube Shorts.

## 3. Filling the slots (avoid repetition)
Inputs: the approved, not yet posted deliveries in `results/<platform>/…` and their tracker rows (`slug`, `hook_id`, `angle`, `format`). A **concept** = one product × one hook variant; it usually has a cut for each platform.

1. **One post per platform per day.** Never two posts on one platform in one day.
2. **A concept goes out only once ever on each platform.** By default stagger its platforms over 1–4 days, starting where the signal is fastest (TikTok) or where the owner asked: the room learns which platform it suits, and the owner's comment load stays light. Several platforms in one slot only as in §2.
3. **Same product on the same platform: at least 2 days apart.** Hook variants of one product go on different days, so the winning hook shows (SKILL.md Job 3).
4. **Back-to-back posts on one platform** differ in product, or at least in angle and hook family (the `hook_id` prefix).
5. **TikTok:** never two variants of one product within 48 hours. Near-identical variants trigger the TikTok Shop VN Content Posting Limit (5 flagged in 7 days → 7 shoppable posts for 7 days, `tiktok.md` §6); `dung`'s variants differ in hook, shot order and at least one voice line.
6. **Not enough fresh concepts:** leave the slot empty and tell the conductor which slots lack content. Never fill a slot by re-uploading a file.
7. **Sale days:** in the 1–3 days before 9.9, 10.10, 11.11, 12.12 and during the Tết season, give the best slots to the product's strongest concept (hypothesis; tag those rows `sale` in `notes` so the time analysis skips them).
8. **Comments and replies stay the owner's.** The room never comments, replies or DMs for him.

## 4. When to repost a winner
**Winner** (checked at 7 days, per platform): `views_7d` at least 2× the platform's median `views_7d` over its last 10 posts, **and** a buying signal (`link_clicks` or `orders` above that platform's median, or the owner reports buying comments such as "xin link", "giá bao nhiêu"). A reach-only winner (views without buying signals) lends its hook, not its product pitch.

1. **Spread first.** If the concept has not run on another platform, schedule its clean cut there within 7 days.
2. **Remix, never re-upload.** On the same platform the same file never goes out again: TikTok counts reposting your own video as unoriginal on TikTok Shop VN, Instagram shows "content already posted on Instagram" less, Meta deprioritizes re-uploads, YouTube treats repetitive uploads as inauthentic (sources in each platform file §7). Ask the conductor for a remix: a new first 3 seconds from the winner's hook family, a different shot order, at least one new voice line and a new caption opening. It is a new delivery with its own tracker row and `remix-of=<post_url>` in `notes`.
3. **Wait before the remix goes out on the same platform:**
   | Platform | Wait | Reason |
   |---|---|---|
   | TikTok | 14 days | Views surge in days 1–5 and 96% of reach lands within 10 days (`tiktok.md` §8) |
   | Facebook | 14 days | Fresh posts get the push; let the original finish (`facebook.md` §6) |
   | Instagram | 14 days; test the remix as a Trial Reel first when the account qualifies | 70% of views come in 3 days; Trial Reels reach non-followers only (`instagram.md` §4, §6) |
   | Threads | 7 days, with new text | Conversation cools fast; the post is the text (`threads.md` §8) |
   | YouTube Shorts | 21 days | Shorts resurface for days or weeks (`youtube-shorts.md` §7) |
4. **Limits.** At most 2 remixes per winner per platform in 30 days. Stop when a remix lands below the platform's median `views_24h`.
5. **Never delete a flop to post it again.** On TikTok deleted videos stop getting traffic and violations stay on the account (`tiktok.md` §7). Leave it up or set it private.

## 5. The weekly plan dang-bai hands over
One table for the conductor (Cổng 4 and the weekly mode): day · time · platform · results folder · concept (`slug` + `hook_id`) · time source (tracker window with its index and n, or "khung thử") · status (chờ duyệt / đã lên lịch / đăng tay / trống). Buffer steps: `../lich-buffer.md`.
