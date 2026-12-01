> **Adapted for phong-studio (2026-12-02)** from the studio's viral research `_nghien-cuu-viral/threads.md` (2025-2026 sources inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Threads: what spreads and what converts (2025–2026)

Research for the four Threads sub-agents (01 Research · 02 Content · 03 Video Director · 04 Edit Video). Template file: product-agnostic, written for mother-and-baby, family, health and beauty products sold through a store's partner link in Vietnam.

- **Compiled:** 19-10-2026 by the Threads research lead. Phase 1 only: no manual was edited.
- **Read first (already in the team):** `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/platform-threads.md`, `trend-threads`, `social-threads` (+ `platform-and-evidence.md`), `02-content/threads/references/*`, `video-spec-sheet`, and the Threads manuals of agents 02, 03 and 04 (the last two appeared at 23:03 while this was being written and were read before finishing). This file adds to them and flags where they need correcting.
- **Evidence labels:** **official** = Meta, Threads, Instagram, Vietnamese law, platform program rules · **study** = a dataset with a stated method (Buffer, Metricool, QSearch, DataReportal, Decision Lab, YouNet) · **practitioner** = agencies, tool vendors, trade press analysis · **anecdote** = single accounts, forum posts, small convenience surveys.
- **Tags:** **[NEW]** not in any team file · **[CORRECTS]** a team file says otherwise · **[CONFIRMS]** a team rule now has a better source. "Uncertain" means exactly that: do not state it as fact downstream.
- No statistic here is estimated. Every number carries its source; numbers from different studies measure different things and must not be merged.

---

## 1. Summary: the 10 highest-impact tips

1. **Design for reply depth in the first hour, then check again before 6 hours.** Meta's Threads feed system card lists, as ranking inputs, the engagement on a post's replies-to-replies ("descendants within level 2") over the past hour and the past 6 hours, and a prediction of how likely a viewer is to write a reply. A question that gets one-word answers, followed by the author asking "vì sao?" back, feeds those signals; a pile of emoji replies does not. No threshold or weight is published. (Meta system card, 07-03-2025, official) [NEW]
2. **Test Vietnamese evenings instead of copying "Thursday 9 a.m."** Buffer's global data favours weekday mornings, but QSearch's 36.5 million Taiwanese Threads posts of 2025 peak on weekday evenings 20:00–22:00 (Thursday 20:00 first), and a small Vietnamese Gen Z survey also points to 18:00–22:00 and after 22:00. Treat 20:00–22:00 Tue–Thu and 11:30–13:00 as the first two test windows for Vietnam, mornings third. (QSearch 25-02-2026 study; ZLab 13-05-2025 anecdote; Buffer 04-02-2026 study) [NEW]
3. **Links: there is no confirmed penalty and no confirmed bonus.** Mosseri said in Nov 2024 that Threads does not downrank links but people engage with them little, and in June 2025 that links are now "ranked properly" and "working much better". Buffer's 2025 data still has link posts last on engagement rate. Place the link for clarity and disclosure (reply 1 is fine), use the program's own link, and never drop it under other people's posts. (SMT 08-06-2025 official quote; Buffer 05-03-2026 study) [CORRECTS `threads-2026-reality.md`, `threads-growth-2026-reality.md`]
4. **Our categories are where Meta withholds recommendations.** Threads says content against the Recommendation Guidelines (clickbait, engagement bait, contests and giveaways) and unoriginal content limit distribution; the guidelines also exclude exaggerated health claims, health-claim product selling (e.g. weight-loss supplements) and cosmetic procedures. A post can be allowed and still never reach non-followers. Check Account Status when reach collapses. (@threads 21-10-2024; Recommendation Guidelines; SMT 08-05-2025, official) [NEW]
5. **The 2026 advertising law stack is concrete.** Luật 75/2025/QH15 (from 01-01-2026) makes the person who advertises online responsible: notify "ngay trước và trong khi" advertising, verify the advertiser, and (for influencers) never introduce a product they have not used or do not clearly understand. Mandatory warnings must be in a contrasting colour, **not smaller than the other text in the ad**, and read at the **same speed and volume** as the rest. Nghị định 342/2025 (from 15-02-2026) fixes the exact food, supplement, cosmetic and child-nutrition wording. (official) [NEW; CORRECTS the ≥ 26 px disclaimer and the TPCN wording]
6. **AI labelling is now a legal duty with a timing rule.** Luật AI 134/2025 (from 01-03-2026) and Nghị định 142/2026 (from 01-05-2026): AI audio, images or video imitating a real person's look or voice, or re-creating real events, need a visible label shown **before or at the moment** the viewer reaches the content, and whoever makes the AI content must pass that information to whoever publishes it. Meta requires its disclosure for realistic video and realistic-sounding audio; re-encoding strips C2PA, so Meta will not auto-label our renders. (official) [NEW]
7. **On Threads, video supports the text; it is not the show.** The head of Threads said in June 2026 he will not add a vertical video tab and runs Threads as a "quiet app". Videos autoplay muted, and Threads has no closed or auto-generated captions. Make the video prove one claim the post makes, readable with the sound off. (TBPN interview 16-06-2026 official; UC Berkeley 16-03-2026) [NEW]
8. **Choose the format for the proof, not for the algorithm.** Media posts have the higher median engagement rate, but text posts had the highest median views in Buffer's 2025 sample, and format explained about 0.16% of the variation in engagement within the same account. (Buffer data blog 26-02-2026, study) [NEW]
9. **Transform every borrowed asset.** Threads says unoriginal content limits distribution; Instagram extended non-recommendation to repost-heavy photo and carousel accounts on 30-04-2026 (watermarks and credits don't count as edits). Shop photos used as-is are the weak spot. (official; Threads applicability of the 2026 Instagram rule is uncertain) [NEW]
10. **Vietnamese Threads rewards the helpful friend and punishes the hard sell.** Users see it as more authentic and less seeded than Facebook, drama spreads in hours, and Taiwan, the largest Threads market, shows open backlash against undisclosed affiliate links dropped in self-replies. Write plain, warm, specific Vietnamese, answer "xin review" questions, and keep teencode spellings out of ads (Art. 18 khoản 1a, Luật 75/2025). (YouNet 18-09-2025 study; Ivy+Partners 15-09-2025, CafeBiz 11-06-2026 practitioner; Taiwan forum and GitHub 2024–2026 anecdote) [NEW]

---

## 2. Tips by agent role

### 2.1 nghien-cuu · Research: signals to look for

**R1 · Track reply depth, not only the reply count.** [NEW]
- *Why:* The Threads feed system card names, among ranking inputs, "the engagement of descendants (e.g. replies, likes) … within level 2 (i.e. replies to replies)" over the past hour and the past 6 hours, plus predictions of "how likely you are to create a reply" and "to scroll past a post rather than engage with it". Depth is a signal Meta itself lists; likes alone are weak evidence.
- *Apply:* On each public post page, count visible replies that have at least one sub-reply and whether the author joined in. Record `depth = replies with sub-replies ÷ visible replies` and the sample size ("15 replies loaded, logged out"). Rank candidates by views against the account median and by depth before likes. Keep "unknown" when replies don't load.
- *Source:* Meta Transparency Center, Instagram Threads Feed AI system card, updated 07-03-2025. *Evidence:* official (inputs named; weights not published).

**R2 · Rank by views and idea, not by format.** [NEW]
- *Why:* In Buffer's 2025 Threads sample (1.85 million posts, 25,200 profiles), median views were text 411, video 314, image 308, while median engagement rate was video 5.4%, image 4.6%, text 2.9%. Within the same account video earned about 20% more engagements than images, text and images were statistically indistinguishable, and format explained about 0.16% of the variation. Video beat images in only 48% of the profiles that used all three formats.
- *Apply:* Don't drop a text winner because it has no media, and don't favour a video pick for its format. Record the format, but justify each pick by the conversation it started and its views versus the account median.
- *Source:* J. Winternheimer (Buffer data scientist), "Threads: Does Post Format Matter?", 26-02-2026; Buffer, State of Social Media Engagement 2026, 05-03-2026. *Evidence:* study (observational, Buffer users only).

**R3 · Prefer winners whose engagement is visibly Vietnamese.** [NEW]
- *Why:* The system card lists "the engagement of media … by viewer country over the past week" as an input. How it is used is not published, but a post that Vietnamese viewers engage with is the kind of evidence that should travel to Vietnamese feeds; a foreign viral post may not.
- *Apply:* For each pick, note the language of the first loaded replies ("12/15 tiếng Việt"). Flag picks whose engagement is mostly foreign. For a topic tag, open the tag page (if no wall) and check that recent posts on it are Vietnamese.
- *Source:* Meta Threads Feed AI system card, 07-03-2025. *Evidence:* official input; the transfer to Vietnamese feeds is an inference (uncertain).

**R4 · Collect Vietnamese timing evidence and propose evening test windows.** [NEW]
- *Why:* Buffer (2.5 million posts, engagement metric, local time) found weekday 6–11 a.m. strongest and 6–11 p.m. weakest. QSearch tracked 36,465,742 Taiwanese Threads posts in 2025 and found the opposite: weekday evenings 20:00–22:00 peak (Thursday 20:00, Thursday 21:00, Wednesday 20:00 top three), mornings 8–10 and weekends weakest, Sunday lowest. A Vietnamese Gen Z survey (n=206, convenience sample) reported 50% using Threads 18:00–22:00 and 38.3% after 22:00. Buffer's sample is scheduling-tool users, mostly brands posting in office hours, so it is the weaker guide for Vietnamese consumers.
- *Apply:* Convert every winner's timestamp to +07 and log weekday and hour. In section 6 of the sheet propose: Test A 20:00–22:00 Tue–Thu, Test B 11:30–13:00 weekdays, Test C 07:00–09:00, each labelled "giả thuyết cần test", never "giờ vàng".
- *Source:* QSearch via BusinessNext, 25-02-2026; Buffer, 04-02-2026; ZLab, 13-05-2025. *Evidence:* study (Taiwan, Buffer), anecdote (ZLab).

**R5 · Add a "recommendation risk" field to every pick.** [NEW]
- *Why:* Threads named two things that limit distribution: content against the Recommendation Guidelines ("including clickbait") and unoriginal content. The guidelines Threads links to list "clickbait, engagement bait, or which promotes a contest or giveaway", exaggerated health claims, products sold on health claims (the example is a weight-loss supplement) and cosmetic procedures. A winner built on a minigame or a "trắng da sau 7 ngày" claim probably reached its followers, not For You, and the pattern won't carry to our account.
- *Apply:* Field values: none · giveaway/minigame · engagement bait · health or body claim · cosmetic procedure · reposted content. Any value other than "none" goes on the do-not-copy list, and the pick needs a second reason to stay.
- *Source:* @threads, 21-10-2024; Instagram Recommendation Guidelines (help.instagram.com/313829416281232, linked by @threads; wording as quoted by Buffer on Threads); Meta "Personalization" page (undated). *Evidence:* official.

**R6 · Flag unoriginal winners and assets that must be transformed.** [NEW]
- *Why:* Threads says original content gets "the best reach and distribution". On 30-04-2026 Instagram stopped recommending accounts that mainly post photos or carousels they didn't create or materially edit; watermarks, credits and speed changes don't count, and eligibility returns when most content in a rolling 30 days is original. No Threads-specific 2026 announcement was found.
- *Apply:* Mark aggregator accounts and screenshot reposts as weak pattern sources. For our product photos, tell Content and Video which ones are shop images that must be re-composed, cropped and designed into our own card.
- *Source:* @threads, 21-10-2024; The Verge and Engadget, 30-04-2026. *Evidence:* official (Threads 2024); Instagram 2026 rule applies to Threads: uncertain.

**R7 · Record the affiliate mechanics and the audience's reaction to them.** [NEW]
- *Why:* In Taiwan, users call people who seed a viral-looking post and then drop a Shopee link in their own reply "蝦皮分潤蟑螂" (affiliate cockroaches); they block them, filter keywords, and someone built a Chrome extension (May 2026) that hides exactly that pattern. A Taiwanese lawyer warned in Nov 2025 that such posters can be liable as advertisers. Shopee Vietnam's affiliate rules require Shopee's own original link (third-party wrapping or shortening is a violation sign), no bot or fake accounts, truthful content related to the product, and no "bẫy link" on news events. Vietnamese Gen Z press warns readers off shortened links.
- *Apply:* For each winner, log: disclosure present? where the link sits; whether it is the program's own domain or a third-party shortener; and replies such as "lại link aff", "bán hàng à", "quảng cáo trá hình". Count them; they are backlash signals.
- *Source:* github.com/eryet/threads-shopee-filter (21-05-2026), PTT (01-09-2026), Threads posts 2024–2025 (anecdote); Shopee notice reported by Tuổi Trẻ/PLO 05-10-2024 and reposted 28-08-2026 (official program rule); Hoa Học Trò, 24-12-2025 (practitioner). *Evidence:* official + anecdote.

**R8 · Harvest "xin review" and deal-sharing posts as a format and as customer words.** [NEW, extends §1 search terms]
- *Why:* In YouNet Media's H1/2025 social listening of coffee chains, most Threads discussion was user-written text; users spread promotions themselves, "xin review" posts were frequent and drew many suggestions, and Threads was seen as genuine and not yet driven by seeding. That is the conversation our post has to join.
- *Apply:* Add queries: "xin review <loại sản phẩm>", "có nên mua <…>", "<…> có đáng tiền không", "deal <…>", "mấy bà dùng <…> chưa". Keep the questions and objections verbatim but aggregated, with no handles.
- *Source:* YouNet Media via Brands Vietnam, 18-09-2025. *Evidence:* study (one category; transfer to our categories is an inference).

**R9 · Check whether the topic is a Community, and in which language.** [NEW]
- *Why:* Communities launched 02-10-2025 with 100+ Meta-curated topic spaces, a custom like emoji per community and membership shown on the profile (reported as not hideable). Meta is testing ranking that surfaces top community posts within communities and in broader feeds. Communities left beta on 16-06-2026, but "Local Communities" with native-language tags started only in Japan, Korea and Taiwan.
- *Apply:* If a winner's topic is a Community, note it and check that Vietnamese posts are active there. Never recommend an English community tag unless Vietnamese posts populate it; otherwise the post goes into a foreign feed (as the manual already warns for tags).
- *Source:* TechCrunch, 02-10-2025; Meta Newsroom, 16-06-2026. *Evidence:* official.

**R10 · Separate follower-driven reach from recommendation-driven reach.** [NEW]
- *Why:* In Nov 2024 Mosseri rebalanced ranking toward accounts people follow and warned that unconnected reach would drop; since Apr 2025 users can make the chronological Following feed their default. A big account's hit says more about its followers than about the idea.
- *Apply:* Log follower tier (< 5K · 5–50K · 50–500K · > 500K). Prefer a strong outlier from a small account over a routine post from a large one, and say so in the one-line tick reason.
- *Source:* TechCrunch, 21-11-2024; The Verge, 23-04-2025. *Evidence:* official.

**R11 · Close the loop with the owner's Insights.** [NEW]
- *Why:* Threads Insights show views, interactions, follower detail, discovery sources and trends, and per-post link analytics were added in May 2025. These are the only reliable numbers for our own posts.
- *Apply:* Ask the owner for a 24 h and a 48 h screenshot of each post; log views, replies, replies ÷ views, link clicks ÷ views and the discovery source in `creative-tracker.csv`, tagged with the test window used (R4).
- *Source:* Meta Newsroom, 03-2025 (upd. 22-07-2025); SMT, 08-06-2025. *Evidence:* official.

### 2.2 noi-dung · Content and copy

**C1 · Write for second-level replies, and plan the author's follow-ups.** [NEW, extends "honest reply bait"]
- *Why:* Replies-to-replies in the past hour and past 6 hours are named ranking inputs (R1). Buffer associated creator replies with about 42% higher engagement (observational; already in the team files). The easy closing question gets the first reply; the author's question back creates the second level.
- *Apply:* Keep the manual's easy closing question ("Nhà mấy bà là trường hợp số mấy?"). Add three pre-written author follow-ups to the reply plan: ask back why ("Số 2 hả, vì bé hay … đúng không?"), add one sourced fact ("Trang shop ghi: …"), and point to the next reply in the chain. Posting tips: owner online for the first hour, back once before 6 hours. Never more than one follow-up per real reply, and never reply to yourself to fake depth.
- *Source:* Meta Threads Feed AI system card, 07-03-2025; Buffer, 24-02-2026. *Evidence:* official + study.

**C2 · Ban engagement bait and giveaways in their Vietnamese forms.** [NEW list]
- *Why:* Contests and giveaways, engagement bait and clickbait are excluded from recommendations; Mosseri said in Oct 2024 that replies to engagement-bait posts "should not" be elevated.
- *Apply:* Never write: "comment 'có'/'1' để nhận link", "ib để nhận", "thả tim nếu đồng ý", "tag 3 người bạn", "share để nhận quà", "minigame", "comment số may mắn", "repost để được giảm giá", or a vote via reactions. The question must make sense without any reward. Add these strings to the humanizer/compliance pass.
- *Source:* Instagram Recommendation Guidelines (via @threads 21-10-2024 and Buffer); Mosseri via MediaPost/MobileSyrup, 07-10-2024. *Evidence:* official. (The claim in `threads-algorithm-akboost.md` that Meta's bait classifier covers "25+ languages" with OCR could not be verified; assume Vietnamese is covered anyway.)

**C3 · Place the link for clarity, not out of fear.** [CORRECTS `threads-2026-reality.md` and `threads-growth-2026-reality.md`]
- *Why:* Mosseri (Nov 2024): Threads doesn't downrank link posts, "we don't place much value on [link clicks] and people don't like and comment on links much"; (Jun 2025): "We've been working on making sure links are ranked properly. Links have been working much better for more than a month now." Buffer 2025: text posts earned 19% more engagement than link posts (2.79% vs 2.34%). So "links are rewarded / +17% vs text" is unsupported, and so is "links kill reach". Shopee forbids third-party wrapping or shortening of its affiliate links.
- *Apply:* Keep the manual's default (link in reply 1) because it keeps the main post readable and carries the label twice, not because of a penalty. Use only the program's original link; describe where it leads ("link mở trang sản phẩm trên <sàn>"); one link reply per post; never paste our link under someone else's post.
- *Source:* SMT, 08-06-2025; Buffer, 05-03-2026; Shopee notice (Tuổi Trẻ/PLO 05-10-2024). *Evidence:* official + study.

**C4 · Disclose before and during, in plain Vietnamese, and add Meta's label.** [CONFIRMS + NEW tool]
- *Why:* Luật 75/2025 Art. 15a makes influencers "thông báo về việc quảng cáo ngay trước và trong khi thực hiện hoạt động quảng cáo"; Art. 23 requires online ads to carry clear identifying signs (words, symbols, images or sound). The ministry code of conduct (QĐ 423/QĐ-BVHTTDL, from 05-03-2026) asks influencers to say publicly that they advertise or are sponsored. Threads has had a "Mark as paid partnership" option in the composer's three-dot menu since Oct 2023.
- *Apply:* Keep `Quảng cáo · Link tiếp thị liên kết` in line 1–2 and in the link reply, and the video chip from frame 1. Tell the owner to switch on "Mark as paid partnership" if the account shows it. Never rely on "aff", "collab", "#ad" or a bio note alone.
- *Source:* Luật 75/2025/QH15 (thuvienphapluat); QĐ 423/QĐ-BVHTTDL via thuvienphapluat, 11-03-2026; Lindsey Gamble, 30-10-2023; SMT, 16-10-2023. *Evidence:* official.

**C5 · Only recommend what the owner has used or clearly understands, and record the basis.** [NEW]
- *Why:* Art. 15a khoản 3a: an influencer must verify the advertiser, check the product documents, and "trường hợp chưa sử dụng hoặc chưa hiểu rõ về sản phẩm … thì không được giới thiệu". Art. 19: content must be truthful and not mislead about function, quality or effect. Whether a small affiliate account counts as "người có ảnh hưởng" under the consumer-protection law is uncertain; the safe reading is to act as if it does.
- *Apply:* Each content sheet gets a "Cơ sở giới thiệu" line: owner has used it (yes/no) · documents checked (label, công bố/phiếu công bố, store page) · advertiser checked. If the owner has neither used nor checked documents, list it under "Cần owner" before Part B. The "mình đọc kỹ trang shop rồi" voice stays, never implying use.
- *Source:* Luật 75/2025/QH15 Art. 15a, 19; Bộ Tư pháp, 16-10-2025. *Evidence:* official (applicability to small affiliates: uncertain).

**C6 · Keep it plain: light slang yes, teencode spellings no.** [NEW]
- *Why:* Art. 18 khoản 1a (added by Luật 75/2025): Vietnamese words in an ad must "giữ gìn sự trong sáng của tiếng Việt, rõ ràng, dễ hiểu". Vietnamese Gen Z do use Threads slang ("mấy ní", "bảnh", "đàm"), so the line is spelling and clarity, not warmth.
- *Apply:* Allowed: "mấy bà", "xỉu", "real", "chốt đơn", "u là trời". Banned in posts and on-screen text: "ko/k/hok", "j", "z/dzậy", "dc/đc", "bít", "ng", "trc", letter-swaps. Address terms follow the audience: "mấy bà" assumes women; use "ba mẹ", "mấy mẹ" or "mọi người" when dads are in the brief (DataReportal: 51.6% of Threads' adult ad audience in Vietnam is female).
- *Source:* Luật 75/2025/QH15 Art. 18.1a; ZLab, 13-05-2025; DataReportal, Digital 2026 Vietnam. *Evidence:* official (the teencode reading is our interpretation) + study.

**C7 · Regulated products: fit the Nghị định 342 wording, even at 500 characters.** [NEW; CORRECTS House-rule wording]
- *Why:* Nghị định 342/2025/NĐ-CP (from 15-02-2026), Art. 5: every food ad states the product name and the name and address of the responsible organisation; health supplements add the phrase "Thực phẩm bảo vệ sức khỏe" and the warning "Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh" (the House rule has "…là thuốc, không có tác dụng…": update it). Art. 4, cosmetics: name, functions, the notifying organisation's name and address, required warnings, no implication it is a drug, no medical facilities, doctors, pharmacists or medical staff. Art. 6, complementary food for under 24 months: the ad opens with "Sản phẩm này là thức ăn bổ sung và được ăn thêm cùng với sữa mẹ dùng cho trẻ trên 06 tháng tuổi" and carries "Sữa mẹ là thức ăn tốt nhất cho sức khỏe và sự phát triển toàn diện của trẻ nhỏ" (the advertising ban for breast-milk substitutes under 24 months, complementary food under 6 months and bottles/teats still applies). Threads text attachments hold 10,000 characters.
- *Apply:* Put the type phrase and the warning in the same post that makes the claim (usually the main post), and the responsible organisation's name and address there too if it fits. If it doesn't, a text attachment on that post can hold the full mandatory block, but whether that counts as "đầy đủ, rõ ràng, dễ tiếp cận" is uncertain: list it under "Cần owner". Never move mandatory text to a later reply only.
- *Source:* Nghị định 342/2025/NĐ-CP Art. 4–6 (thuvienphapluat, 05-01-2026 and 15-02-2026); Meta Newsroom, 04-09-2025. *Evidence:* official.

**C8 · Pick the format for the proof.** [NEW]
- *Why:* Media posts win on engagement rate, text posts held their own on views, and format explains very little within an account (R2). Meta's feed also tries to keep "a balanced mix of content types" rather than several videos in a row.
- *Apply:* Default to a text post or chain with one designed card from a real, transformed product photo. Use video only when motion is the proof (texture, size in hand, how it opens, a 3-step use). State the reason for the format in field "Format".
- *Source:* Buffer data blog, 26-02-2026; Buffer, 05-03-2026; Meta "Personalization" page. *Evidence:* study + official.

**C9 · One Vietnamese topic tag, chosen from live Vietnamese posts.** [CONFIRMS with an official source]
- *Why:* @threads: "Posts with topics tend to get more views than those without"; the composer offers trending topics and ones you used recently. Help Center: one topic per post, up to 50 characters, spaces allowed, # optional (so a typed #word becomes the tag).
- *Apply:* As in the manual: the composer field, no # in the text. Prefer a tag Research saw on recent Vietnamese posts; never a broad English trending topic for volume.
- *Source:* @threads, 27-05-2025; Instagram Help Center (topic tags), as summarised by PostInstantly. *Evidence:* official.

**C10 · Sound like the helpful friend, not the brand clown.** [NEW]
- *Why:* Vietnamese strategist Duy Vũ (CafeBiz, 06-2026): Threads judges a post by the conversation it creates and "amplifies the context that's already there… enter right and you're loved, wrong and you're in trouble"; pushing a sale into a conversation that is turning negative gets amplified. CafeF argues the "đồng hành" (companion) school suits Vietnamese Threads better than Wendy's-style humour, because humour lands differently by region, age and community. In ZLab's small survey, 40.6% of Gen Z wanted brands to be fun and humorous and 27.2% natural and friendly. Ivy+Partners warns Threads is a crisis incubator ("bóc phốt", anonymous accounts).
- *Apply:* Warm, wry, specific; humour only from the everyday situation, never about a region, a body or a group; answer criticism calmly with a fact or "mình chưa rõ, để mình hỏi shop". No posting into a live controversy about the category.
- *Source:* CafeBiz, 11-06-2026; CafeF, 13-06-2026; ZLab, 13-05-2025; Ivy+Partners (Brands Vietnam / Advertising Vietnam), 15–17-09-2025. *Evidence:* practitioner + anecdote.

**C11 · Turn real objections into a Q&A series; use polls only for real choices.** [NEW examples]
- *Why:* REVU lists the Vietnamese Threads formats that spread: opinion, personal journey, Q&A or survey, "review mách nhỏ", mini lesson, storytelling. Ivy+Partners cites brand posts that asked users to vote on a design going viral. A small Vietnamese seller (Nón Chuông) turned customer questions ("Nên chọn màu nào đi Hội An?") into posts, posted every two days, and had one post near 400,000 views. Polls exist on Threads (since Apr 2025).
- *Apply:* Series name of our own, e.g. "Hỏi thật – đáp thật #1: …", answering one objection Research found, with facts from the brief or store page. Polls: 2–4 balanced options that describe situations ("Bé nhà mấy bà hay … / … / …"), never "vote = buy"; poll results are feedback, not demand proof.
- *Source:* REVU via Brands Vietnam, 15-06-2025; Ivy+Partners, 15-09-2025; Dân trí, 23-09-2025. *Evidence:* practitioner + anecdote.

**C12 · Vary every post; never repeat a link reply.** [NEW]
- *Why:* Unoriginal and repetitive content limits distribution (R5, R6). Japanese practitioners report affiliate posts deleted after pasting the same URL in replies repeatedly; Shopee bans bot or fake-account posting.
- *Apply:* A new post needs a new angle, not new words on the same angle. One link reply per post; don't post several product links in an hour; vary the label wording only within the legal meaning ("Quảng cáo" stays).
- *Source:* @threads, 21-10-2024; note.com practitioner, 11-10-2025 (anecdote); Shopee notice. *Evidence:* official + anecdote.

**C13 · AI-written text: never invent people or events.** [NEW]
- *Why:* Luật AI Art. 11 khoản 3: whoever publishes AI-generated or AI-edited text, audio, images or video that could mislead about the authenticity of an event or a person must say so clearly. Nghị định 142/2026 Art. 18.4b exempts text only proofread, summarised, paraphrased or translated by AI without distorting it.
- *Apply:* No AI-written first-person stories, no invented "chị đồng nghiệp", no made-up customer. Factual copy from the brief needs no AI notice; a fictional scene does, and the House rules already forbid it.
- *Source:* Luật 134/2025/QH15 (Công báo 22-01-2026); Nghị định 142/2026/NĐ-CP (30-04-2026). *Evidence:* official.

### 2.3 bien-kich · Video direction and voiceover

**V1 · Make the video prove one claim the post makes.** [NEW]
- *Why:* Connor Hayes, head of Threads (16-06-2026): Threads is deliberately text-first, a "quiet app"; he could raise time spent with a vertical video tab and won't. Video earns more engagement per account on average, but it won in only 48% of the profiles that tested all formats (V/R2).
- *Apply:* In the production bible, name the one claim the video proves (size in hand, texture, how it opens, a 3-step use) and cut any shot that doesn't serve it. If no claim needs motion, propose an animated photo card instead (0 credits). The 15–30 s range in the manual stays.
- *Source:* TBPN Digest interview with Connor Hayes, 16-06-2026; Buffer data blog, 26-02-2026. *Evidence:* official (executive interview, secondary transcript) + study.

**V2 · Storyboard for sound-off first; the voice is for those who tap.** [NEW basis for an existing rule]
- *Why:* Threads videos autoplay muted inline; Threads supports neither closed captions nor auto-generated captions (only burned-in text). Hayes positions the app against "sound-on vertical video".
- *Apply:* Write every beat as "text on screen / picture" first and voiceover second. Each spoken key line has an on-screen twin. Silent read-through test in the plan: does the story survive with no audio?
- *Source:* UC Berkeley Digital Accessibility, caption support table, updated 16-03-2026; Kapwing 21-04-2025 (as cited in the manual); postfa.st, 09-01-2026; TBPN, 16-06-2026. *Evidence:* institutional + practitioner + official.

**V3 · Frame 1 must say what line 1 of the post says.** [CONFIRMS with an official basis]
- *Why:* Meta predicts the chance a viewer scrolls past instead of engaging; a frame that contradicts or ignores the post's first line invites the scroll. Hayes expects visual hooks to drive initial engagement in the feed (said of ads).
- *Apply:* As in the manual (≥ 100 px hook card + chip at 0.0 s), worded as an echo of line 1, never a different promise.
- *Source:* Meta system card, 07-03-2025; TBPN, 16-06-2026. *Evidence:* official.

**V4 · Keep an AI-use log and label AI voices and people from the first frame.** [NEW]
- *Why:* Luật AI Art. 11.4 and Nghị định 142/2026 Art. 18: AI audio, images or video imitating a real person's appearance or voice, or re-creating real events, need an easily recognisable label, shown before or at the moment of access, not hidden; the party that creates AI content must give the publisher the information needed to label it (Art. 18.6). Meta requires its AI disclosure for photorealistic video and realistic-sounding audio and may penalise missing disclosure. Whether a generic human-sounding TTS voice "imitates a real person" is uncertain; label it to be safe.
- *Apply:* In `edit-package.md` add an "AI-use log": per shot and per voice line, tool, what was generated, realistic person or voice (yes/no), real person imitated (must be "no" without written consent). Label decision: yes/no + reason, chip from 0.0 s. Never clone a real person's voice or face.
- *Source:* Luật 134/2025/QH15; Nghị định 142/2026/NĐ-CP Art. 18; Partnership on AI × Meta case study, 11-2024. *Evidence:* official.

**V5 · Read mandatory lines at the same pace and volume as the rest, and budget the time.** [NEW]
- *Why:* Luật 75/2025 Art. 19.2: mandatory notes, recommendations and warnings must be "đọc đầy đủ, rõ ràng với tốc độ và âm thanh tương đương" to the other content. The supplement warning is 17 tiếng; "Thực phẩm bảo vệ sức khỏe" is 6 more.
- *Apply:* At the manual's ~4.2 tiếng/s, the warning alone needs about 4 s and the type phrase about 1.5 s: count them in the plan-run timing before anything is generated. No fast "disclaimer voice", no laugh or sigh over it (as the manual says), same voice and energy as the line before.
- *Source:* Luật 75/2025/QH15 Art. 19.2; Nghị định 342/2025 Art. 5. *Evidence:* official.

**V6 · Transform shop photos; never re-upload anyone's footage.** [NEW]
- *Why:* Unoriginal content limits Threads distribution; Instagram's 2026 rule says watermarks, credits or minor edits don't make content original (R6).
- *Apply:* Use real product photos as material, not as finished frames: new crop and composition, our card design, real hands or props, motion. Log each photo's source path in the edit package.
- *Source:* @threads, 21-10-2024; The Verge/Engadget, 30-04-2026. *Evidence:* official (Threads applicability of the 2026 rule uncertain).

**V7 · Children: hands, props or illustration; no identifiable child, real or realistic AI.** [NEW legal basis]
- *Why:* Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (from 01-01-2026) Art. 24: publishing a child's private-life information needs the consent of the child (from age 7) and the legal representative; the Children's Law bans publishing it without the consent of a child aged 7+. The AI Law bans using AI to exploit the vulnerabilities of children. Meta avoids recommending some content to teens.
- *Apply:* Default to no child on screen; parent's hands, the product, a flat illustration labelled "minh họa". No realistic AI child presented as a real family's child.
- *Source:* Luật 91/2025/QH15 Art. 24; Luật Trẻ em (VBHN 32/2025); Luật 134/2025 Art. 7; Meta "Personalization" page. *Evidence:* official.

**V8 · No visual claims: no generated before/after, results or medical settings.** [CONFIRMS + legal basis]
- *Why:* Art. 19.1 (truthful, not misleading on effect); Nghị định 342 Art. 4 bans medical facilities, doctors and medical staff in cosmetic ads; exaggerated health claims are excluded from recommendation.
- *Apply:* Show the product as it is, the packaging, the use; never a generated skin, body or baby "after". No white coats, clinics or pharmacist styling.
- *Source:* Luật 75/2025; Nghị định 342/2025 Art. 4; Recommendation Guidelines. *Evidence:* official.

### 2.4 dung · Editing, captions and sound

**E1 · Mandatory warnings no smaller than the other text, in a contrasting colour.** [CORRECTS the "≥ 26 px" disclaimer in `${CLAUDE_PLUGIN_ROOT}/skills/dung/SKILL.md` and the Threads manuals]
- *Why:* Luật 75/2025 Art. 19.2: where an ad requires notes, recommendations or warnings, they must be complete, clear and accessible, "chữ viết có màu tương phản với màu nền và không được nhỏ hơn cỡ chữ trong sản phẩm quảng cáo". With 72 px captions, a 26 px supplement warning is smaller than the other text. Whether the "Quảng cáo" chip counts as such a note is uncertain; the supplement warning certainly does.
- *Apply:* Set the supplement (or cosmetic) warning at the caption size (72 px on Threads) or larger, in a contrasting colour, on screen long enough to read twice. Keep the chip readable at feed size; if in doubt, size it like captions too. Ask counsel to confirm the reading.
- *Source:* Luật 75/2025/QH15 Art. 19.2. *Evidence:* official (interpretation of "cỡ chữ trong sản phẩm quảng cáo" uncertain).

**E2 · Mix mandatory lines at the same loudness as the voice around them.** [NEW]
- *Why:* Art. 19.2 also requires the same speed and sound level as the other content.
- *Apply:* Don't duck, compress or speed the warning line. Music sits at least as far under it as under any other line. QA: measure momentary loudness of the warning segment against the neighbouring lines (`ebur128`, compare M values) and note it in `edit-log.md`.
- *Source:* Luật 75/2025/QH15 Art. 19.2. *Evidence:* official.

**E3 · Captions are burned in, always.** [CONFIRMS with a better source]
- *Why:* Threads supports no closed captions and no auto-generated captions; video autoplays muted.
- *Apply:* As in the manual (72 px, ≤ 36 characters). Never rely on a platform caption toggle; there isn't one.
- *Source:* UC Berkeley Digital Accessibility, 16-03-2026; postfa.st, 09-01-2026. *Evidence:* institutional + practitioner.

**E4 · AI label: on the video from 0.0 s and in the composer, both by hand.** [NEW; CORRECTS the "if the composer has no switch" fallback]
- *Why:* Nghị định 142/2026 Art. 18.3b: the label appears before or at the moment of access; Art. 18.5 allows it on the content, in the caption, on the platform interface or by audio. A Threads Help Center page ("Label AI content on Threads"), as summarised by a third party in Oct 2026, describes an "Add AI label" option in the composer. Re-encoding (ffmpeg/HyperFrames) drops C2PA credentials, so Meta's automatic AI label won't fire on our renders, and Meta has said it cannot detect most third-party video signals.
- *Apply:* When V4 says "label", draw the AI chip from frame 1 and tell the owner in `threads.txt` to switch on "Add AI label" (check the composer; keep the text line "Video có sử dụng AI." as the fallback).
- *Source:* Nghị định 142/2026/NĐ-CP; ScrubPhoto summary of help.instagram.com/407718162047721, 12-10-2026 (secondary); `video-spec-sheet` (C2PA note); Partnership on AI × Meta, 11-2024. *Evidence:* official + practitioner (composer option: verify live).

**E5 · Export inside the Threads API envelope.** [CONFIRMS]
- *Why:* Threads accepts MOV/MP4 with the moov atom first, H.264 or HEVC, progressive, closed GOP, 4:2:0, 23–60 fps, up to 1920 px wide, 9:16 recommended "to avoid cropping or blank space", AAC up to 48 kHz, up to 300 s and 1 GB.
- *Apply:* The manual's export (H.264 High, 1080×1920, 30 fps, AAC 48 kHz, faststart) already fits; keep `-movflags +faststart`. The API lists 128 kbps audio; a higher bitrate is accepted but may be re-encoded.
- *Source:* Threads API overview (media specifications), reviewed 19-10-2026. *Evidence:* official.

**E6 · Silent-first mix: music is the bonus, never the message.** [NEW]
- *Why:* Muted autoplay plus a "quiet app" positioning means most viewers judge the video without sound (V2). The composer offers no music, so the baked-in track is all there is.
- *Apply:* The first 3 s must work muted; no beat drop or lyric carries meaning; keep the bed minimal and low as the manual says. Never use an unlicensed trending track: Threads has no music library to clear it.
- *Source:* TBPN, 16-06-2026; UC Berkeley, 16-03-2026; `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/platform-threads.md` (composer note). *Evidence:* official + institutional.

**E7 · Hand the owner the provenance with the file.** [NEW]
- *Why:* Nghị định 142/2026 Art. 18.6: the creator of AI content gives the publishing party what it needs to label; Art. 23 of the advertising law requires the ad to be identifiable as an ad.
- *Apply:* `threads.txt` and `edit-log.md` carry: AI-use summary (from V4), label decision, music licence line (already required), and which photos came from the store.
- *Source:* Nghị định 142/2026/NĐ-CP; Luật 75/2025/QH15 Art. 23. *Evidence:* official.

---

## 3. Vietnam specifics

### 3.1 Size and who is there (different measures; don't merge them)
| Measure | Value | Source (date) | What it measures |
|---|---|---|---|
| Threads users reachable by ads | 4.65 million (late 2025) | DataReportal, Digital 2026 Vietnam (published 08-11-2025, Oct 2025 data) | Meta ad-tool audience, not MAU |
| Share of adults 18+ | 6.3% | same | ad reach ÷ adults |
| Gender, adult ad audience | 51.6% female · 44.1% male | same | may not sum to 100 |
| Penetration among online consumers | 15% (Q4 2024) → 23% (Q4 2025, "significant growth") | Decision Lab, Connected Consumer | online panel survey (Q2 2024 panel n=1,478) |
| Gen Z share of Threads users | 22% in Q3 2024, +7 vs previous quarter | Meta via Brands Vietnam, 20-01-2025 | metric not fully defined |
| Share of global Threads traffic | Vietnam 7.33%, 4th (Sep 2025) | SimilarWeb via The Viet Media, 24-04-2026 | web traffic, secondary |
| Share of coffee-chain social discussion | Threads 3.32% (H1 2025) | YouNet Media, 18-09-2025 | one category |

Reading: a young, urban, slightly female-leaning audience, growing fast from a small base, far smaller than Facebook (94%) or TikTok (77%) in the same Decision Lab survey. Organic reach is still described as open (Decision Lab CEO: "Threads isn't heavily commercialised yet"), but ads were tested in Vietnam from 2025 and rolled out worldwide from late January 2026, so feeds now carry ads.

### 3.2 When Vietnamese users are on Threads
- No large Vietnamese posting-time dataset was found. Closest evidence: Taiwan (QSearch, 36.5 million posts, 2025) peaks weekday 20:00–22:00; Vietnam (ZLab, n=206, convenience) reports evening and late-night use; Buffer's global sample favours weekday mornings. A Vietnamese tool vendor (TangFollow, 28-08-2026, practitioner with a commercial interest) suggests testing 7:00–9:00, 11:30–13:30 and 19:00–22:00.
- **Test plan (hypothesis):** rotate comparable posts across 20:00–22:00 (Tue–Thu), 11:30–13:00 and 07:00–09:00 for three weeks; compare views and replies at 24 h and 48 h from the owner's Insights; keep the two best windows. Record the result in the tracker so the template learns.

### 3.3 Voice and culture
- **Authentic, unseeded, fast to judge.** YouNet: Threads is seen as a place for genuine reviews, "chưa bị chi phối bởi hoạt động seeding"; users share deals and ask "xin review". Duy Vũ (CafeBiz): Threads in Vietnam is "more authentic than Facebook or Instagram because users share more truthfully, as the platform isn't yet tied to social identity". Ivy+Partners: "bóc phốt" posts and anonymous accounts can turn a crisis around in hours, and screenshots keep it alive after deletion.
- **Formats that travel (practitioner list):** opinion, personal journey, Q&A or survey, "review mách nhỏ", mini lesson, storytelling (REVU, 06-2025); user votes on a design (Ivy+Partners); slices of everyday life every two days (Nón Chuông, Dân trí 09-2025).
- **Brand cases, as reported:** Vinamilk revived a childhood fridge-magnet gift after users asked for it (post with over 13,000 likes, Ivy+Partners 09-2025) and runs two separate Threads accounts measured on conversation depth and reply sentiment, with someone watching daily because "conversation on Threads cools very fast" (CafeBiz 06-2026). Starbucks Vietnam was the most-discussed coffee chain on Threads in H1 2025 (over 15,000 discussions, over 20,000 followers, YouNet). Sunsilk's "Karaoke Hẻm Bóng" wordplay campaign generated over 12,000 Threads posts (Campaign Brief Asia, 21-08-2026, agency-reported). Timo, bTaskee and Prep spread through users telling real use stories (REVU).
- **Language:** Gen Z Threads slang exists ("mấy ní", "bảnh", "đàm", ZLab) and the community voice is casual ("mấy bà", "tui", "hông"), but ads must stay clear Vietnamese (C6). Keep one regional register per run (the manuals' rule); "mấy bà" assumes a female audience.
- **What Gen Z says it wants from brands (small survey):** fun and humorous 40.6% · natural and friendly 27.2% · professional 17.2% · creative 15.0% (ZLab, n=206).

### 3.4 Feature availability in Vietnam (as of the last announcements found)
- **Not announced for Vietnam:** Dear Algo (launched 11-02-2026 in the US, NZ, Australia, UK), Your Algo (16-06-2026: US, Canada, UK, Australia, NZ), Local Communities (Japan, Korea, Taiwan). Don't plan around them; recheck each quarter.
- **Available globally:** topic tags, Communities (Meta-curated, mostly English-named), polls, GIFs, spoiler text, ghost posts (text-only, 24 h, replies go to the inbox), text attachments (10,000 characters), reply approvals, Account Status, Insights with link analytics, "Mark as paid partnership", Threads ads.

### 3.5 Affiliate reality in Vietnam
- A Vietnamese affiliate practitioner sums up Threads as: controversial or funny post, Shopee link in the comment, "reach cao nhưng tỉ lệ chuyển đổi hên xui" (nhatkythuthuat, 03-10-2025, anecdote). Another seller found Shopee's own short-video feed converted where Threads links didn't (anecdote, 08-2025). Treat Threads as a conversation and trust channel first.
- Shopee's affiliate rules (official notice, 2024, reposted 2026): Shopee-generated links only, no wrapping or third-party shorteners, no bot or fake accounts, truthful content related to the product, no exploiting news events; 2026 anti-fraud notice bans link-conversion tools and sharing program-exclusive vouchers in groups. Other programs have their own rules: Research reads them per run.
- Readers distrust shortened and look-alike links after phishing waves (Hoa Học Trò, 24-12-2025), and Taiwan shows organised backlash against undisclosed affiliate self-replies (R7). Clear labels and an honest description of where the link goes are also conversion tools.

---

## 4. Compliance and suppression risks

### 4.1 Platform: what limits reach on Threads
| Risk | What triggers it | Effect | Fix | Source (date) · evidence |
|---|---|---|---|---|
| Not recommended | Clickbait, engagement bait, contests and giveaways; exaggerated health claims; selling on health claims; cosmetic procedures | Can still reach followers, not For You or search recommendations | C2, R5, V8 | Recommendation Guidelines via @threads (21-10-2024); Meta "Personalization" · official |
| Unoriginal content | Reposting others' posts, screenshots, shop images unchanged | Lower distribution on Threads; on Instagram (2026) the whole account stops being recommended | R6, V6 | @threads (21-10-2024); The Verge (30-04-2026) · official |
| Engagement-bait replies | Posts built to trigger replies (rage, "comment X") | Replies "should not" be elevated | C1, C2 | Mosseri (07-10-2024) · official |
| Account-level restriction | Repeated violations | Profile and posts not shown to non-followers in feed recommendations, search, suggested users | Owner checks Settings › Account › Account Status; appeal there | SMT, Engadget (08-05-2025) · official |
| Undisclosed realistic AI | Photorealistic AI video or realistic audio without disclosure | Meta "may apply penalties" | V4, E4 | Partnership on AI × Meta (11-2024) · official |
| Political or civic content | Posting about politics | Personalised recommendation only | Stay off-topic | Meta (07-01-2025) · official |
| Spam patterns | Same link pasted repeatedly, bursts of posts, new account posting heavily | Deletions, restrictions (reported) | C12 | note.com (11-10-2025); giaingo.net (19-04-2025) · anecdote |
| Feed type mix | Several videos in a row from one source | Meta balances content types | C8 | Meta "Personalization" · official |

### 4.2 Vietnamese law that applies to every Threads post and video
| Rule | What it requires | In force | Source |
|---|---|---|---|
| Luật 75/2025/QH15, Art. 2.8 + 15a | Anyone who directly advertises, recommends or endorses online is an "advertisement conveyor": consumer-protection duties, documents on request, legal responsibility for content. Influencers also: verify the advertiser, check product documents, don't introduce products not used or not understood, notify "before and during" | 01-01-2026 | thuvienphapluat; TTXVN 16-06-2025 |
| Art. 18.1a | Vietnamese in ads: clear, understandable, "trong sáng" | 01-01-2026 | same |
| Art. 19 | Truthful, accurate, clear; mandatory notes/warnings complete and accessible, contrasting colour, not smaller than other text, read at the same speed and volume | 01-01-2026 | same |
| Art. 20.4 | Special products need valid circulation documents (e.g. phiếu công bố mỹ phẩm; registered or self-declared food and child-nutrition products) | 01-01-2026 | thuvienphapluat 05-01-2026 |
| Art. 23 | Online ads carry clear identifying signs (words, numbers, symbols, images, sound); not placed next to illegal content; remove within 24 h on request | 01-01-2026 | VCCI; Bộ Tư pháp 16-10-2025 |
| Nghị định 342/2025/NĐ-CP | Special-product list (cosmetics, food, child nutrition, household chemicals, medical devices, medical services, drugs, alcohol…); exact phrases for food, supplements, cosmetics, complementary food; replaces Nghị định 181/2013 and 70/2021 | 15-02-2026 | vanban.chinhphu.vn; thuvienphapluat |
| QĐ 423/QĐ-BVHTTDL | Code of conduct online: influencers publicly notify ads or sponsorship; truthful content consistent with published documents; respect children's data | 05-03-2026 | thuvienphapluat 11-03-2026 |
| Luật 134/2025/QH15 (AI), Art. 11 | Notify AI content that may mislead about events or persons (incl. text); label AI audio, images, video imitating a real person's look or voice or re-creating real events | 01-03-2026 | Công báo 22-01-2026 |
| Nghị định 142/2026/NĐ-CP, Art. 18 | Label clear, before or at access, not hidden; forms: on content, caption, platform UI, audio; exemptions (quality fixes, proofreading/translation); creator informs the publisher | 01-05-2026 | vanban.chinhphu.vn; thuvienphapluat |
| Luật 91/2025/QH15 (personal data), Art. 24 | Publishing private information of a child aged 7+ needs the child's and the legal representative's consent | 01-01-2026 | thuvienphapluat |

### 4.3 Corrections for the House rules and the manuals (phase 2)
1. **TPCN warning wording:** House rule "…không phải là thuốc, không có tác dụng thay thế thuốc chữa bệnh." → Nghị định 342 Art. 5.3b: "Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh". Add the mandatory phrase "Thực phẩm bảo vệ sức khỏe", product name and responsible organisation's name and address.
2. **Disclaimer size:** "≥ 26 px" (04 shared manual, 04 Threads manual) → not smaller than the other text in the video, contrasting colour (E1).
3. **Speed and loudness of mandatory lines:** add the legal parity rule (V5, E2).
4. **Influencer duties:** add "used or clearly understood" and "advertiser verified" to Content's checklist (C5).
5. **Cosmetics:** add Nghị định 342 Art. 4 (no medical staff or facilities; no drug-like framing; mandatory info).
6. **AI:** cite the AI Law and Nghị định 142/2026 by article; add the AI-use log and the "before or at access" timing (V4, E4, E7); the composer's "Add AI label" option exists according to the Help Center (verify live).
7. **Paid partnership:** Threads has "Mark as paid partnership" (since 10-2023); the manuals say "if Threads offers it".
8. **Teencode:** add the Art. 18.1a basis to the voice rules (C6).

---

## 5. Myths to avoid

| Myth | Verdict | Evidence | Source (date) |
|---|---|---|---|
| "A link in the main post gets you shadowbanned." | False as stated | Mosseri: links are not downranked (11-2024) and are now "ranked properly" (06-2025). Link posts do get lower engagement (Buffer 2025). | SMT 08-06-2025; Buffer 05-03-2026 |
| "Links are now rewarded: +17% vs text; put them inline." (in `threads-growth-2026-reality.md`, `threads-2026-reality.md`) | Unsupported | No source for a bonus; Buffer 2025 has text 19% above links. | Buffer 05-03-2026 |
| "The first 30 minutes decide everything; 50 likes in 30 min beats 100 in 24 h." (in `threads-growth-2026-reality.md`) | Unverified | Meta publishes no threshold; its system card uses 1 h and 6 h windows among many inputs. | Meta system card 07-03-2025; Vista Social 24-09-2026 |
| "Replies count 3× likes / DM shares weigh 3–5× likes, Mosseri confirmed." (in `threads-algorithm-akboost.md`) | Unverified for Threads | No Meta source found for any Threads weight. | Vista Social 24-09-2026 |
| "Use many hashtags." / "Any tag kills reach." | Both false | One topic per post; @threads: posts with topics tend to get more views. | @threads 27-05-2025; Help Center |
| "Video always wins on Threads." | False | Higher median engagement rate, but text has the most median views; video beat images in only 48% of profiles; format explains ~0.16% within accounts. | Buffer data blog 26-02-2026 |
| "Threads is text-only; video is pointless." | False | Within the same account video averaged ~20% more engagements than images. | same |
| "Post at Thursday 9 a.m., the best time." | Not for Vietnam by default | Buffer's sample is tool users; Taiwan's 36.5 million posts peak at 20:00–22:00. | Buffer 04-02-2026; QSearch 25-02-2026 |
| "Comment-to-get-link and minigames are how Threads grows." | False | Engagement bait and giveaways are excluded from recommendations. | @threads 21-10-2024; Mosseri 10-2024 |
| "I've been shadowbanned." | Check, don't guess | Account Status shows removals and non-recommendation, with appeals. | SMT 08-05-2025 |
| "Ghost posts are a reach hack for selling." | No evidence | Text-only, archive after 24 h, replies go privately to the author: no durable disclosure, no public conversation. | Engadget 10-2025 |
| "An AI label kills reach." | No evidence | Meta frames labels as transparency; undisclosed realistic AI risks penalties. | Partnership on AI × Meta 11-2024 |
| "Reposting shop photos is fine." | Risky | Unoriginal content limits distribution; Instagram's 2026 rule treats watermarks and credits as insufficient. | @threads 21-10-2024; The Verge 30-04-2026 |
| "Threads has no paid-partnership label." | False | "Mark as paid partnership" since 10-2023. | Lindsey Gamble 30-10-2023 |
| "Dear Algo means users will tune our posts in or out." | Not in Vietnam (yet) | Launched only in the US, NZ, Australia, UK; Your Algo in five English-speaking markets. | Meta 11-02-2026, 16-06-2026 |
| "85% of videos are watched without sound." | Old Facebook figure, not Threads | Widely repeated, Facebook-era; for Threads the relevant facts are muted autoplay and no captions support. | UC Berkeley 16-03-2026 |
| "Threads in Vietnam is huge" / "tiny" | Depends on the measure | 4.65 million ad reach (6.3% of adults) vs 23% of online consumers in a panel survey. | DataReportal 11-2025; Decision Lab Q4 2025 |
| "More posts per day = more reach." | Mixed | Buffer: top performers post more, but per-post reach can fall; Metricool's Threads average was 6.46 posts a week. | Buffer 05-03-2026; Metricool 10-12-2025 |

---

## 6. Sources (with dates)

**Official: Meta, Threads, Instagram**
1. Meta Transparency Center, "Instagram Threads Feed AI system" (system card), updated 07-03-2025. https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/
2. Meta Transparency Center, "Our approach to explaining ranking", undated. https://transparency.meta.com/features/explaining-ranking/
3. Meta, "Personalization at Meta" (feed ranking, Recommendation Guidelines, teen protections, content-type mix), undated, read 19-10-2026. https://www.meta.com/actions/personalization/
4. @threads, "Posts with topics tend to get more views…", 27-05-2025. https://www.threads.com/@threads/post/DKKd8RZA05z
5. @threads, "2 things that can limit your distribution on Threads", 21-10-2024. https://www.threads.com/@threads/post/DBZVkmMxht_
6. Instagram Recommendation Guidelines, help.instagram.com/313829416281232 (linked by @threads; page did not load here; wording via @buffer on Threads and SMT's 31-08-2020 summary of the Facebook version).
7. Meta Transparency Center, "Engagement Bait" (content distribution guidelines, Facebook), undated.
8. Mosseri quotes on links (Nov 2024; Jun 2025) in Social Media Today, 08-06-2025. https://www.socialmediatoday.com/news/meta-says-link-posts-ranked-properly-threads-reach/750126/
9. Mosseri on engagement bait, MediaPost / MobileSyrup, 07-10-2024.
10. Mosseri on ranking toward followed accounts, TechCrunch, 21-11-2024.
11. Following feed as default, The Verge, 23-04-2025.
12. Account Status on Threads: Social Media Today, 08-05-2025; Engadget, 08-05-2025.
13. Meta Newsroom, "Dear Algo", 11-02-2026. https://about.fb.com/news/2026/02/threads-dear-algo/
14. Meta Newsroom, 500 million monthly Threads users, Communities, Your Algo, 16-06-2026 (upd. 17-06-2026). https://about.fb.com/news/2026/06/meta-launching-new-features-500-million-monthly-threads-users/
15. TechCrunch, Threads Communities launch, 02-10-2025.
16. Meta Newsroom, text attachments (10,000 characters), 04-09-2025 (upd. 22-10-2025).
17. Threads API overview, media specifications, reviewed 19-10-2026. https://developers.facebook.com/docs/threads/overview
18. TechCrunch, Threads ads worldwide (4:5 and carousel formats), 21-01-2026.
19. Tinh tế (citing Marketing Interactive), Threads ads tested in Vietnam, 05-05-2025.
20. TBPN Digest, interview with Connor Hayes (head of Threads), 16-06-2026.
21. Meta Transparency Center, "Labeling AI Content" (AI info on Facebook, Instagram, Threads), undated (Oct 2024 data).
22. Partnership on AI, Meta synthetic-media case study, 11-2024.
23. "Label AI content on Threads", help.instagram.com/407718162047721, as summarised by ScrubPhoto, 12-10-2026 (secondary; verify live).
24. Threads "Mark as paid partnership": Social Media Today, 16-10-2023; Lindsey Gamble, 30-10-2023.
25. Instagram originality update for photos and carousels: The Verge, 30-04-2026; Engadget, 30-04-2026.
26. Media tab and photo tags: TechCrunch, 30-01-2025.

**Official: Vietnamese law and platform programs**
27. Luật sửa đổi, bổ sung một số điều của Luật Quảng cáo, số 75/2025/QH15, passed 16-06-2025, in force 01-01-2026. thuvienphapluat.vn; TTXVN, 16-06-2025; Quyết định 1838/QĐ-TTg (implementation plan), 26-08-2025.
28. Nghị định 342/2025/NĐ-CP quy định chi tiết một số điều của Luật Quảng cáo, issued 26-12-2025, in force 15-02-2026. vanban.chinhphu.vn; thuvienphapluat (articles 4–6, 17–19).
29. Quyết định 423/QĐ-BVHTTDL (Bộ Quy tắc ứng xử trên môi trường số), in force 05-03-2026, via thuvienphapluat, 11-03-2026.
30. Luật Trí tuệ nhân tạo, số 134/2025/QH15, passed 10-12-2025, in force 01-03-2026. Công báo số 40, 22-01-2026.
31. Nghị định 142/2026/NĐ-CP quy định chi tiết Luật Trí tuệ nhân tạo, issued 30-04-2026, in force 01-05-2026 (Art. 16–18). vanban.chinhphu.vn; thuvienphapluat.
32. Luật Bảo vệ dữ liệu cá nhân, số 91/2025/QH15, passed 26-06-2025, in force 01-01-2026 (Art. 24, 29).
33. Luật Trẻ em, văn bản hợp nhất 32/VBHN-VPQH, 2025.
34. Bộ Tư pháp (Cục PBGDPL), "Một số quy định mới về hoạt động quảng cáo của KOLs", 16-10-2025; VCCI on Art. 23 (undated).
35. Shopee affiliate link rules: notice reported by Tuổi Trẻ/PLO, 05-10-2024; reposted on voz.vn, 28-08-2026. Shopee anti-fraud policy via Metric / Brands Vietnam, 09-09-2026.

**Studies**
36. Buffer, "The State of Social Media Engagement in 2026" (52M+ posts), 05-03-2026.
37. Buffer, "Best Content Format on Social Platforms in 2026", 19-03-2026.
38. J. Winternheimer (Buffer), "Threads: Does Post Format Matter?" (~1.85M posts, fixed effects), 26-02-2026.
39. Buffer, "The Best Time to Post on Threads in 2026" (2.5M posts), 04-02-2026.
40. Buffer, "Replying to your Threads comments…" (128,000+ posts), 24-02-2026.
41. Metricool, Social Media Study 2026 (39.8M posts, 1.06M accounts), 10-12-2025.
42. QSearch via BusinessNext, Taiwan Threads posting times (36,465,742 posts, 2025), 25-02-2026.
43. DataReportal / Kepios, "Digital 2026: Vietnam", published 08-11-2025.
44. Decision Lab, Connected Consumer Q4 2024 (blog), Q2 2025, Q4 2025; Q2 2024 report PDF; VietNamNet coverage, 02-03-2026.
45. YouNet Media, "Chuyển động thị trường chuỗi Coffee Shop trên MXH H1/2025", via Brands Vietnam, 18-09-2025.
46. UC Berkeley Digital Accessibility, "Video Caption Support for Social Media Platforms", updated 16-03-2026.
47. Meta, "6 xu hướng mạng xã hội cho doanh nghiệp Việt Nam 2025", via Brands Vietnam, 20-01-2025.

**Practitioner**
48. Vista Social, "How the Threads Algorithm Actually Works in 2026", 24-09-2026.
49. REVU Vietnam, Threads creators and formats, via Brands Vietnam, 15-06-2025; REVU blog on the advertising law, 24-11-2025.
50. Ivy+Partners, "Threads: nền tảng chữ viết tái sinh…", Advertising Vietnam 15-09-2025 / Brands Vietnam 17-09-2025.
51. Advertising Vietnam, "Threads Marketing 2026…", 02-06-2026.
52. CafeBiz, Vinamilk on Threads, 11-06-2026; CafeF, "Hai trường phái nhập hộ tịch Threads", 13-06-2026.
53. Campaign Brief Asia, Sunsilk "Karaoke Hẻm Bóng", 21-08-2026.
54. Dân trí, Nón Chuông on Threads, 23-09-2025.
55. postfa.st, Threads video specifications, 09-01-2026; Kapwing, 21-04-2025 (as cited in the 04 manual).
56. Hoa Học Trò, "Link Shopee Affiliate xâm chiếm mạng xã hội", 24-12-2025.
57. MakeInfluence, "Threads as an influencer marketing channel in 2026", 23-08-2026.
58. TangFollow, "Khung giờ đăng Threads", 28-08-2026 (vendor of follower services: low weight).

**Anecdote**
59. ZLab, "Bắt vibe Gen Z khi lướt Threads" (survey n=206 valid, 04–15-05-2025, convenience sample), 13-05-2025.
60. nhatkythuthuat.com, Shopee affiliate experience, 03-10-2025; Ivy Garden (Buy Me a Coffee), Shopee affiliate journey, 30-08-2025.
61. Taiwan backlash: github.com/eryet/threads-shopee-filter (21-05-2026); PTT BaseballXXXX (01-09-2026); @attorney_dango on Threads (05-11-2025); other Threads posts (2024).
62. note.com (くろすけ), Threads post deletions, 11-10-2025; giaingo.net, "Threads bị bóp tương tác", 19-04-2025.

---

## Appendix: where each finding lands in phase 2
| Manual | Findings |
|---|---|
| `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/platform-threads.md` (+ sheet template) | R1 depth field · R2 views over format · R3 reply language · R4 +07 timing log and test windows · R5 recommendation-risk field · R6 originality flag · R7 link and backlash field · R8 "xin review" queries · R9 Communities check · R10 follower tier · R11 Insights loop |
| `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-threads.md` | C1 author follow-ups and 1 h / 6 h duty · C2 banned bait strings · C3 link rationale and original links · C4 paid-partnership toggle · C5 "Cơ sở giới thiệu" · C6 teencode rule · C7 Nghị định 342 wording · C8 format reason · C10 voice · C11 Q&A series · C12 no repeat links · C13 AI text |
| `${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/SKILL.md` (the 03 Threads manual is archived) | V1 one claim · V2 silent-first storyboard · V4 AI-use log · V5 warning timing budget · V6 transformed photos · V7 children · V8 no visual claims |
| `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/platform-threads.md` | E1 warning size · E2 loudness parity · E4 AI chip + composer toggle · E6 silent-first mix · E7 provenance in `threads.txt` |
| House rules (all four agents) | §4.3 items 1–8 |
| `02-content/threads/references/*` | Mark the unverified claims listed in §5 (links bonus, 30-minute rule, signal weights, 25+ languages) |
