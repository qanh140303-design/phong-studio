> **Adapted for phong-studio (2026-12-02)** from the studio's viral research `_nghien-cuu-viral/instagram.md` (2025-2026 sources inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Instagram: what earns reach and sales in 2025–2026 (research for the 4 Instagram agents)

Written 19–20/10/2026 by the Instagram research lead. Template file: product-agnostic, for mother-and-baby, family, health and beauty products sold through a store's affiliate link in Vietnam. Phase 1 only reports findings; section 7 (appendix) says where each one lands in the four Instagram manuals.

**How to read a tip.** Each tip has: **Tip** (what to do) · **Why** (the mechanism) · **Apply** (what this agent does) · **Source** (with date, numbered in §6) · **Evidence**.
- **Evidence levels:** `official` = Instagram/Meta statement, help page, policy, developer doc, or Vietnamese law. `study` = dataset analysis with a stated sample (Buffer, Metricool, Socialinsider…). `practitioner` = agency, vendor or creator guidance without a published dataset. `anecdote` = a single case or our own run.
- **Novelty tags:** `NEW` = not in our current manuals or imported skills. `FIX` = corrects or challenges a line we have now (the file is named). `CONFIRMS` = already in our files; kept only when a newer or stronger source changes how we use it.
- **Caveats that apply everywhere.** Studies are global, mostly brand accounts and correlational. Meta's Reels "creative" figures come from ads and brand-lift research, not organic reach. Mosseri quotes are taken from Social Media Today's transcripts of his videos. Nothing below is Vietnam-specific unless §3 says so. Two official Instagram Help pages (recommendation guidelines, Sound Collection) would not render for automated reading; their wording comes from search-engine extracts and secondary summaries and is marked. The web-search budget ran out near the end of the research, so a few items are marked "chưa xác minh".

---

## 1. Summary: the 10 highest-impact tips

1. **Design for watch time, sends and likes, and judge by rates, not raw views.** Mosseri named watch time, likes and sends as the top three ranking signals; sends weigh a little more for non-followers, likes for followers (22-01-2025). In 09-2026 he added four principles: originality, recency ("matters a lot"), testing small creators on non-followers, and "focus on engagement rates, not total views or likes". The "a send is worth 3–5 likes" multiplier in our `viral-instagram-reels` skill has no Meta source: drop it. [S1, S2] official
2. **Never ship the traits Instagram says make a Reel "less visible":** low resolution, watermarks, muted audio, borders, majority text, and content already posted on Instagram (31-05-2023). Two hit our pipeline: the `video-spec-sheet` ffmpeg preset pads with black bars (a border), and slide-based Reels risk "majority text". [S3] official
3. **Health and beauty posts have their own recommendation ceiling.** Instagram does not recommend content that promotes cosmetic procedures, makes exaggerated health claims, or sells products on health claims (its example: a supplement to help a person lose weight). Sell the use (routine, how-to, texture, who it suits), never the outcome. Vietnamese law points the same way. [S22, L1, L3] official
4. **Originality now covers photos and carousels (30-04-2026).** Accounts that mostly post reels, photos or carousels they didn't create or materially edit stop being recommended to new audiences, judged over a rolling 30 days and shown in Account Status. Watermarks or credits don't count as edits (nor, per Meta's 13-03-2026 rules as reported by our other leads, added borders, inserted captions or speed changes). Adapt ideas; never reuse a competitor's slide design, screenshot or footage; shop photos used as-is are our own weak spot. [S4, S33] official
5. **Build for sound on, caption for the rest, and keep it real.** Instagram's own figure: 80% of Reels are watched with sound on (08-2022). In Meta's ad research, music plus voice-over scored +15 points over no sound, human presence lifted CTR 27%, and a lo-fi, native style counts as a performance element. Mosseri (01-01-2026): creators use "rawness" as proof of authenticity. This fixes "Meta feeds are watched largely muted" (`video-spec-sheet`) for Reels, and "Instagram rewards polish" (03 manual). [S28, S27, S19] official
6. **Land the problem, product and promise by about 8 s.** The average Reel watch time is 8.5 s (Metricool 2026). Our team length stays 15–30 s. Socialinsider's 2026 brand data found 45–60 s Reels had the highest median views and under-30 s Reels less than half, so a longer tutorial cut is worth a Trial Reels test only when the owner asks. [S40, S45] study
7. **Carousels are the save engine and get a second chance.** If a viewer doesn't swipe, Instagram often re-shows the carousel starting on slide 2, so slide 2 must work as a second cover (Mosseri 17-10-2024). Carousels earn 6.9% median engagement per reach against 3.3% for Reels (Buffer 2026) and 9× the saves of single images (Metricool 2026). [S8, S41, S40] official + study
8. **Link path: native Shopee tags first where eligible, then an honest keyword.** Since 01-07-2026, Vietnamese creators can link Shopee Affiliate to an Instagram professional account and tag Shopee products in Reels and Feed posts (shopping icon, label "đủ điều kiện nhận hoa hồng"). The feature is rolling out gradually to eligible professional accounts. Clickable links in posts and Reels are now a paid Meta One allowance (since 15-09-2026). Otherwise, "comment a keyword" is fine only when it names a real deliverable: Instagram won't recommend posts that ask for a specific word just to hack reach (05-06-2024). Reply fast: 70% of a post's views come in its first 3 days. [V9, V16, S32, S6, S40] official
9. **Music on a commercial post needs commercial rights.** Instagram's licensed music library is for personal, non-commercial use; certain business accounts and post types can't use it; Meta Sound Collection is royalty-free and cleared for commercial use; boosted Reels can't use licensed music. Keep our baked-in licensed track; for in-app audio, Sound Collection first. [S30] official (via secondary summary)
10. **Vietnamese law in 2026 is concrete and fined.** Luật 75/2025 (from 01-01-2026): a clear ad sign before and during; truthful claims; an influencer who hasn't used or doesn't understand a product must not recommend it; mandatory warnings in contrasting text no smaller than the other text and read at the same pace and volume. Fines up to 100 million VND for individuals (Nghị định 87/2026, from 15-05-2026). AI content imitating real people or voices needs a recognisable label before or when viewed (Luật AI 134/2025; Nghị định 142/2026). Affiliates must verify identity, share honest links and post no fake reviews (Luật Thương mại điện tử 2025, from 01-07-2026). [L1, L3, L4, L5, L14] official

---

## 2. Tips by agent role

### 2.1 nghien-cuu · Research: signals to look for

**R1 · Score competitors on the signals Instagram ranks** `NEW`
- **Tip:** For each pick record views, likes, comments and shares (when shown), then likes ÷ views and shares ÷ views, plus the post's age in days at capture. Flag big-view, low-share posts as "reach without sends".
- **Why:** Ranking leans on watch time, likes per reach and sends per reach; Mosseri tells creators to judge by engagement rate, not totals. Public shares are not private sends, but they are the best public proxy.
- **Apply:** Compare posts at a similar age: 70% of lifetime views arrive in the first 3 days, so a 1-day-old post isn't comparable with a 30-day-old one.
- **Source:** [S1] 22-01-2025 · [S2] 24-09-2026 · [S40] 16-06-2026. **Evidence:** official (signals), study (3-day curve).

**R2 · Check winners for the "less visible" traits** `NEW`
- **Tip:** Note per Reel: another app's watermark, black bars or borders, mostly text on screen, low resolution, no audio, re-upload of a known video.
- **Why:** Instagram says it makes such Reels less visible. A winner that has them likely got its reach from followers, ads or another surface, so the pattern may not transfer, and copying the trait hurts us.
- **Apply:** One "trait check" line per pick. Don't suggest a tick whose reach depends on a trait we can't or mustn't copy.
- **Source:** [S3] 31-05-2023 · [S12] 11-11-2024. **Evidence:** official.

**R3 · Confirm the pick is the original** `CONFIRMS`, extended
- **Tip:** Check that the account is the first poster (earliest date, same handle on TikTok, or a credit); mark aggregator and repost accounts.
- **Why:** Since 30-04-2026, accounts that mostly post others' reels, photos or carousels lose recommendations; Meta says 75% of US recommendations now come from original posts. Meta's 13-03-2026 originality rules (reported by our Facebook and Threads leads, not re-checked here) also push down re-uploads and low-value edits such as added borders, inserted captions and speed changes.
- **Apply:** "Original / re-up / unknown" field. Content receives the idea, never the design, screenshot or footage. Flag when the only photos are the shop's: used as-is, they are our own originality weak spot.
- **Source:** [S4] 30-04-2026 · [S33] 13-03-2026. **Evidence:** official.

**R4 · Tag recommendation risk from health claims** `NEW`
- **Tip:** For health, supplement, baby-care and beauty winners, note when the hook rests on a health outcome ("hết…", "giảm cân", "trị…", "tăng chiều cao"), a cosmetic procedure, or a doctor or white coat.
- **Why:** Instagram's recommendation guidelines exclude cosmetic-procedure promotion, exaggerated health claims and selling on health claims; Facebook's version adds weight-loss products and regulated products such as pharmaceuticals. A competitor's reach on such a post may come from followers or ads, and copying the claim risks non-recommendation and Vietnamese fines.
- **Apply:** A "rủi ro đề xuất" note (none / low / high). High-risk picks need a reframed angle before the tick.
- **Source:** [S22] checked 19-10-2026 · [L1] · [L3]. **Evidence:** official (Instagram page text via search extract; Facebook page read directly).

**R5 · Record length band and payoff second** `NEW`
- **Tip:** Length band (<15, 15–30, 30–45, 45–60, 60–90 s) and the second the product or answer first appears.
- **Why:** Average watch time is 8.5 s; where winners pay off tells Content and the Director how early the product must show.
- **Apply:** Add "length band · payoff at X s" to format details.
- **Source:** [S40] 16-06-2026 · [S45] 14-07-2026. **Evidence:** study.

**R6 · Quote slide 1 and slide 2 of carousels** `NEW`
- **Tip:** Copy slides 1 and 2 verbatim and say whether slide 2 stands alone; note the slide count and the last-slide CTA.
- **Why:** Unswiped carousels are often re-shown from slide 2.
- **Source:** [S8] 17-10-2024. **Evidence:** official.

**R7 · Collect search language, not just hashtags** `FIX` (01 manual, hashtag line)
- **Tip:** Record the Vietnamese phrases in winners' first caption line, on-screen text, account name and bio, plus up to 5 hashtags.
- **Why:** Instagram search matches the typed text against usernames, bios, captions, hashtags and places, and tells creators to put keywords in the caption, not the comments. The 5-hashtag cap was announced by Instagram on 18-12-2025. Hashtag effects are small and contested: Metricool found posts with at least one hashtag got 31.7% fewer views; Fanpage Karma found exactly 5 tags gave the best reach and 1–3 slightly worse than none. Both are correlational. Public posts from professional accounts can appear in Google since 10-07-2025.
- **Apply:** A short "từ khóa tìm kiếm" list (3–5 phrases, where seen). Hashtags are labels, not reach levers.
- **Source:** [S23] 08-2021 · [S5] 18-12-2025 · [S40] · [S46] 2025-09, updated after the cap · [S24] 07-2025. **Evidence:** official + study.

**R8 · Classify the audio's rights, not just its name** `NEW`
- **Tip:** Licensed song from the library · Meta Sound Collection · voice-only original audio · another creator's original audio.
- **Why:** The licensed library is for personal, non-commercial use; a commercial or boosted post can't rely on it. A winner carried by a chart song is not safely copyable by an affiliate post.
- **Source:** [S30]. **Evidence:** official (via secondary summary).

**R9 · Record the conversion path and whether it works** `NEW`
- **Tip:** Shopee product tag in the post (shopping icon) · comment keyword (what's promised, are replies visible such as "check inbox") · bio · Story highlight.
- **Why:** Instagram treats keyword CTAs as legitimate only when a real lead or conversion follows; native Shopee tags exist in Vietnam since 01-07-2026.
- **Source:** [S6] 05-06-2024 · [V9] 01-07-2026. **Evidence:** official.

**R10 · Note Collabs and child-centred accounts** `NEW`
- **Tip:** Mark Collab posts (two or more handles) and the partner; mark adult-run accounts built around a real child.
- **Why:** Collab posts show to both audiences (Emplifi measured 3.4× engagement for extra-small brands, 2.7× for small). Since 07-2025 Meta puts child-featuring adult-run accounts on strict message settings and limits their discovery by suspicious adults; our House rule bans identifiable real children anyway.
- **Source:** [S47] 03-2025 · [S21] 07-2025. **Evidence:** study + official.

**R11 · Log the new Insights fields when the owner shares results** `NEW`
- **Tip:** Skip rate (share of viewers who scroll past in the first 3 s), share rate and views over time are now in post Insights (04-2026). Trial Reels, collabs and boosted posts aren't in that view.
- **Apply:** Note them in the tracker's notes when the owner provides them; never estimate them.
- **Source:** [S17] 26-04-2026. **Evidence:** official (via SMT).

### 2.2 noi-dung · Content: hooks, captions, scripts, carousels

**C1 · Pick the format by its job** `CONFIRMS` with 2026 data
- **Tip:** Reel = reach beyond followers; carousel = saves and follower engagement; Story = conversion; single image only when one picture is the proof.
- **Why:** Reels reached 2.25× single images and 1.36× carousels (Buffer, 2022–24 posts); carousels led engagement per reach (6.9% vs 3.3% for Reels, Buffer 2026) and saves at every account size (Socialinsider 2026); Reels led comments. Single-image reach fell 22% year on year (Metricool). Instagram carousels drew 4.7× the views of TikTok carousels.
- **Source:** [S41] 19-03-2026 · [S44] 20-02-2026 · [S40] 16-06-2026. **Evidence:** study.

**C2 · Hook one recognisable person with one problem** `CONFIRMS`
- **Tip:** Open on the viewer's situation in her own words ("Mẹ nào sắp đi sinh…", "3 thứ mình ước biết trước khi mua…"), not the product name. Test: could she name the friend she would send it to?
- **Why:** Sends come from "I know who needs this"; Instagram can only route a Reel whose topic is legible; Meta lists "a hook in the first few seconds" as a performance element.
- **Source:** [S1] · [S26] 04-11-2024 · our `viral-instagram-reels` sends playbook. **Evidence:** official + practitioner.

**C3 · Make slide 2 a second cover** `NEW`
- **Tip:** Slide 1 = hook of ≤ 7 words; slide 2 = a hook that works for someone who never saw slide 1 (the most useful item, "Lỗi số 1: …"); one idea per slide; last slide = CTA and label. Keep ≤ 10 slides if a scheduler will publish (API cap), up to 20 in the app.
- **Why:** Second-chance re-show from slide 2. The "8–10 slides is best" belief rests on 2020 data; treat slide count as a test variable.
- **Source:** [S8] 17-10-2024 · [S31] reviewed 10-2026 · [S50] 2020. **Evidence:** official; slide count study (old).

**C4 · Build save and send containers; never ask for likes** `CONFIRMS` with data
- **Tip:** Give the reference a name people repeat ("Checklist túi đi sinh 12 món"), put the reusable part on its own slides, add one honest save line and one named-person send line.
- **Why:** Explore predicts likes, saves and shares. Metricool associated save requests with 92% more saves and like requests with 4.9% fewer likes (correlational).
- **Source:** [S3] 31-05-2023 · [S40] (via `social-instagram/reference/launch.md`). **Evidence:** official + study.

**C5 · Write the caption for search** `CONFIRMS`, sharpened
- **Tip:** Line 1 = the plain Vietnamese phrase a buyer would type (product type + need), then the label. Keywords stay in the caption, not a comment. Up to 5 hashtags, as labels. Suggest a niche keyword for the account name or bio once ("Cần owner").
- **Why:** Search matches usernames, bios, captions, hashtags and places; professional public posts can surface in Google.
- **Source:** [S23] · [S24] · [S5]. **Evidence:** official.

**C6 · Stay recommendable in health and beauty** `NEW`
- **Tip:** Sell the use: routine, how-to, texture, what's in the box, who it suits, how to choose, what to avoid. No weight-loss, "trị", "hết", "chữa", height-gain numbers, procedure imagery, doctors or white coats.
- **Why:** Instagram excludes health-claim selling from recommendations. In Vietnam, presenters were fined in 2025 for a "personal experience" line promising 3–5 cm of height from a milk; regulators still called it misleading.
- **Source:** [S22] · [L1] Điều 19 · [L12] 07-2025. **Evidence:** official.

**C7 · Comment keyword = a named deliverable plus another way in** `FIX` (02 manual §3 Link, §4 Honest engagement)
- **Tip:** "Comment 'SIZE' mình gửi link + bảng size nha · hoặc link ở bio". Never ask for a word just to raise comments; never stack it with "tag bạn".
- **Why:** Instagram (05-06-2024): content that "explicitly asks for engagement… asking people to comment with a specific word" may not be recommended, but "earnestly engaging… to generate leads, or drive conversions is not considered to be engagement bait". "Link in bio" doesn't hurt reach (Mosseri 23-07-2025). If DMs are ever automated, Meta allows one private reply per commenter within 7 days of the comment, and follow-ups only within 24 h of the person's reply, so the first DM must carry the link, label and partner line.
- **Source:** [S6] · [S11] · [S7]. **Evidence:** official.

**C8 · Use Shopee product tags when the account is eligible** `NEW`
- **Tip:** If the store link is a Shopee Affiliate link and the owner's professional account has linked Shopee Affiliate, plan product tags on the Reel or Feed post; the keyword DM becomes the backup.
- **Why:** Native tagging in Vietnam since 01-07-2026; shows a shopping icon and "đủ điều kiện nhận hoa hồng". Meta is rolling it out gradually to eligible professional accounts; no official threshold is published (creator reports mention accounts of ~1,000 followers: anecdote). Shopee said up to 30 products can be tagged in one Reel (secondary). Clickable links in posts and Reels, by contrast, became a paid Meta One allowance on 15-09-2026 (Advanced 4 posts + 4 Reels a month, Expert 8 + 8, Max 12 + 12; free allowance unclear); whether product tags count against it is unknown. Our text label stays (Luật 75).
- **Source:** [V9] 01-07-2026 · [V16] 01-07-2026 · [S32] 12-10-2026. **Evidence:** official (Shopee/Meta announcement via press; Meta help text via quotation).

**C9 · Script for sound on, but never "majority text"** `NEW`
- **Tip:** Put the meaning in the voice; on-screen text is 3–7-word punctuation, not a transcript. A Reel made from carousel slides needs hands, product or motion for most of its runtime.
- **Why:** 80% of Reels are watched with sound on; Instagram makes majority-text Reels less visible.
- **Source:** [S28] 08-2022 · [S3] 31-05-2023. **Evidence:** official.

**C10 · Payoff by about 8 s inside 15–30 s** `NEW`
- **Tip:** Problem, product and promise in the first ~8 s; the rest earns the save and the send.
- **Why:** Average Reel watch time 8.5 s (doubled year on year). Longer brand Reels earned more median views in Socialinsider's data, but our default stays 15–30 s; propose a longer tutorial cut only if the owner asks.
- **Source:** [S40] · [S45]. **Evidence:** study (correlational).

**C11 · Stories convert; they don't spread** `NEW`
- **Tip:** 3–4 frames: context and label → proof or demo → poll or question sticker → link sticker. Ask for a reply.
- **Why:** Stories rank on likely taps, likes and replies and are built for existing followers; Feed reaches far more people; re-sharing your own post to Stories doesn't meaningfully change its reach (Mosseri 06-04-2026). Story replies grew 88% year on year (Metricool).
- **Source:** [S9] 28-01-2025 · [S10] 06-04-2026 · [S40]. **Evidence:** official + study.

**C12 · One answerable question; reply early** `NEW`
- **Tip:** End with a question a mom can answer in a word ("Bé nhà mình mấy tháng rồi?"), not "bạn nghĩ sao?".
- **Why:** Posts with a question drew 36.7% more comments, comment-focused CTAs 202.8% more (Metricool, correlational); creator replies associated with ~21% higher engagement (Buffer).
- **Source:** [S40] · [S48] 01-2026. **Evidence:** study.

**C13 · The Paid partnership label costs no reach** `CONFIRMS`
- **Tip:** Recommend it whenever eligible and the shop approves; the text label stays.
- **Why:** Mosseri: "We don't downrank posts that you mark as sponsored."
- **Source:** [S12] 11-11-2024. **Evidence:** official.

**C14 · Collab with a real person when the owner can** `NEW` (owner decision)
- **Tip:** Suggest a Collab invite to a real mom creator or the shop for the strongest post; both must accept; disclose the relationship.
- **Source:** [S47] 03-2025. **Evidence:** study.

### 2.3 bien-kich · Video Director: direction and voiceover

**V1 · Hands or a face in motion in the first second** `CONFIRMS` with data
- **Why:** Human presence (face, person, child) lifted CTR 27% across 1.2M Reels ads; a hook in the first seconds is one of Meta's performance elements. For us: adult hands or face only; no real child; an AI person is labelled and never a customer.
- **Source:** [S27] ~2024 · [S26] 04-11-2024. **Evidence:** official (ads research).

**V2 · Native and lived-in beats glossy** `FIX` (03 manual, "Instagram rewards polish over quantity")
- **Tip:** Real-home settings (living room, kitchen, bathroom, nursery corner), phone-like framing, natural light. One hero shot can be polished; the whole film shouldn't look like a TV ad.
- **Why:** Meta's Reels playbook: "ideas are more important than perfect execution"; lo-fi/UGC tone is a performance element; 84% of young consumers like imperfect brand content (Meta-cited). Mosseri: raw content as proof of authenticity; Instagram plans to verify authentic content. In Vietnam, TikTok's 02-2026 study reported 95% of consumers more likely to buy after authentic content (vendor research).
- **Source:** [S27] · [S19] 01-01-2026 · [V13] 02-2026. **Evidence:** official + practitioner.

**V3 · Storyboard out the less-visible traits** `NEW`
- **Tip:** Never put a 4:5 or 1:1 photo on bars as the main frame: reframe with crops, push-ins and full-frame layouts (whether blurred-fill bars count as "borders" is unknown, so avoid them too). No text-only scenes except the CTA card. No generator or app watermark. Upscale 720p AI clips. Never silent.
- **Source:** [S3] 31-05-2023. **Evidence:** official.

**V4 · Payoff by about 8 s, a mid re-hook, a clean loop** `CONFIRMS` with data
- **Why:** Average watch 8.5 s; total watch time counts replays; Reels ranking predicts watching to the end, resharing, liking and visiting the audio page.
- **Source:** [S40] · [S3]. **Evidence:** study + official.

**V5 · Plan two sound layers and one audio signature** `NEW`
- **Tip:** Warm human voice-over plus music, and one short signature sound at the reveal or CTA that the account reuses.
- **Why:** Music plus voice-over scored +15 points positive response over no sound; Reels with audio brand cues +22 points (Meta-commissioned, 2022). 80% sound-on.
- **Source:** [S27] · [S28]. **Evidence:** official (brand-lift research, older).

**V6 · AI footage plays a supporting role, labelled** `FIX`/`NEW`
- **Tip:** Use AI for scenes and B-roll, never as a customer or testimony. Realistic AI people, scenes or voices: Meta "AI info" on, plus a visible Vietnamese label on the video or in the caption before or as the viewer meets it.
- **Why:** Meta requires disclosure for photorealistic video and realistic-sounding audio and "may apply penalties" (06-02-2024). Luật AI Điều 11 khoản 4: content imitating a real person's appearance or voice must carry an easily recognisable label; Nghị định 142/2026 Điều 18: clear, before or at the time of access, not hidden; on the content, in the caption, in the platform UI or by audio. The person who publishes is responsible. Labelled synthetic content drew lower engagement in experiments, and Vietnamese Gen Z found too-human AI uncomfortable.
- **Source:** [S20] · [L4] · [L5] · [S49] 03-2026 · [V12] 09-2026. **Evidence:** official + study.

**V7 · A spoken partner line early, if the script allows** `NEW` (strongest practice, not required)
- **Tip:** After the 0–2 s hook, a short spoken line ("Mình là người giới thiệu, có link tiếp thị liên kết nha"), plus the chip from 0.0 s.
- **Why:** Luật 75 Điều 15a khoản 3b: announce the advertising "ngay trước và trong khi"; Điều 23 allows the sign as text, symbol, image or sound. The chip already covers sight; the spoken line covers the 80% who listen.
- **Source:** [L1]. **Evidence:** official.

**V8 · Mandatory lines at normal pace and volume** `NEW`
- **Tip:** Time the TPCN disclaimer (or the infant-food sentences) as its own beat at normal speaking pace, never sped up or ducked.
- **Why:** Luật 75 Điều 19 khoản 2: warnings must be "đọc đầy đủ, rõ ràng với tốc độ và âm thanh tương đương" the rest; text in contrasting colour, "không được nhỏ hơn cỡ chữ" of the ad.
- **Source:** [L1] · [L2] · [L8]. **Evidence:** official.

### 2.4 dung · Edit Video: editing, captions and sound

**E1 · Fill the frame: no letterbox or pillarbox** `FIX` (`video-spec-sheet` ffmpeg presets)
- **Tip:** Scale-to-fill and crop or reframe; never `pad=…:color=black` for Instagram. QA: `cropdetect` finds no bars.
- **Why:** Borders make a Reel less visible.
- **Source:** [S3]. **Evidence:** official.

**E2 · Never a muted or near-silent Reel** `CONFIRMS`
- **Why:** Muted Reels are less visible; our `-khong-nhac` file keeps voice, SFX and room tone, which is right.
- **Source:** [S3]. **Evidence:** official.

**E3 · Text as punctuation, not wallpaper** `NEW`
- **Tip:** Text-only frames only for the CTA card; captions stay ≤ 2 lines.
- **Source:** [S3]. **Evidence:** official.

**E4 · Mandatory warnings: size, contrast, pace** `NEW` / `FIX` (03 and 04 top-band disclaimer)
- **Tip:** The TPCN disclaimer or infant-food sentences get their own beat inside the load-bearing box, in contrasting colour, no smaller than the captions (64 px), read at normal VO pace and level. Not as small text in the top band.
- **Why:** Luật 75 Điều 19 khoản 2 (above); fines 10–20 million VND for incomplete or unreadable warnings (Nghị định 87/2026 Điều 53, per the full-text reading). "Not smaller than the text in the ad" is read conservatively here as "not smaller than our captions".
- **Source:** [L1] · [L3]. **Evidence:** official (interpretation marked).

**E5 · The chip before and during** `CONFIRMS` with a legal basis
- **Why:** Chip from frame 1 to the end meets "ngay trước và trong khi" (Luật 75 Điều 15a) and the clear-sign rule for online ads (Điều 23 khoản 2).
- **Source:** [L1]. **Evidence:** official.

**E6 · AI label visible, because metadata won't survive** `CONFIRMS` + `NEW`
- **Tip:** When realistic AI is used: label on frame 1 (top band) and in the caption, plus the Meta toggle.
- **Why:** Re-encoding strips C2PA metadata (our spec sheet), so Meta's auto-label won't fire. Luật AI Điều 7 khoản 5 bans deliberately erasing mandatory marks; whether routine re-encoding counts is unclear (chưa xác minh), so keep the visible label and log the tool used.
- **Source:** [S20] · [L4] · [L5]. **Evidence:** official.

**E7 · In-app audio advice: Sound Collection first** `FIX` (04 `instagram.txt` audio tip; 02 posting tips and video brief)
- **Tip:** In `instagram.txt`: to add in-app audio, pick from Meta Sound Collection or keep the voice; a trending licensed song is the owner's risk on a commercial post and impossible if the post will be boosted.
- **Why:** Licensed library = personal, non-commercial; Sound Collection = royalty-free, commercial use allowed; boosted Reels can't use licensed music.
- **Source:** [S30]. **Evidence:** official (via secondary summary).

**E8 · Resolution and loop** `CONFIRMS`
- **Why:** Low-resolution Reels are less visible (upscale AI clips before the final encode); replays count in total watch time (end frame loops into frame 1).
- **Source:** [S3]. **Evidence:** official.

**E9 · Carousel exports** `NEW`
- **Tip:** 1080×1350; ≤ 10 slides if a scheduler or API publishes them; a carousel with music can appear in the Reels tab (Mosseri), so suggest a Sound Collection track for carousels too.
- **Source:** [S8] 17-10-2024 · [S31]. **Evidence:** official.

**E10 · Don't pass files through Edits for a boost** `NEW`
- **Why:** Mosseri (08-2025): Edits gives "a little bit" of reach "for now", but "do not just use Edits to try to pass through content [because] we can check for that." Publishing from Edits is fine; a pass-through is not a tactic.
- **Source:** [S13] 10-08-2025. **Evidence:** official.

---

## 3. Vietnam specifics

### 3.1 Audience and market
- **Size:** Instagram ad reach 11.7 million in Vietnam in late 2025 (13.6% of internet users), 56.7% of the adult ad audience female, +13.1% from 10-2024 to 10-2025. Facebook 79.0M, TikTok 76.1M (18+), YouTube 62.1M; Zalo reports 78.3M monthly users. Ad reach isn't active users. [V1] DataReportal, published 08-11-2025 · study
- **Age:** NapoleonCat 09-2026 estimates about 13.3–13.6M users (the page contradicts itself), 18–24 = 45.1%, 25–34 = 42.9%, women 56.7%. [V2] study (estimates)
- **Use:** In Decision Lab's online panel, 44% use Instagram (Q3 2025), far behind Facebook (94%), Zalo and YouTube (91%), TikTok (74%). [V3] study
- **Role in buying:** Instagram is for browsing and inspiration; buying happens on Shopee (83% use) and TikTok Shop (58%) (Decision Lab Q4 2025). No 2025–2026 survey measures Instagram's share of social commerce in Vietnam. [V3] study
- **Mothers:** Cimigo (1,500 mothers aged 25–44, four cities, 09-2025): over 70% buy baby categories online; 63% of Hanoi mothers bought on a KOL recommendation; communities are on Facebook and TikTok; "authenticity, user reviews, and visible safety certifications are more persuasive than traditional advertising". The Parentinc Digital Mom Survey 2025 (sample not stated): 77% persuaded by customer testimonials, 68% trust online reviews, 38% expert reviews. No Vietnam survey on mothers' Instagram use was found: Instagram reaches the young urban mom, not the mom-group core. [V4, V5] study
- **Trust after the 2025 scandals:** 77.1% of young respondents had seen KOLs promote misleading information and 58.9% "immediately lose trust and unfollow" (KLIC/VECOM, 400 respondents, 06-2026). The 2025 fake-milk cases included influencers claiming they had given the milk to their own children. [V6, V7] study + news
- **AI attitudes:** In a Da Nang experiment (400 Gen Z, 2025), disclosing AI use raised trust and authenticity strongly predicted purchase intent; a 2026 survey (302 Gen Z) found too-human AI made viewers uncomfortable. No national survey found. [V11, V12] study (small samples)
- **Affiliate economy:** affiliate made up 15–20% of Vietnam's e-commerce GMV in 2025 and 30–35% on Shopee and TikTok Shop (ACCESSTRADE, 06-2026). Beauty was the largest e-commerce category in 2025; kids' fashion grew about 80% and health about 47% (Metric, date of article chưa xác minh). [V8, V10] study/practitioner
- **Native Shopee affiliate on Instagram (01-07-2026):** link Shopee Affiliate to an Instagram professional account, tag several products in a Reel or Feed post, shopping icon plus "đủ điều kiện nhận hoa hồng"; Affiliate Ads (sellers boosting creators' affiliate posts as labelled ads, with consent) in testing. [V9] official (press)

### 3.2 When to post (+07)
- No Vietnam-specific Instagram timing data was found. Vietnam's digital-entertainment peak is 19:00–23:00 (Appota × SOI, 06-2025, not Instagram-specific). Buffer's global data (9.6M posts, normalised to local time): evenings 18:00–23:00 strongest, Wednesday and Thursday best, Friday and Saturday weakest, Thursday 9:00 the one strong morning. [V14, S42] study
- **Working test windows:** Wed/Thu 19:00–22:00, Wed 11:30–13:00, Thu 8:00–9:00, Sun 20:00–22:00. Mark them "khung thử, chưa kiểm chứng cho VN"; Trial Reels can be scheduled to these windows (04-2026). Recency matters, so publish when the owner can reply during the next hours. [S2, S16] official + study

### 3.3 Language and accounts
- Vietnamese in ads must be clear and keep the language clean (Luật 75 Điều 18 khoản 1a): no teencode or heavy English in mandatory lines. Parenting communities do use casual slang ("bỉm sữa", "ko", "dc"): fine in light caption lines, never in the label or warnings. [L1, V15] official + study
- Social accounts in Vietnam must be verified with a Vietnamese mobile number; commercial livestream accounts need a personal ID (Nghị định 147/2024, from 25-12-2024). [L10] official
- An earlier run swapped an English hashtag for a Vietnamese one; no Vietnam study compares them. [anecdote]

### 3.4 Law that shapes Instagram content (summary; detail in §4)

| Rule | What it requires | Fine (individual) |
|---|---|---|
| Luật 75/2025/QH15, from 01-01-2026: Điều 2 khoản 8, 15a | Affiliates are "người chuyển tải sản phẩm quảng cáo". Influencers must verify the advertiser, check product documents, not recommend what they haven't used or don't understand, and announce the ad "ngay trước và trong khi" | 40–100 million VND (Nghị định 87/2026 Điều 51) |
| Luật 75: Điều 19 khoản 2 | Warnings in contrasting text no smaller than the ad's text, read at the same pace and volume | 10–20 million (Điều 53) |
| Luật 75: Điều 23 khoản 2 | Online ads need a clear identifying sign (digits, words, symbol, image or sound). The exact word "Quảng cáo" isn't mandated; it stays our standard | 30–40 million (Điều 56) |
| Luật 75: Điều 20 khoản 4 | Cosmetics need a "phiếu công bố"; food and nutrition for children up to 36 months need a registered or self-declared product | 30–40 million (Điều 68, 70) |
| Luật Quảng cáo 2012 Điều 7 khoản 4 + Nghị định 100/2014 | No ads for breast-milk substitutes under 24 months, supplementary nutrition under 6 months, bottles or teats | 50–70 million (Điều 49) |
| Nghị định 342/2025 Điều 6 khoản 2 | Complementary food for under 24 months must open with "Sản phẩm này là thức ăn bổ sung và được ăn thêm cùng với sữa mẹ dùng cho trẻ trên 06 tháng tuổi" and "Sữa mẹ là thức ăn tốt nhất cho sức khỏe và sự phát triển toàn diện của trẻ nhỏ" | 20–30 million (Điều 74) |
| Nghị định 15/2018 Điều 27 (still in force; 46/2026 suspended) + 342/2025 Điều 5 | TPCN: "Thực phẩm bảo vệ sức khỏe" and "Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh"; only claims in the approved ad content; no doctors, health workers or patient letters | 10–40 million (Điều 69, 71) |
| Luật AI 134/2025/QH15, from 01-03-2026 + Nghị định 142/2026, from 01-05-2026 | Commercial users are "bên triển khai"; label AI content that imitates real people's look or voice, clearly, before or at access | No dedicated fine found yet (chưa xác minh) |
| Luật Thương mại điện tử 2025, from 01-07-2026 + Nghị định 248/2026 | Affiliates provide identity information; share honest links; give accurate product information; no fake reviews; no links to violating goods; help handle complaints | (not researched) |
| Luật Trẻ em, Điều 6 khoản 11 | No publishing a child's private information, including images, without consent from the child (7+) and the parent | 20–60 million (Điều 50) |

The decree numbers and dates for 342/2025, 87/2026 and 142/2026 were checked on vanban.chinhphu.vn; article-level text and fines come from a full-text reading by a research helper and should be re-checked before quoting in a dispute.

---

## 4. Compliance and suppression risks

| Risk | What happens | Rule and source | What we do |
|---|---|---|---|
| Unoriginal content | Account stops being recommended to new audiences; rolling 30 days; shown in Account Status; appeal possible. Borders, inserted captions or speed changes aren't edits | [S4] 30-04-2026; [S33] 13-03-2026 official | Original footage, our VO and text; shop photos re-composed, never posted as-is; never another creator's design, footage or audio; never another app's watermark |
| Clickable links | Links in posts and Reels are a paid Meta One allowance since 15-09-2026 | [S32] official (quoted) | Shopee product tags if eligible, bio, Story sticker, honest keyword DM |
| "Less visible" Reel traits | Low-res, watermarked, muted, bordered, majority-text or already-posted Reels shown less | [S3] 31-05-2023 official | Full-frame 1080×1920, voice always on, text as punctuation, no re-uploads |
| Health and beauty claims | Not recommended: cosmetic-procedure promotion, exaggerated health claims, selling on health claims; Facebook adds weight-loss products and pharmaceuticals | [S22] official (page text via extract) | Use-based framing; claims from label or approved content only |
| Engagement bait | Not recommended when content explicitly asks for a word, tag or share to hack reach; earnest lead flows OK | [S6] 05-06-2024 official | Keyword names a deliverable; no "tag 3 bạn", no giveaways for comments, no pods (Facebook's guidelines also cite artificial comment networks) |
| Missing or late disclosure | Vietnamese fines; paid partnership label isn't downranked | [L1, L3]; [S12] | Chip from 0.0 s, label before "… thêm", label in DM; Paid partnership when eligible |
| Before/after | Meta ads policy (changelog 22-07-2026) now allows general cosmetic before/after in ads aimed at 18+; organic recommendations still exclude procedure promotion; Vietnamese law punishes misleading results | [S25] official; [L1] | Keep the House ban on skin or body before/after |
| Children | Meta limits child-centred adult-run accounts (07-2025); consent rules in Luật Trẻ em | [S21]; [L9] | No identifiable real child; adult hands or illustration |
| AI | Meta "AI info" required for realistic video or audio, penalties possible; AI-centred profiles must use the "AI-generated profile" label (08-2026, from `social-instagram`); Vietnamese labels | [S20]; [L4, L5] | Label on video and caption; AI never as a customer |
| Music | Licensed library is personal-use; muting or blocks possible; boosted Reels can't use it | [S30] | Baked-in licensed track; Sound Collection for in-app audio |
| Recycled content | Re-posting the same video publicly is an "already posted" trait; reposting old Reels as Trial Reels is described as tolerated, but only by a journalist | [S3]; [S15] practitioner | Each platform gets its own cut; no public re-uploads |
| Fake reviews and personas | Banned under the E-commerce Law 2025; fake-milk influencers were exposed for claiming personal use | [L14]; [V6] | Never a fake customer, review or testimony; the voice speaks as the partner |
| "Shadowban" fears | Instagram says penalties are notified except in extreme cases | [S14] 08-04-2025 official | Check Account Status before blaming the algorithm |

---

## 5. Myths, with the evidence against them

| Myth | What the evidence says |
|---|---|
| "Hashtags drive reach; use up to 30, or put them in the first comment" | Cap of 5 per post since 12-2025; Mosseri: hashtags "don't significantly increase your reach"; Instagram tells creators to put keywords and hashtags in the caption, not the comments. Data conflicts on whether tags help at all. [S5, S14, S23, S40, S46] |
| "A DM send is worth 3–5 likes" (our `viral-instagram-reels` skill) | Mosseri only said sends are "slightly more important" for unconnected reach. No multiplier has been published. [S1] |
| "Most people watch Reels muted" (`video-spec-sheet`) | Instagram: 80% of Reels are viewed sound on (2022). The muted-viewing figures come from older Facebook feed video. Captions still help the rest and accessibility. [S28] |
| "Saying 'link in bio' kills reach" | Mosseri: "it will not affect your reach one way or another." [S11] |
| "The Paid partnership label is downranked" | Mosseri: "We don't downrank posts that you mark as sponsored." [S12] |
| "Share your post to your Story to boost it" | Mosseri: it "is not going to meaningfully change your reach overall." [S10] |
| "Engage with your niche to reach your niche" | Mosseri: "what you decide to consume is not going to affect who you reach." [S13] |
| "Shadowbans" | Instagram says it notifies penalties except in extreme cases; check Account Status. [S14, S4] |
| "Edits gives a permanent boost; run files through it" | A small, temporary boost; pass-through content can be detected. [S13] |
| "Reels over 90 s get no reach" | The 90-second recommendation limit (2024) is outdated: Reels went to 3 minutes in 01-2025, and the reported cut-off for non-followers is 3 minutes (secondary). [S6 article, S45] |
| "Shorter is always better" | Average watch 8.5 s argues for an early payoff, but 45–60 s brand Reels had the highest median views in Socialinsider's data. Length follows usefulness; our default stays 15–30 s. [S40, S45] |
| "My reach dropped, so the algorithm changed" | Mosseri: small changes daily; big swings usually reflect the world (holidays, events). [S14] |
| "Trending audio is always right" | Thresholds like "< 30K uses" or "< 10K uses" in our references are practitioner rules. On a commercial post a licensed song also carries a rights problem. [S30] |
| "An AI label kills reach" | No evidence of a ranking penalty; the risks are audience response (lower engagement in experiments) and undisclosed content. [S20, S49] |
| "8–10 carousel slides is optimal" | Based on 2020 data, before 20-slide carousels; test it. [S50] |
| "The law requires the exact word 'Quảng cáo'" | Luật 75 requires a clear sign by digits, words, symbol, image or sound, before and during. "Quảng cáo" remains our clearest choice. [L1] |
| "'Mình dùng thấy…' (personal experience) is safe" | Regulators fined a presenter's "personal experience" height claim as misleading (2025); influencers who haven't used or don't understand a product must not recommend it (Luật 75). [L12, L1] |

---

## 6. Sources (dates DD-MM-YYYY; "reviewed" = date read)

**Instagram / Meta (official, some via transcripts or summaries)**
- [S1] Mosseri video on top ranking signals, via Social Media Today, 22-01-2025. socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/
- [S2] Mosseri algorithm videos (originality, recency, breaking content, engagement rates, Trial Reels), via SMT, 24-09-2026. socialmediatoday.com/news/instagram-chief-shares-algorithm-insights-and-posting-tips/831326/
- [S3] Instagram, "Instagram Ranking Explained", 31-05-2023. about.instagram.com/blog/announcements/instagram-ranking-explained/
- [S4] Instagram, "Rewarding original creators on Instagram", 30-04-2026 (creators.instagram.com/blog/rewarding-original-creators-on-instagram), with Engadget coverage, 30-04-2026.
- [S5] Instagram statement on the 5-hashtag limit, via SMT, 18-12-2025. socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/
- [S6] Instagram @creators on engagement bait and ManyChat; the 90-second note, via SMT, 05-06-2024. socialmediatoday.com/news/instagram-clarifies-advice-single-word-ctas-longer-reels/718151/
- [S7] Meta for Developers, Instagram Private Replies, reviewed 19-10-2026. developers.facebook.com/docs/instagram-platform/private-replies/
- [S8] Mosseri on carousels (second chance, 20 frames, music, Reels tab), via SMT, 17-10-2024.
- [S9] Mosseri on Stories ranking, via SMT, 28-01-2025.
- [S10] Mosseri: re-sharing posts to Stories, via SMT, 06-04-2026.
- [S11] Mosseri: "link in bio", via SMT, 23-07-2025.
- [S12] Mosseri: sponsored posts not downranked; own logo vs other-app watermarks, via SMT, 11-11-2024.
- [S13] Mosseri: Edits boost; niche consumption myth, via SMT, 10-08-2025.
- [S14] Mosseri interview with Brock Johnson (hashtags, shadowbans, daily changes), via SMT, 08-04-2025.
- [S15] Trial Reels: 1,000+ followers and public; 24-hour metrics, via SMT, 13-07-2025.
- [S16] Trial Reels scheduling; 06-2025 figures (40% of trial users posted more often), via SMT, 02-04-2026.
- [S17] Insights redesign: share rate, skip rate, views over time, via SMT, 26-04-2026.
- [S18] "Your Algorithm" (Reels test 10-2025, Explore 04-2026, main feed 06-2026), via SMT, 10-06-2026.
- [S19] Mosseri year-ahead carousel on AI and authenticity, via SMT, 01-01-2026.
- [S20] Meta Newsroom, "Labeling AI-Generated Images on Facebook, Instagram and Threads", 06-02-2024.
- [S21] Meta Newsroom, "Expanding Teen Account Protections and Child Safety Features", 07-2025 (via search summary; page not read in full).
- [S22] Instagram Help, "What are recommendations on Instagram?" (help.instagram.com/313829416281232): health items via search-engine extract, reviewed 19-10-2026; Facebook Help 1257205004624246 read directly, 19-10-2026.
- [S23] Instagram, "Breaking Down How Instagram Search Works", 08-2021 (SMT, 25-08-2021).
- [S24] Search-engine indexing of professional accounts' public posts from 10-07-2025 (Inman 11-07-2025; Kapwing) · secondary.
- [S25] Meta Advertising Standards, Health and Wellness, cosmetic procedures, changelog 22-07-2026, reviewed 19-10-2026.
- [S26] Meta, Reels creative essentials results (via Adobe blog, authored by Meta), 04-11-2024.
- [S27] Meta, "Reel Talk Creative Playbook for Small Businesses" and "Reels Performance Playbook" (~2024; third-party-hosted PDFs of Meta decks).
- [S28] Meta Reels deck citing "Instagram Internal, August 2022": 80% sound-on (Ad Age-hosted PDF, 11-2022).
- [S29] Meta Reels Ads Guide (bottom 35% safe zone), ~2024 (third-party-hosted PDF).
- [S30] Meta licensed music library, Sound Collection, Music Guidelines, boosting rules, as summarised by SirenCY, 01-10-2026, and matching Meta Help snippets · official via secondary.
- [S31] Instagram Content Publishing API (10-item API carousel cap), reviewed 10-2026 (from our `social-instagram` skill).
- [S32] Meta One link allowances for Instagram posts and Reels (Meta help text quoted by Michael Tsai / Nick Heer, 12-10-2026; Blotato summary); Meta One launched 15-09-2026 · official via quotation.
- [S33] Meta originality rules of 13-03-2026 (borders, inserted captions, speed changes are low-value edits), as reported by the Facebook and Threads research leads; not re-checked by the Instagram lead.

**Studies**
- [S40] Metricool 2026 Instagram Study: 24,364,803 posts, 375,118 accounts, Jan–Feb 2025 vs Jan–Feb 2026; press release 16-06-2026.
- [S41] Buffer, "Best Content Format on Social Platforms in 2026", 19-03-2026.
- [S42] Buffer, "Best Time to Post on Instagram in 2026" (9.6M posts), 21-01-2026 (updated later in 2026).
- [S43] Buffer, posting frequency (2.1M posts), 08-2025 (from `social-instagram`).
- [S44] Socialinsider, 2026 Instagram organic benchmarks (35M posts), 20-02-2026, plus the Q2 update.
- [S45] Socialinsider, Instagram Reels length, 14-07-2026.
- [S46] Fanpage Karma, hashtags (1.6M posts), 24-09-2025, updated after the 12-2025 cap.
- [S47] Emplifi Collabs (4,823 brands), 03-2025 (from `social-instagram`).
- [S48] Buffer, replies and engagement (700,000+ posts), 01-2026 (from `social-instagram`).
- [S49] Electronic Markets AI-label experiments, 24-03-2026 (from `social-instagram`).
- [S50] Search Engine Journal, carousel slide counts (2020 data).

**Vietnam: market (study, news)**
- [V1] DataReportal, Digital 2026: Vietnam, published 08-11-2025 (Oct-2025 data).
- [V2] NapoleonCat, Instagram users in Vietnam, 09-2026.
- [V3] Decision Lab, Connected Consumer Q3 2025 and Q4 2025 (released 02-2026).
- [V4] Cimigo, Vietnam mother care and baby care, 17-09-2025.
- [V5] The Parentinc Digital Mom Survey 2025, via Brands Vietnam, 19-04-2025.
- [V6] VietNamNet, the two largest fake-milk cases of 2025, 31-12-2025.
- [V7] KLIC/VECOM creator profession report, via VietNamNet, 09-06-2026.
- [V8] ACCESSTRADE Affiliate Marketing Report 2026, via VnEconomy, 23-06-2026.
- [V9] Shopee and Meta launch affiliate on Instagram, Thị trường Tài chính Tiền tệ, 01-07-2026 (read directly).
- [V10] Metric.vn 2025 marketplace data, via Báo Pháp luật (date chưa xác minh).
- [V11] Nguyen et al., Innovative Marketing, 11-03-2026.
- [V12] Tuổi Trẻ, Gen Z and AI ads, 25-09-2026.
- [V13] TikTok "The Art and Science of Authenticity" (Vietnam figures), via Báo Mới, 02-2026 · practitioner (vendor research).
- [V14] Appota × SOI.Pro, Vietnam digital entertainment 2024–2025, 05-06-2025.
- [V15] GD&TĐ, language of "hội mẹ bỉm sữa", 25-05-2025.
- [V16] Vietstock (Bizhub), Shopee and Meta expand affiliate partnership to Instagram in Việt Nam, 01-07-2026 (read directly); Ecomobi on gradual rollout and the 30-product figure (secondary, 2026).

**Vietnam: law (official)**
- [L1] Luật số 75/2025/QH15 sửa đổi Luật Quảng cáo, passed 16-06-2025, in force 01-01-2026 (full text read on thuvienphapluat.vn).
- [L2] Nghị định 342/2025/NĐ-CP hướng dẫn Luật Quảng cáo, 26-12-2025, in force 15-02-2026.
- [L3] Nghị định 87/2026/NĐ-CP xử phạt vi phạm hành chính văn hóa và quảng cáo, 27-03-2026, in force 15-05-2026 (number and dates checked on vanban.chinhphu.vn).
- [L4] Luật Trí tuệ nhân tạo 134/2025/QH15, passed 10-12-2025, in force 01-03-2026 (Công báo 22-01-2026).
- [L5] Nghị định 142/2026/NĐ-CP hướng dẫn Luật AI, 30-04-2026, in force 01-05-2026 (checked on vanban.chinhphu.vn).
- [L6] Luật Quảng cáo 2012, Điều 7 khoản 4 and Điều 8.
- [L7] Nghị định 100/2014/NĐ-CP (still in force per vbpl Bộ Y tế).
- [L8] Nghị định 15/2018/NĐ-CP Điều 27; Nghị định 46/2026 suspended by Nghị quyết 15/2026/NQ-CP (Nhân Dân, 08-04-2026).
- [L9] Luật Trẻ em (consolidated text 2025), Điều 6 khoản 11.
- [L10] Nghị định 147/2024/NĐ-CP, in force 25-12-2024.
- [L11] Quyết định 423/QĐ-BVHTTDL, digital code of conduct, 05-03-2026 (soft rule, no penalties).
- [L12] Vietnamese cases: HIUP milk presenters fined (Tuổi Trẻ 15-07-2025; VOV 2025); Kera candy, first-instance sentence 19-11-2025 for three people who were shareholders or investors, not only presenters (VOH 20-11-2025).
- [L13] Nghị định 55/2024/NĐ-CP (definition of "người có ảnh hưởng"), via LSVN, 11-02-2026.
- [L14] Luật Thương mại điện tử 2025 (in force 01-07-2026) and Nghị định 248/2026/NĐ-CP, via Mekong ASEAN, 16-07-2026 (read directly). The law's number (reported as 122/2025/QH15) chưa xác minh.

---

## 7. Appendix: where each finding lands in the four manuals

| Finding (tip) | 01 Research | 02 Content | 03 Video Director | 04 Edit Video |
|---|---|---|---|---|
| Signals and engagement rate, no 3–5× multiplier (R1, Summary 1) | §3 proof of reach; Viral playbook | Viral playbook | n/a | n/a |
| Less-visible traits (R2, C9, V3, E1–E3) | Viral playbook (trait check) | Viral playbook; carousel-to-Reel note | Formats (carousel-to-video), Viral playbook | QA (no bars, no silence), Viral playbook |
| Originality 30-04-2026 (R3) | §5 Re-ups line; Viral playbook | §7 Originality (unchanged; already strict) | n/a | n/a |
| Health-claim recommendation ceiling (R4, C6) | §5 Claims; Viral playbook | §7 Claims; Viral playbook | n/a | n/a |
| Length band and 8 s payoff (R5, C10, V4) | §4 Format details | Viral playbook (inside 15–30 s) | Viral playbook (inside 15–30 s) | n/a |
| Carousel slide 2 second chance (R6, C3) | §4 Format details | §4 cover hook; Viral playbook | n/a | Viral playbook (carousel export) |
| Search language and hashtags (R7, C5) | §4 Hashtags (date fix) | Viral playbook | n/a | n/a |
| Audio rights and Sound Collection (R8, E7) | §4 Audio (fix "delivered without music") | §6 posting tips and video brief (fix) | Voice and music direction; edit package (fix) | `instagram.txt` audio line (fix) |
| Shopee native tags since 01-07-2026 (R9, C8) | §4 Link placement (fix) | §3 Link (fix); Viral playbook | Edit package CTA line | `instagram.txt` link line |
| Comment-keyword nuance, Private Replies (C7) | §5 Comment-keyword DMs | §4 Honest engagement (fix) | n/a | n/a |
| Collabs, child-centred accounts (R10, C14) | Viral playbook | Viral playbook | n/a | n/a |
| Insights skip and share rate (R11) | Viral playbook | n/a | n/a | n/a |
| Stories convert, don't spread (C11) | n/a | Viral playbook | n/a | n/a |
| Question line, reply early, 3-day window (C12) | n/a | Viral playbook | n/a | n/a |
| Sound-on 80%, music + VO, signature sound (V5) | n/a | Viral playbook | Voice and music; Viral playbook | n/a |
| Native look over gloss (V2) | n/a | n/a | Cost tips line (fix); Viral playbook | n/a |
| Human presence, no real child (V1) | n/a | n/a | Viral playbook | n/a |
| AI labels: Meta, Luật AI, ND 142 (V6, E6) | §5 AI line (add ND 142) | §7 AI | Viral playbook | Viral playbook |
| Disclosure before and during; spoken line (V7, E5) | §5 Disclosure (fix wording of Luật 75) | §7 Disclosure (fix citation) | Viral playbook | Viral playbook |
| Mandatory warnings: size, contrast, pace (V8, E4) | n/a | §6 pace line; §7 Regulated | Top band and remap lines (fix, same as 04) | Top band and remap lines (fix, same as 03) |
| Infant complementary-food opening lines (§3.4) | §5 red flags | §7 Regulated categories | n/a | n/a |
| Influencer duties, honest links, no fake reviews (Summary 10) | §5 red flags | §7 Identity | n/a | n/a |
| Edits pass-through (E10) | n/a | n/a | n/a | Viral playbook |
| Posting windows for Vietnam (§3.2) | §4 Posting times | posting tips | n/a | n/a |
| Ffmpeg pad preset in `video-spec-sheet` (E1) | n/a | n/a | shared skill: recommend change | shared skill: recommend change |
| Meta One link allowance (S32) | §4 Link placement (fix) | §3 Link | n/a | `instagram.txt` link line |
| Shop photos as-is = originality weak spot (S4, S33) | §5 Re-ups | §7 Originality | Cost tips line (fix); Viral playbook | n/a |
| Realistic TTS needs the AI label (S20) | n/a | §6 posting tips, §7 AI | Edit package bullet; Viral playbook | `instagram.txt` AI line; Viral playbook |
| Required-warning card replaces the top-band disclaimer (V8, E4) | n/a | §6 pace line | Safe-zone block (identical to 04) | Safe-zone block (identical to 03), QA |
