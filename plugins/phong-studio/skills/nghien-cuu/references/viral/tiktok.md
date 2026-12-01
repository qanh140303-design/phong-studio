> **Adapted for phong-studio (2026-12-02)** from the studio's viral research `_nghien-cuu-viral/tiktok.md` (2025-2026 sources inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# TikTok: what makes affiliate videos spread and sell (Vietnam, 2025–2026)

Research lead: nghien-cuu · TikTok. Researched 19–20/10/2026. Template file: product-agnostic, for mother-and-baby, family, health and beauty products sold through a store's partner link.

**How to read this file**
- Every tip gives: the tip, why it works, how the agent applies it, the source with its date, the evidence strength, and its status against what the team already had.
- **Evidence:** `official` = TikTok, TikTok Shop or Vietnamese law text · `official-commissioned` = a study TikTok paid for · `study` = a dataset or survey with a stated method · `practitioner` = a named expert or agency giving reasoning · `anecdote` = one creator's or vendor's own test.
- **Status:** `new` = not in the team's manuals, skills or references · `changes` = corrects a line the team already has · `confirms` = backs an existing rule with a dated source.
- **(uncertain)** marks anything we could not verify or where sources conflict. Numbers are quoted as the source gives them; nothing is estimated.
- The MediaLabs figures (sales per view, 1.00 = market average) come from US TikTok Shop top sellers, 13,304 videos tracked and 3,342 analysed by an AI coder, 2 Sep–1 Oct 2026. They are associations from one month (model AUC 0.64), with paid boosting not fully controlled. Use them as directions to test, not as Vietnam rules.
- Already in the team and not repeated here unless corrected: the 2020 #ForYou explainer, the 2025-09-13 Community Guidelines on reused content, Metricool's 2026 study, Buffer formats and timing 2026, Socialinsider's 6M-video length study, hook archetypes, the 2–3 s cut rhythm, loops, the keyword-in-5-seconds rule, the label and chip, CML for the no-music file.

---

## 1. Summary: the 10 highest-impact tips

1. **An affiliate video is "branded content" on TikTok. Switch on the disclosure toggle, name the product in the voiceover or caption, and announce the ad at the very start and keep it visible.**
   TikTok's Branded Content Policy (published 04-08-2026, in force 31-08-2026) counts commission-link content as branded content and says the product must be clear "without requiring viewers to access your profile page or any links". Commercial content without the toggle loses For You distribution: "FYF-ineligible" in the 2025 Community Guidelines, "we may reduce its visibility" in the 2026 text, and TikTok gives 24 hours to add the toggle once it detects links, promo codes or "buy now" lines. Disclosure itself showed "no performance difference" (TikTok test on nearly 2 million videos, 2023). Vietnam's Luật 75/2025/QH15 Art. 15a.3.b makes influencers announce the ad "ngay trước và trong khi" it runs; ND 87/2026 Art. 51 fines 40–60 million VND for an incomplete notice and 60–80 million for none. · official
2. **Gate the product category before any research or writing.** TikTok's Branded Content Policy prohibits medical devices, infant formula and supplements for babies under two, teeth whitening, hair growth products, cosmetics making medicinal claims, and weight-loss or weight-management products. Vitamin supplements in Vietnam are restricted to 18+ and allowed only when an approved brand invites the creator through TikTok One; OTC medicines are not allowed in Vietnam. Vietnamese law adds feeding bottles and teats to the ban, and requires papers before any ad for cosmetics, health supplements and young-children's food. · official
3. **Open with a face or hands, the product and the hook text together in the first second, and lead with the real offer or a true, specific claim.** Videos with all three in second 1 sold at 1.08× against 0.88× with only one; 82% of sales came from videos showing the product in the first second; price/deal openers sold 1.53×, bold claims 1.28×, "straight into demo" 0.89× (MediaLabs, 01-10-2026). TikTok Seller University: "ensure your product is clearly visible within the first frame" (23-10-2025). The team's "product by 3–5 s" moves to frame 1. · study + official
4. **A human voice sells; trending sounds and a pitiful tone don't.** Speaking on camera 1.14×, voiceover 1.05×, music only 0.85×, trending sound 0.76×; enthusiastic tone 1.08× (66.5% of sales), emotional tone 0.50× (MediaLabs, 01-10-2026). TikTok Shop Vietnam lists "sympathy-based promotions" (hardship, guilt) as misleading content (24-08-2026). Keep warm, human delivery, but never build the pitch on pity. · study + official
5. **Most viewers have left by second 5–10, so the keyword, the product, the offer and "who it's for" all land before second 5, with a soft CTA before second 15.** Median retention on 10,000 brand videos: 84% at 1 s, 56% at 3 s, 44% at 5 s, 28% at 10 s; 5-second survival correlated 0.83 with total watch depth (MuseOn, 07-2026). Median watch time is only 3.1–11.3 s across length bands (Buffer, 1.1M TikToks, 17-03-2025). · study
6. **Never look like a content farm: no stock text-to-speech over basic overlays, no near-identical variants, no price-only clips, no batches of AI videos.** TikTok Shop Vietnam's Content Posting Limit (24-08-2026) names these as "repetitive non-engaging"; 5 or more flagged videos in 7 days cap shoppable posts at 7 for the next 7 days. Community Guidelines: an account that posts a lot of FYF-ineligible content can itself become FYF-ineligible and "harder to find". Filmed live action was the strongest top-seller predictor (odds ratio 2.54), no visible AI 1.71; fully AI videos were 0.8% of sales (MediaLabs). · official + study
7. **The link route is the weak point of an off-TikTok-Shop affiliate video, so keep the buying push soft.** Community Guidelines: TikTok will "reduce visibility of content directing users to purchase products off-platform in markets where TikTok Shop is available" (written under LIVE, where it is an explicit FYF-ineligible item; whether it applies to short videos is **uncertain**). Comments that are "irrelevant promotions, or links" are sorted lower. Videos showing the orange cart sold 1.08×, link/showcase prompts 0.86× (MediaLabs). · official + study
8. **Children and babies: no child selling or voicing, an adult leads, babies dressed.** TikTok Shop Vietnam bans minors promoting products unless an adult appears with them (17-03-2026); accounts showing children must make clear an adult runs them (Community Guidelines). Vietnam fines 40–50 million VND for using a child's image for profit or views (ND 98/2026, via press), and a child aged 7+ must consent with the parent (Luật 91/2025). TikTok's own wording on infant nudity changed: the 2024 FYF list made "infants and toddlers (under the age of 4) with implied nudity or partially exposing their buttocks" FYF-ineligible; the 2025–2026 text reportedly lists it as allowed (uncertain). Keep babies dressed anyway: House rule 7 and Vietnamese law are stricter than the platform. · official
9. **Search is a main door in Vietnam: keep the keyword triple, few specific hashtags, no #fyp, no hidden keyword text.** TikTok Shop Vietnam's search-driven revenue grew 55% in 2025 (TikTok, 28-07-2026); searches are "up more than 40%" (TikTok World 2025). TikTok says search "values relevance over video views and engagement", that "irrelevant text stacking will actually negatively affect your video traffic", that tiny or off-screen keyword text "can get your video flagged for spam", and recommends "2 to 3 relevant hashtags" (Creator Academy, updated 19-08-2026). A 5-hashtag cap was reported from August 2025 but is in no official source. · official + study
10. **TikTok's own safe-zone template is stricter at the bottom and right than the house box: keep the hook block, CTA, keyword, offer and any warning card above y 1260, and left of x 780 below y 840; subtitles may still use the full house box.** Official in-feed template (files dated 04-2025, drawn on 720×1280; ×1.5 for 1080×1920): top 240, bottom 660, sides 120, a 180 px action rail from y 840 down. With a product link anchor (2021 template, ×2): bottom 812–1014 depending on caption lines. These are ad templates (they include "Sponsored" and an ad button), so they are the worst case for organic posts. · official

---

## 2. Tips by agent role

### What TikTok officially says about distribution (read first)
- **Watch time weighs most.** "For many users, the time spent watching a specific video is generally weighted more heavily than other factors", and weights "can change over time" (TikTok's EU Code of Conduct on Disinformation report, 03-2026; the Help Center says the same of user interactions). · official
- **What the system predicts:** like, share, comment, "Not Interested"; follow the author or interact with their profile; "Finish, skip, or favorite" (favorite = save); time spent viewing; "Tap the video's soundtrack". Video-side inputs include post time, region, the author's language, the soundtrack, the length and the hashtags (Transparency Center, "Introduction to the TikTok recommendation system", undated). · official
- **Pipeline:** select → predict → rank → similarity check → recommendation rules. "If some of the videos … are too similar to each other - for example, they use the same sound - we replace them with others." A video enters the pool only after it passes moderation; more review follows "if content gains popularity or has been reported". No official seed-audience size, "first 30 minutes" or "first hour" rule exists. · official
- **Search ranks differently:** "content information, which may include how well the content matches the specific term entered, is generally weighted more heavily" (Help Center); search "values relevance over video views and engagement" (Creator Academy, 19-08-2026). Search results, recommendations and comment order are personalised (Community Guidelines). A logged-out sweep is one sample, not the ranking. · official
- **Eligibility is a stated status:** "If a video isn't getting many views, it also doesn't necessarily mean it broke a rule"; creators see post-level and account-level "ineligible for recommendation" notices and can appeal; violations expire after 90 days; "Deleting your violative content does not remove the violation"; accounts that post a lot of FYF-ineligible content can be made FYF-ineligible as a whole (Community Guidelines; Help Center "Content violations and bans"). · official
- **Velocity and cadence (official, for publishers):** "The trending rate … measures how quickly a video is gaining popularity through views, likes, and shares"; "Post more often!"; but "Frequency helps with momentum, but it doesn't fix a hook problem", and "Check your data over a 4-week window before making a direction change" (Creator Academy, 06–08-2026). · official
- **Shop surfaces:** "Content that is promoted through paid advertising will be ranked higher", and purchase history counts in Shop feeds (Help Center "How TikTok Shop recommends content", undated). Paid boosting explains part of any top seller. · official
- **Version note:** our helper read a Community Guidelines version released 25-08-2026 (in force 24-09-2026) on the live site; cached copies still show the 14-08-2025 version. Most text is unchanged; where the two differ we say so.
- The 2021 leaked "TikTok Algo 101" document (NYT, 12-2021) described a score built from predicted likes, comments, play time and plays, with negative weights for repeats (same author, same tag). Old and simplified, but consistent with the similarity check above. · journalism

### 2.1 Research signals to look for (nghien-cuu)

**R1. Gate the category first.**
- Why: TikTok's Branded Content Policy (in force 31-08-2026) prohibits some categories outright and restricts others; Vietnamese law needs papers before any ad of a "special product".
- Apply: put a "Cổng danh mục" line at the top of the competitor sheet: allowed · restricted (and why) · prohibited (stop and tell the owner). Check: is it a medical device in Vietnam (a circulation number = it is)? Infant formula or nutrition for under 24 months, a supplement for under 6 months, a bottle or teat? Weight loss? Teeth whitening or hair growth? A cosmetic with medical claims? A vitamin supplement (needs a TikTok One brand invitation)? Record the papers the brief must supply: cosmetic notification slip, TPCN ad-content approval, device circulation number.
- Source: TikTok Branded Content Policy (04-08-2026); Luật 75/2025/QH15 Art. 7.4, 20.4; ND 342/2025 Art. 3 · Evidence: official · Status: changes (§5 "check the policy on the first run" becomes a gate with named categories)

**R2. Score each winner's first second, opener, audio and tone.**
- Why: these four choices track sales per view: face + product + text in second 1 (1.08×), price/deal opener (1.53×), speaking on camera (1.14×) or voiceover (1.05×) against trending sound (0.76×), enthusiastic (1.08×) against emotional (0.50×) tone.
- Apply: add four fields to each pick's analysis: what is on screen in second 1 (face / hands / product / text); opener type (price-deal, bold claim, question, demo-first, unboxing reveal, borrowed clip); audio type (on-camera speech, voiceover, music only, trending sound, product sounds); tone (enthusiastic, informative, calm, funny, emotional, urgent).
- Source: MediaLabs "The first second", "Audio and tone", "Openings that sell" (01-10-2026) · Evidence: study (US TikTok Shop, associations) · Status: new

**R3. Separate reach winners from sales winners.**
- Why: trending-sound and funny videos can collect views from people not in a buying mood (MediaLabs' own explanation for the 0.76× trending-sound figure). Views alone are a weak model for an affiliate post.
- Apply: in "why it works", say whether the evidence is reach (views, shares) or buying (intent comments: "giá", "xin link", "mua ở đâu"; a cart anchor; a save rate above the tier). Prefer voice-led patterns when two candidates are close.
- Source: MediaLabs (01-10-2026) · Evidence: study · Status: new

**R4. Use realistic baselines and a longer life window.**
- Why: brand ER by views ran 3.75–4.40% across follower tiers in 2025 (Socialinsider, about 2M videos, 22-04-2026); 51.9% of all TikTok posts get zero comments (Steel et al., one-hour slice of all posts, 2025); selling videos had a revenue-weighted median age of 11 days and videos over 30 days old still earned 27.6% of top-video revenue (MediaLabs, 02-10-2026); views surge in days 1–5 and the average life is 20–30 days (Socialinsider, 6M posts, 23-10-2025).
- Apply: judge a winner against its tier, not against viral outliers; any comment thread is above the median. Record video age when you read metrics; a 30–90-day-old winner is fine evidence.
- Source: as above · Evidence: study · Status: new

**R5. Flag formats TikTok Shop Vietnam penalises, even when the winner did well.**
- Why: TikTok Shop Vietnam calls these non-interactive, misleading or spam: videos made mostly of still images, screenshots or screen recordings; still images covering 50% or more of the screen; rotating turntable displays; price-only videos; generic TTS over basic overlays; near-identical videos; the same video on several accounts; "sandwich frames" and inserted frames that dodge duplicate detection; sympathy stories; AI "after" effects.
- Apply: list any of these in the pick's "Watch out" and the do-not-copy list. A winner built on them is a pattern to avoid, not one to copy.
- Source: TikTok Shop VN Content Posting Limit (24-08-2026), Non-Interactive Content (undated), Unoriginal Content (22-09-2026), AIGC (27-08-2026) · Evidence: official · Status: new

**R6. Collect search words the way Vietnamese buyers type them.**
- Why: search-driven revenue on TikTok Shop Vietnam grew 55% in 2025; search results are personalised.
- Apply: keep `suggestedWords`; add any search phrase TikTok links under the caption or in comments on the public page; note that logged-out results are a sample. Pass 1 main keyword + 2–3 secondary ones to Content. After posting, the owner's own Analytics show "Search queries … before finding your post" (90 days) and Creator Search Insights (launched in Vietnam) shows topics with many searches and few good videos: ask the owner for a screenshot when a product repeats.
- Source: TikTok Shop VN Summit 2026 (28-07-2026); Community Guidelines; Creator Academy "Using analytics" (14-10-2026); TikTok Newsroom VN "Creator Search Insights" (undated) · Evidence: official · Status: confirms (adds personalisation and the owner-side search data)

**R7. Posting times: report the sample and label the fallback.**
- Why: no Vietnam posting-time study with a stated sample exists. Global studies contradict each other (Sprout: weekdays 14–18h, avoid weekends, 31-03-2026; Buffer: 18–23h and Saturday, 2026; Hootsuite: Thu 6–9h and Sat 10–18h, 19-11-2025). The nearest GMT+7 data, 50 Thai TikTok Shop channels in Q1 2026, peaked at 12–13h, 18–20h and 21–23h (Krevio, 03-05-2026).
- Apply: keep the winners' ID-decoded times (+07) with n. When n < 5, add "giả thuyết: 11:30–13:00 hoặc 19:00–22:00 (+07), cần thử", labelled practitioner/study, never as a rule.
- Source: as above · Evidence: study (small, regional) / practitioner · Status: new

**R8. Record the offer structure behind each winner.**
- Why: on TikTok Shop Vietnam, 73% of orders above 200,000 VND were combos and 80% of growth products had a combo, gift or exclusive offer (Sapo × Kalodata, Q2/2026, 18-09-2026); combos were 71% of diaper sales on TikTok, double Shopee's rate (Metric, 12-2025).
- Apply: note the offer form (combo, gift, free shipping, price) and whether our brief has a true equivalent. Never carry another seller's offer over.
- Source: as above · Evidence: study · Status: new

**R9. Note what kind of proof the winner uses.**
- Why: 54% of Vietnamese shoppers trust ordinary users' reviews more than KOLs and 13% lean to influencers (Q&Me, n=200, undated); TikTok's 2026 trend report lists "real world testing", "crowdsourcing reviews from comments" and "niche series" as rising, and "staged scenarios", "copy & pasted claims" and "high follower count" as fading.
- Apply: classify the proof as real demo / real comment / label fact / staged scene / personal result. Personal results never carry over (House rule 4).
- Source: Q&Me; TikTok Next 2026 trend report (01-2026) · Evidence: study + official · Status: new

**R10. Record visible AI and the AI label on winners.**
- Why: videos with no visible AI made 78% of top-seller sales; fully AI-generated videos 0.8% (22 videos) (MediaLabs, 01-10-2026). TikTok auto-labels uploads with C2PA data and the label cannot be removed.
- Apply: add "AI nhìn thấy: không / một phần / toàn bộ · nhãn AI: có / không". An AI-heavy winner is weak support for an AI-led plan.
- Source: MediaLabs; TikTok Support "AI-generated content" (undated) · Evidence: study + official · Status: new

**R11. Sounds: the Commercial Music Library is large, and product-link videos can only use it.**
- Why: the CML is "a global music library of 1 million songs" (TikTok Ads Help, updated 07-2026), not the ~150k in the imported `viral-tiktok-content` skill. On TikTok Shop Vietnam, a creator posting with a product link can only pick CML songs. Outside music on a commercial post needs the Music Usage Confirmation.
- Apply: CML candidates stay the only shortlist. Popularity is never clearance.
- Source: TikTok Ads Help (07-2026); TikTok Shop VN Seller University (undated); TikTok Support "Commercial use of music" (undated) · Evidence: official · Status: changes (corrects the CML size in the imported skill)

**R12. Put Vietnamese legal red flags from winners on the do-not-copy list.**
- Why: since 01-01-2026 an influencer must not present a product they have not used or don't understand (fine 80–100 million VND), comparisons need legal proof (40–60 million), and "nhất / duy nhất / tốt nhất / số một" need proof (10–20 million).
- Apply: flag "review không PR", "không ai book", "bé nhà mình dùng…" said by a paid account, rival comparisons, superlatives, disease words ("phòng, chữa, điều trị, giảm nhẹ bệnh"). Cite the article.
- Source: Luật 75/2025/QH15 Art. 8.10, 8.11, 15a; ND 87/2026 Art. 50, 51, 69 · Evidence: official · Status: new

### 2.2 Content and copy (noi-dung)

**C1. First line: the real offer or a true, specific claim, aimed at a named buyer.**
- Why: price/deal openers 1.53×, bold claims 1.28×, questions about 1.3×, "straight into demo" 0.89×, unboxing reveal about 0.9× (MediaLabs). Generic lines like "Đừng mua trước khi xem" fit any niche and pre-qualify few buyers (DICloak, 21-05-2026).
- Apply: when the brief has a real offer, the price, combo or gift goes in the spoken hook or on-screen line. Name the buyer and the situation ("Mẹ nào có bé hay …"). Prices must be current and checkable; "giá gốc" comparisons only with proof (TikTok counts unsupported price comparisons as misleading).
- Source: MediaLabs "Openings that sell" (01-10-2026); DICloak (21-05-2026); TikTok Seller University (US) · Evidence: study + practitioner + official · Status: new

**C2. Show the problem; don't ask about it. Give context in the first sentence.**
- Why: "do you struggle with X?" openers did worse than showing the problem or jumping to the solution (Sonar Seed, 09-04-2026); delaying context even to the end of the first sentence raised skips (Kallaway, 10-06-2026).
- Apply: the first spoken sentence names the thing and the situation; the opening visual shows the problem or the product in use.
- Source: as above · Evidence: practitioner · Status: confirms (sharpens §4)

**C3. A Vietnamese hook bank that fits a partner voice.**
- Why: these patterns recur in Vietnamese affiliate training material for mother-and-baby and review content; they work without a personal-use claim.
- Apply (adapt, never copy wording from a competitor): "Mẹ nào hay gặp cảnh bé [vấn đề] thì xem cái này" · "Nhà có em bé mà thiếu món này là cực lắm" · "Trước khi bấm mua, xem nó hợp với ai và không hợp với ai" · "Món này không dành cho tất cả mọi người, nhưng nếu nhà bạn [vấn đề]…" · "[A] hay [B]? Khác nhau nhiều nhất ở chỗ này" (only with proof) · "Nhà sản xuất nói [X]. Mình đọc kỹ nhãn xem thực tế ra sao" · "Combo này giá [X], có gì bên trong?". Banned for us: "review không PR / không ai book" (illegal disclosure dodge), "bé nhà mình dùng…" unless the owner really did (Art. 15a.3.a, House rule 4).
- Source: Quan Phan (19-12-2025); AdCentral (updated, originally 2024); TikAffiliate (21-07-2026); Huỳnh Quốc Cường (17-07-2026) · Evidence: practitioner · Status: new

**C4. Tone: warm and upbeat, informative, never pity.**
- Why: enthusiastic 1.08×, informative 1.03×, calm 0.83×, funny 0.75×, emotional 0.50× (MediaLabs); TikTok Shop Vietnam treats hardship and guilt narratives as misleading. A "sceptic convinced" tone sold 1.32× on only 47 videos (uncertain).
- Apply: "mẹ bỉm" stories are relatable and light, not tearful. Doubt is allowed only about facts ("mình cũng nghi, đọc kỹ thành phần mới thấy…"), never about personal results. This doesn't touch the owner's rule on human, emotional delivery: the voice stays warm, with small laughs and pauses; only the sales angle avoids pity.
- Source: MediaLabs (01-10-2026); TikTok Shop VN CPL (24-08-2026) · Evidence: study + official · Status: new

**C5. Say who it suits and who it doesn't, plus one honest limit.**
- Why: Vietnamese review scripts that add "điểm mình chưa thích" read as credible (AdCentral); TikTok's 2026 report: "brands that justify the why to buy, first" win. It also keeps claims inside Luật 75 Art. 19.1 ("không gây hiểu nhầm").
- Apply: one beat "Hợp với … · Không hợp nếu …" built from the brief and label.
- Source: AdCentral; TikTok Next 2026 (01-2026); Luật 75/2025 Art. 19.1 · Evidence: practitioner + official · Status: new

**C6. Soft CTA between 5 and 15 s; the full CTA at the end.**
- Why: only about 28% of viewers remain at 10 s (MuseOn). One Vietnamese agency rule: never mention buying in the first 5 s (Height Media, 07-01-2026); the imported TikTok Shop script puts the shop or price within 15 s.
- Apply: a light "mình để link ở bình luận ghim" or the offer line around 5–15 s; the keyword CTA and offer + expiry at the end.
- Source: MuseOn (07-2026); Height Media (07-01-2026); `tiktok-shop-kai.md` · Evidence: study + practitioner · Status: new

**C7. Name the product in the voiceover or the caption.**
- Why: the Branded Content Policy requires the promoted product to be identifiable "without requiring viewers to access your profile page or any links … verbally and/or in the text caption".
- Apply: the product name (or its clear generic name plus brand) is spoken once and appears in the caption.
- Source: TikTok Branded Content Policy (in force 31-08-2026) · Evidence: official · Status: new

**C8. Mandatory wording for special products: exact, readable, read at normal speed.**
- Why: the TPCN ad sentence is "Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh" (with "và"; the comma version is the label wording); the phrase "Thực phẩm bảo vệ sức khỏe" must appear; warnings must be in contrasting text "không được nhỏ hơn cỡ chữ trong sản phẩm quảng cáo" and read "với tốc độ và âm thanh tương đương" the rest (fine 10–20 million VND). Complementary food for under 24 months must open with two set sentences. Cosmetics must give the name and address of the notification holder.
- Apply: write these lines verbatim, on their own beat, on screen and in the voiceover. Flag in "Cần owner" that the House rule text uses the comma version.
- Source: ND 15/2018 Art. 27.3.a; ND 342/2025 Art. 4, 5.3.b, 6; Luật 75/2025 Art. 19.2; ND 87/2026 Art. 53, 71 · Evidence: official · Status: changes (TPCN wording)

**C9. Banned words and claims, with their fines.**
- Why: superlatives without proof (Art. 8.11, 10–20 million VND), comparisons without legal proof (Art. 8.10, 40–60 million), disease words for non-drugs (ND 87 Art. 69.4.a, 30–40 million), cosmetics that look like drugs (ND 87 Art. 70, 30–40 million), patient testimonials for food or TPCN (20–30 million). TikTok Shop Vietnam also bars "the best", "cheapest", "Top selling product in TikTokShop", "Number 1" without evidence, and disparaging other brands.
- Apply: run every line against this list before the humanizer pass.
- Source: Luật 75/2025; ND 87/2026; TikTok Shop VN "Exaggerated claims" (29-06-2025) · Evidence: official · Status: confirms (adds articles and fines)

**C10. Comments: ask a real question, use the keyword CTA honestly, turn questions into a series.**
- Why: question posts got 26.19% more comments (Metricool, team baseline); comment prompts sold 1.39× on 45 videos (MediaLabs, uncertain); "like-for-like" promises and false incentives are FYF-ineligible; TikTok's 2026 report rates "crowdsourcing reviews from comments" and "niche series" as rising.
- Apply: one answerable question; the keyword CTA only because the owner really sends the link; plan "Tập 2" reply videos from real comments. Never a reward for commenting.
- Source: Metricool (12-05-2026); MediaLabs (01-10-2026); FYF standards (2024); TikTok Next 2026 · Evidence: study + official · Status: confirms (adds the series angle)

**C11. Captions and hashtags.**
- Why: TikTok recommends "2 to 3 relevant hashtags" and warns that "overloading your caption with loosely related keywords or hashtags can actually work against you" (Creator Academy, 19-08-2026). Growing accounts did best with 151–400-character captions; 400+ dropped about 5× (The Content Labs, 4,663 videos, 21-04-2026, vendor). 1–3 relevant tags beat none by about 18% and 7–10 did worse (FYPNow, about 3,000 videos, 19-06-2026, vendor). A 5-tag cap was reported from 08-2025 (not official). The only official video-caption limit found is 2,200 characters (Content Posting API, 24-08-2026); 4,000 is documented for photo posts.
- Apply: keep 100–300 characters and 3–5 tags counting #QuangCao (so 2–4 topic tags, which matches TikTok's 2–3); never #fyp/#xuhuong; no keyword lists.
- Source: as above; Social Media Today (17-08-2025) · Evidence: official + study (vendor) · Status: confirms

**C12. Clear Vietnamese first, on screen and in voice.**
- Why: ads must use clear, correct Vietnamese (Luật 75/2025 Art. 18.1a, as cited by the Facebook and Threads leads; not re-read here); foreign words may not be larger than 3/4 of the Vietnamese text and must sit below it; in audiovisual ads the Vietnamese is read before the foreign language (ND 87/2026 Art. 52, fine 5–10 million VND for unclear or impure Vietnamese).
- Apply: no teencode or diacritic-less spelling in our own copy (quoting a real comment is different); English product names or slogans stay smaller than the Vietnamese line and follow it.
- Source: ND 87/2026 Art. 52; Luật 75/2025 Art. 18.1a · Evidence: official · Status: new

**C13. Length: keep 20–35 s and log the result; flag a longer cut as an owner test.**
- Why: evidence splits by goal: 15–30 s led engagement (6.00%) and 120–180 s led median views (Socialinsider, team baseline); videos over 60 s got 43.2% more median reach than 30–60 s (Buffer, 1.1M TikToks, 17-03-2025); 1–2-minute brand videos averaged the most views (Tubular, 06-06-2025); TikTok's 2025 ad playbook says 9–15 s ads "tend to perform better". No Vietnam study exists.
- Apply: write to 20–35 s (team decision). For considered purchases, add a "Cần owner" line proposing an optional 45–70 s "trước khi mua" cut as a test.
- Source: as above · Evidence: study + official · Status: confirms the default, new test idea

### 2.3 Video direction and voiceover (bien-kich)

**V1. Frame 1 shows a face or hands, the product in use, and the hook text.**
- Why: all three in second 1 sold 1.08× against 0.88× for one; product in the first second carried 82% of sales (MediaLabs). TikTok Seller University: product visible in the first frame. Context matters: product-in-first-second alone had lower top-seller odds once other features were included (0.62), so show it in use, not as a catalog shot.
- Apply: open on hands holding or using the product with the hook text in; the product is in frame from 0.0 s.
- Source: MediaLabs (01-10-2026); TikTok Seller University US (23-10-2025) · Evidence: study + official · Status: changes ("product by 3–5 s")

**V2. Anchor every video in the real product; AI footage supports, it doesn't lead.**
- Why: filmed live action had the highest top-seller odds (2.54), no visible AI 1.71; fully AI videos 0.8% of sales (MediaLabs). TikTok Shop asks for at least 3 s of dynamic footage, a real environment, camera movement and the physical product; still images under 50% of the screen; no rotating turntables. AI must match the real product (size, colour, material, quantity, accessories); no AI "after" effects, no AI doctors or experts.
- Apply: build from the real photos (animated, punched in) and real-looking hands; use Higgsfield for context scenes and B-roll; check every AI product shot against `photos/`.
- Source: MediaLabs; TikTok Shop VN Non-Interactive Content and AIGC (27-08-2026); TikTok Seller University US (17-09-2026, 02-09-2026) · Evidence: study + official · Status: new

**V3. Faces help a little; a hybrid works.**
- Why: a face in the first second 1.05× against 0.94× without; no creator on camera 0.89× (MediaLabs). Practitioners scale a 2–4 s face or text hook followed by a hands-only demo.
- Apply: if no approved talent, use hands and POV. An AI presenter is labelled and never claims use (House rule 4).
- Source: MediaLabs "Creator on camera" (01-10-2026); Moras (26-08-2026) · Evidence: study + practitioner · Status: new

**V4. Keep the 2–3 s rhythm; don't push to 1 s cuts throughout.**
- Why: 50 top talking-head TikToks averaged 0.37 cuts/s (one every 2.7 s; range 0.13–0.82); in an experiment (N=242) higher pacing reduced sustained watching (Dost & Huang, 2026). Varying the interval matters more than raw cut rate (practitioner).
- Apply: hook shots 0.5–1 s, middle 1.5–2.5 s, with some longer holds on the demo.
- Source: Dost & Huang, Marketing Trends Congress 2026 · Evidence: study (academic) · Status: confirms

**V5. A custom, expressive voice beats a stock TTS voice.**
- Why: on real TikTok ad data, AI voices drew lower engagement than human ones; a lower pitch narrowed the gap (Bai et al., IJIM vol. 85, 12-2025). AI voiceover was neutral for sales (0.95×, MediaLabs). TikTok Shop Vietnam lists "overuse of generic narration (e.g., text-to-speech…)" as spam. Vietnamese practitioners say the default "giọng chị Google" / CapCut voice reads as spam because thousands of videos share it.
- Apply: never the platform's stock TTS voice. ElevenLabs v3 with emotion tags (team rule), mid stability, a slightly lower pitch, pace 10–20% under the model default.
- Source: as above; Daily Intel Service (13-05-2026) for pacing · Evidence: study + official + practitioner · Status: new

**V6. Speech rate: the team's 4–4.5 syllables/s is a deliberate, relaxed pace.**
- Why: read Vietnamese averages about 5.25–5.3 syllables/s (Coupé et al., Science Advances, 09-2019).
- Apply: keep the timing estimate at 4 tiếng/s; delivery at about 4.5; never above about 5.3.
- Source: as above · Evidence: study (academic) · Status: confirms

**V7. Accent: pick it for the persona and test the hard words.**
- Why: practitioners agree that the Southern accent reads warm and suits consumer-goods reviews, the Northern accent clear and authoritative; there is no conversion data.
- Apply: one accent per video (team rule). Check the pronunciation of prices, brand names and numbers before final.
- Source: VNVO Studio (29-04-2025); SubsVid (01-09-2026) · Evidence: practitioner · Status: new detail

**V8. Babies and children on screen.**
- Why: TikTok Shop Vietnam bans minors promoting products without an adult; TikTok Shop US bans child voiceovers and needs an adult to lead (08-2026, not yet on the Vietnam page); Vietnam fines use of a child's image for profit or views (ND 98/2026, via press); a child aged 7+ must consent with the parent (Luật 91/2025 Art. 24.2). TikTok's infant-nudity line changed: FYF-ineligible in the 2024 list, reportedly "allowed" for under-4s in the 2025–2026 text (uncertain). Young people in clothing that reveals intimate outlines stay FYF-ineligible.
- Apply: diaper, bath and skincare scenes are dressed or framed above the waist anyway (House rule 7); no child voice; no child "selling"; adult hands lead. Realistic AI children follow the same rules.
- Source: FYF standards (17-04-2024); Community Guidelines Youth Safety and Sensitive Themes (2025–2026); TikTok Shop VN Content Policy (17-03-2026); TikTok Shop US (04-08-2026); ND 98/2026 (VTC News, 17-05-2026); Luật 91/2025/QH15 · Evidence: official · Status: new

**V9. Before/after: product states only, real time, never skin or body.**
- Why: TikTok Shop: before/after "must not compress time"; weight-management before/after is a prohibited example; cosmetic-surgery before/after without risk warnings is FYF-ineligible.
- Apply: only a real product-state change (a stain gone, a room tidied) in true time; skin, body and weight never.
- Source: TikTok Seller University US AIGC (02-09-2026); FYF standards · Evidence: official · Status: confirms

**V10. Text never covers the product, and it matches what is said.**
- Why: "Do not overlay any text or stickers on the product … even if it's only blocking the product partially"; on-screen text should be "in sync with your dialogue".
- Apply: plan text positions around the product in every shot.
- Source: TikTok Seller University US (11-06-2025, 17-09-2026) · Evidence: official · Status: new

**V11. Real-world testing beats staged scenes.**
- Why: TikTok's 2026 trend report: "Fantasy is fading"; "real world testing" rising, "staged scenarios" fading.
- Apply: direct AI scenes to look like an ordinary Vietnamese home, not a studio.
- Source: TikTok Next 2026 (01-2026) · Evidence: official · Status: confirms

**V12. CTA band: above y 1260, and left of x 780 below y 840; warnings on their own card.**
- Why: tip 10 of the summary, and E10 for the warning card. Same rules in 03 and 04.
- Source: TikTok in-feed safe-zone templates (04-2025, 2021); Luật 75/2025 Art. 19.2 · Evidence: official · Status: changes (adds a stricter band inside the house box; moves the disclaimer out of the top band)

### 2.4 Editing, captions and sound (dung)

**E1. The voice leads; a music bed sits underneath.**
- Why: TikTok says "videos with background music added have an average of +98.31% more views per video" and "Videos without background music often lack emotional appeal" (Creator Academy, 19-08-2026; no method given). Voice-led videos sold above average while music-only or trending-sound-led videos sold below (MediaLabs). TikTok's older ad data: tracks above 120 BPM drove higher view-through (2020).
- Apply: this backs the team decision to bake a licensed bed into `tiktok.mp4`, kept under the voice. The in-app trending sound stays an option for the no-music file, at 10–20%.
- Source: Creator Academy "Elements of a TikTok video" and "Avoid common creation mistakes" (19-08-2026); MediaLabs (01-10-2026); TikTok for Business (21-10-2020) · Evidence: official + study · Status: confirms

**E2. Burned-in captions and an opening title are worth it; the style is a free choice.**
- Why: ads with captions showed +58% recall and a title at the start +48% (TikTok × Kantar coding of about 4,000 ads, 2022); 5–10 words per second of text gave +2.1× awareness. Word-by-word captions dominate viral clip corpora but no controlled test exists.
- Apply: keep the house static chunks (≤ 45 characters, 0.9–3.1 s); hook text on screen from 0.0 s.
- Source: TikTok Creative Center "Power Creative Elements" (28-11-2022); Blitzcut (21-05-2026) · Evidence: official-commissioned (old) + practitioner · Status: confirms

**E3. No text on the product; text in sync with the voice.**
- Source: TikTok Seller University US (11-06-2025) · Evidence: official · Status: new

**E4. SFX with restraint.**
- Why: practitioners put SFX on 40–60% of edits with five core sounds (whoosh 0.3–0.5 s on cuts, pop on text, click, ding on a list item, riser before a reveal); no retention data exists.
- Apply: the reveal and the CTA carry an SFX (they must land without music); not every cut.
- Source: AIVidGenie (2023) · Evidence: practitioner · Status: new detail

**E5. Check the first 5 seconds on their own.**
- Why: 56% of viewers remain at 3 s and 44% at 5 s (MuseOn); practitioners measure loudness of the first 5 s separately.
- Apply: in QA, listen to 0–5 s on a phone speaker: voice clear from 0.2 s, no music masking the hook.
- Source: MuseOn (07-2026); MediaStrategyLab (undated) · Evidence: study + practitioner · Status: new

**E6. AI label: visible from the first frame and in the toggle, added by hand.**
- Why: re-encoding drops C2PA data, so TikTok's auto-label will not fire; Vietnam's AI Law bans erasing or falsifying AI labels (Art. 7.5) and needs a clear label on AI that imitates real people or voices (Art. 11.4). ND 142/2026 (in force 01-05-2026) wants the label shown before or at the moment of viewing, on the content, in the caption, on the interface or as audio (summary only, uncertain). TikTok's AIGC label covers realistic AI audio as well as images and video, so a realistic AI voice is labelled even when no AI person appears.
- Apply: when a realistic AI person, scene or voice is in, the AI chip is on screen from frame 1 and `tiktok.txt` says "Nhãn AI: BẬT". Whether Higgsfield outputs carry C2PA is untested: check once.
- Source: Luật 134/2025/QH15; ND 142/2026 (lsvn summary, 12-05-2026); TikTok Support "AI-generated content" · Evidence: official · Status: new

**E7. No near-identical renders.**
- Why: near-identical videos, the same video across accounts and duplicate-dodging edits are penalised (TikTok Shop VN, 22-09-2026, 24-08-2026).
- Apply: a second cut changes the hook, the shot order and a voice line; never re-post the same render.
- Source: as above · Evidence: official · Status: new

**E8. Music rights on commercial posts.**
- Why: licences for music outside the CML "don't cover the commercial use of music"; with the disclosure toggle on, outside music needs the Music Usage Confirmation; if rights lapse TikTok may mute the audio.
- Apply: the licence line in `tiktok.txt` stays; add that the owner confirms Music Usage when posting `tiktok.mp4` with the toggle on.
- Source: TikTok Support "Commercial use of music" (undated); CML terms · Evidence: official · Status: new

**E9. The disclosure chip runs from 0.0 s to the end in every version.**
- Why: the law asks for notice before and during the ad.
- Source: Luật 75/2025 Art. 15a.3.b · Evidence: official · Status: confirms

**E10. Mandatory warnings get their own card at caption size or larger.**
- Why: Art. 19.2 says warning text must contrast with the background, "không được nhỏ hơn cỡ chữ trong sản phẩm quảng cáo", and be read at the same speed and loudness as the rest. A disclaimer squeezed into the small top band falls short (the law does not define which text it is measured against: our reading).
- Apply: the regulated-product disclaimer is its own card, or part of the CTA card, inside the box x 70–930, y 290–1420, at caption size (64 px) or larger, in a contrasting colour, read at normal speed and level. The disclosure chip stays at top 292, ≥ 26 px. Same rule in 03 and 04, matching the Facebook, Instagram and Threads manuals.
- Source: Luật 75/2025 Art. 19.2; ND 87/2026 Art. 53.1 (10–20 million VND) · Evidence: official (our interpretation) · Status: changes (moves the disclaimer out of the top band)

---

## 3. Vietnam specifics

**Audience and time**
- TikTok ad reach in Vietnam: 76.1M adults (88.8% of internet users), +9.9% year on year but −5.2% from Jul to Oct 2025 (DataReportal Digital 2026 Vietnam, 08-11-2025). TikTok says "hơn 70 triệu người dùng hằng tháng" (Creator Summit 2026, 21-08-2026) and "93% người dùng di động" use it monthly (internal, 04-2025).
- TikTok's share of phone time rose from 11% (2023) to 20% (2025) (Q&Me, iPhone screen-time data, n≈100, 12-04-2025, small sample).

**TikTok Shop Vietnam**
- Share of the four marketplaces: 39.6% in 2025 (+93% revenue) and 43.4% in H1 2026 (YouNet ECI, 16-03-2026 and 10-08-2026). For the first time TikTok Shop out-sold Shopee in the final weeks of Tết 2026 (52% vs 48%, Metric via Việt Nam News).
- TikTok's own 2025 figures: GMV +66%; Mẹ & Bé +67%; beauty +43%; affiliate creators +140%; affiliates doing LIVE doubled; shoppable videos +45%; search-driven revenue +55%; Shop Tab +67% (TikTok Shop VN Summit, 28-07-2026). No official split by LIVE, video and product card exists.
- Mẹ & Bé: TikTok held 33–34.5% of the category in 2025 (Metric); combos are 71% of diaper sales on TikTok; formula priced ≥ 900k is 52% of TikTok formula sales (Metric, 12-2025). Infant formula promotion is banned on TikTok Shop.
- Health/TPCN shrank after the 2025 counterfeit scandals: "functional foods plunged 22%" (Q&Me, 05-2025 to 04-2026); Metric reports health falling in Q1 2026.
- Beauty: TikTok Shop share 44.1% (2025) and 46.5% (H1 2026).
- Price bands: 100–300k VND holds 28% of sales; 68% of buyers purchase on their first view of a video; average decision time about 4.5 minutes (Sapo × Kalodata, Q2/2026).

**Affiliate rules (TikTok Shop Vietnam)**
- To join: 1,000+ followers, 18+, no Creator Code violations, chip CCCD with NFC scan, tax code (= CCCD number) since 01-07-2025 (Academy, 17-07-2026 and 22-07-2026). "Link-Share Only" creators can make links from a showcase.
- Creator Health Rating: 0–1,000 points, new creators start at 200; deductions per piece of content up to 40 (minors, AI impersonation, unoriginal, prohibited products), 20 (AI not disclosed, weight claims, misleading health and beauty claims), 10 (non-interactive, exaggerated claims); reset after 90 days; at 150/100/50 points shoppable videos, LIVE and Showcase are blocked for 3/7/14 days.
- Shop content may not send users off-platform (links, phone numbers, handles, QR codes).
- From 08-07-2026, regulated foods and milk for children up to 36 months need an uploaded ad approval ("Xác nhận nội dung quảng cáo") or any livestream of them can be restricted, including affiliates' (01-07-2026).
- Our default route is a store's partner link, not TikTok Shop. If the store also sells on TikTok Shop, the cart is the stronger mechanic on TikTok (summary tip 7); that is an owner decision.

**Shoppers**
- Content communities sway 53% of Vietnamese consumers against 20% for brands; Vietnam was rated "social-oriented", and fake-doctor impersonation was flagged as a rising risk (TikTok × Accenture Shoppertainment, n=765 + focus groups, 23-01-2024).
- 78% say reviews strongly influence them; 54% trust ordinary users over KOLs; 74% want 50+ reviews before trusting a product (Q&Me, n=200).
- Mothers: 68% trust online reviews, 77% are swayed by testimonials; Shopee is the main platform for 70%, TikTok Shop for 24% (The Parentinc Digital Mom Survey 2025, 19-04-2025). In Hanoi 63% of mothers have bought on a KOL's recommendation (Cimigo, n=1,500, 17-09-2025).
- 76% search, click or add to cart after authentic content (TikTok, 28-07-2026, method not given).

**Times, language, formats**
- Posting times: no Vietnam study with a sample (R7). Practitioner windows: 6–9h, 11:30–13:30, 18/19–21/22h, 22–24h for Gen Z; post 15–60 minutes before the peak and test for 7–14 days (Huỳnh Quốc Cường, 31-03-2025; Ecomobi, 30-05-2026).
- Sale days to plan around: 9.9, 10.10, 11.11, 12.12 and the 6-week Tết season (67,700 tỷ VND spent on Shopee + TikTok Shop, 15-12-2025 to 25-01-2026, Metric).
- Language: Vietnamese first, foreign text smaller and below (C12). No data found on accent or diacritics in captions (uncertain).
- Formats: viral diaper "mass tests" (e.g. 60 lines) drew about 2M views but experts called them unscientific and sometimes used to run rivals down (Thanh Niên, 06-05-2025); comparisons need legal proof. TikTok Vietnam says in-depth videos earn 171× the total watch time and quality content up to 73% more views (Creator Summit, 21-08-2026, method not given).
- Commissions on Southeast Asian marketplaces run 4–13%, highest for beauty (Impact.com × Cube Asia, n>2,400, 19-07-2025).

---

## 4. Compliance and suppression risks

| # | Risk | Rule (article / policy) | Consequence | What we do |
|---|---|---|---|---|
| 1 | Commercial content without the TikTok toggle | Community Guidelines, Commercial Disclosure (2025: FYF-ineligible; 2026 text: "reduce its visibility"); Business Help: 24 h to add it after detection | Lost FYF reach; repeated: posting restriction or ban | Toggle on every affiliate post |
| 2 | No notice "before and during" the ad | Luật 75/2025 Art. 15a.3.b; Art. 23.2.đ (social users must mark ads) | 40–60M (incomplete), 60–80M (none) VND, ND 87/2026 Art. 51; online ad without clear mark 30–40M (Art. 56) | Label in caption line 1–2, chip 0.0 s to end |
| 3 | Presenting a product not used or understood | Luật 75/2025 Art. 15a.3.a | 80–100M VND (ND 87 Art. 51) | Partner voice; facts from brief/label only; no "mình dùng" unless true |
| 4 | Not verifying advertiser papers | Art. 15a.3.a; Art. 20.4 | 40–60M VND | Research lists the papers; Content stops if missing |
| 5 | 24-hour takedown request ignored | ND 342/2025 Art. 18.2; ND 147/2024 | 50–60M VND (ND 87 Art. 56) | Owner removes on request (owner process) |
| 6 | TPCN without approved ad content, missing phrase or disclaimer, patient stories | ND 15/2018 Art. 26–27; ND 342 Art. 5; approvals by provincial People's Committees from 01-07-2026 (NQ 21/2026) | 30–40M (no approval), 5–15M (missing wording), 20–30M (patient opinions) VND | Approved claims only; exact wording (C8) |
| 7 | Disease claims on non-drugs | ND 87/2026 Art. 69.4.a | 30–40M VND | No "phòng, chữa, điều trị, giảm nhẹ bệnh" |
| 8 | Cosmetics that look like drugs, no notification, doctors | ND 342 Art. 4; ND 87 Art. 70 | 15–40M VND | Notification holder named; no medical people |
| 9 | Formula for under 24 months, supplements for under 6 months, bottles, teats | Luật QC Art. 7.4; ND 87 Art. 49.1.c; TikTok BC Policy; TikTok Shop VN | 50–70M VND; TikTok removal | Never, including replies and DMs |
| 10 | Medical devices, weight loss, teeth whitening, hair growth, medicinal cosmetics as branded content | TikTok Branded Content Policy (in force 31-08-2026); weight-loss products are also "regulated substances" in the Community Guidelines | Removal or restriction | Category gate stops the run |
| 11 | Vitamin supplements without a TikTok One brand invitation | TikTok Branded Content Policy, restricted industries (VN: 18+, market only) | Restriction or removal | Owner confirms invitation, or skip TikTok for that product (uncertain whether it binds every TPCN) |
| 12 | Superlatives and comparisons without proof | Luật QC Art. 8.11, 8.10 | 10–20M / 40–60M VND | Proof or drop |
| 13 | Children: identifiable child, child selling, child image for views, revealing clothing | Luật Trẻ em Art. 6.11; Luật 91/2025 Art. 24.2; ND 98/2026; Community Guidelines (adult-run accounts; infant-nudity wording changed, uncertain); TikTok Shop VN | 40–50M VND (ND 98, via press); FYF-ineligible; Shop points up to 40 | V8 |
| 14 | Unlabelled realistic AI (people, scenes or voice); AI imitating a real person; erasing labels | Luật 134/2025 Art. 7.2.b, 7.5, 11.3–11.4; ND 142/2026 (label before or at viewing); TikTok AIGC rules | Removal; TikTok Shop VN points (20 non-disclosure, 40 impersonation) | Label by hand + toggle; no AI customers |
| 15 | Fake AI results or AI sad stories | TikTok Shop VN AIGC (27-08-2026) | Misleading-content violation | No AI "after", no invented stories |
| 16 | Unoriginal or repetitive content | Community Guidelines (FYF-ineligible); TikTok Shop VN Unoriginal Content and CPL | FYF-ineligible; 7-videos-in-7-days cap; account FYF-ineligible if frequent | Original edits; distinct variants (E7) |
| 17 | Engagement bait, fake engagement | FYF standards ("like-for-like", false incentives); Integrity and Authenticity | FYF-ineligible; restrictions | Real questions only; no seeding accounts |
| 18 | Off-platform purchase push | Community Guidelines LIVE section; TikTok Shop VN Content Policy | Reduced visibility (scope for videos uncertain) | Soft CTA; no spoken URL |
| 19 | Health misinformation; misread studies | FYF standards (moderate-harm health misinformation; misrepresenting authoritative sources) | FYF-ineligible | Claims from brief/label only |
| 20 | Before/after, body image | FYF standards (cosmetic surgery); BC Policy (negative body image, exploiting insecurities); TikTok Shop (time compression) | FYF-ineligible; removal | V9 |
| 21 | Unclear Vietnamese, teencode; foreign language larger than Vietnamese | Luật 75/2025 Art. 18.1a (cited by the Facebook/Threads leads); ND 87/2026 Art. 52 | 5–10M VND | C12 |
| 21b | Warning text smaller than the ad's text, or read faster | Luật 75/2025 Art. 19.2 | 10–20M VND (ND 87 Art. 53.1) | E10: own card at caption size |
| 22 | Influencer not announcing sponsorship (consumer law) | Luật 19/2023/QH15 Art. 22.3; jointly liable unless they checked | 20–30M VND under ND 98/2020 as amended (article unverified) | Same label covers it |
| 23 | Affiliate duties in e-commerce law | Luật 122/2025/QH15 Art. 26 (in force 01-07-2026): give identity, remove links on request, refuse unlawful content | — | Owner keeps identity details ready |
| 24 | Scripted false claims at scale | Bộ luật Hình sự Art. 198: the Kera candy case gave three KOLs 2 years in prison (19-11-2025) | Criminal liability | Never script a claim the papers don't support |

Corrections to the team's baseline found on the way: the consumer-protection law is **Luật 19/2023/QH15** (not 59/2023); the advertising decree is **ND 342/2025** (in force 15-02-2026, repealing ND 181/2013 and ND 70/2021); the penalty decree is **ND 87/2026** (in force 15-05-2026, repealing ND 38/2021); the AI Law **134/2025/QH15, in force 01-03-2026**, is confirmed, with **ND 142/2026** in force 01-05-2026. No fixed word is mandated for the ad mark (Art. 23.2.a allows words, numbers, symbols, images or sound); "Quảng cáo" stays as the house choice.

---

## 5. Myths

| Myth | What the evidence says | Source · evidence |
|---|---|---|
| "#fyp / #xuhuong pushes you to the For You feed" | TikTok recommends "2 to 3 relevant hashtags" and says long hashtag lists "can actually work against you". No positive #fyp effect in a 3,000-video vendor set; stacked trending tags did not predict trending in 300k videos. The 5-tag cap is reported, not official. | Creator Academy (19-08-2026) · official; FYPNow (19-06-2026) · study (vendor); Klug et al., ACM WebSci 2021 · study |
| "I'm shadowbanned" | TikTok uses stated post-level and account-level "ineligible for recommendation" notices with appeal; Account check scans the last 30 posts. "If a video isn't getting many views, it also doesn't necessarily mean it broke a rule." | Help Center "Content violations and bans"; Creator Academy "Account check" (17-06-2026); FYF standards (2026) · official |
| "The first hour decides everything" | No official seed-pool or first-hour rule. Views surge in days 1–5; average life 20–30 days; 96% of reach within 10 days; videos over 30 days old still earn 27.6% of top-video revenue. TikTok: judge direction over 4 weeks. | Transparency Center; Creator Academy (16-07-2026) · official; Socialinsider (23-10-2025); Metricool (12-05-2026); MediaLabs (02-10-2026) · study |
| "Delete flops and repost" | "Deleted videos stop receiving traffic"; "Deleting your violative content does not remove the violation"; reposting your own video counts as unoriginal on TikTok Shop. Leave it up or set it private. | Creator Academy "Diagnose traffic issues" (16-07-2026); Help Center; TikTok Shop VN Unoriginal Content (22-09-2026) · official |
| "Post 3–5 videos a day" | TikTok's own advice is "Post more often!" but also "Frequency … doesn't fix a hook problem". Data: the biggest per-post gain is from 1 to 2–5 posts a week; more posting raises the odds of an outlier, not typical views; brands posting fewer than 6 times a week had 93% higher engagement. On TikTok Shop VN, volume of near-identical videos triggers the posting limit. | Creator Academy (2026) · official; Buffer (11.4M posts, 08-10-2025) · study; Dash Social (H1 2026) · study |
| "There is one best time to post" | Large studies contradict each other (Sprout avoids weekends; Buffer and Hootsuite rate Saturday highly). | Sprout (31-03-2026), Buffer (2026), Hootsuite (19-11-2025) · study |
| "Nuôi nick (warm up a new account) for weeks" | No platform publishes a warm-up period; follower count is not a direct ranking factor; warm-up software that cross-engages is fake engagement. | FastClip (2026), NoobClaw (17-09-2026) · practitioner; TikTok explainer (2020) · official |
| "Ride every trending sound within 48–72 h" | The window is unsourced; trending-sound videos sold 0.76× per view; for commercial posts only CML tracks are usable anyway. | MediaLabs (01-10-2026) · study; TikTok Shop VN music rule · official |
| "Hit 70% completion or the video dies" | No TikTok source for completion gates; the benchmarks in `retention-math.md` are unsourced creator estimates. | FastClip (04-10-2026) · practitioner; FYF standards · official |
| "Longer is always better" (or shorter) | Engagement by length is U-shaped (lowest at 30–45 s, 4.20%); views peak at 120–180 s; the viral tier's median length was 41 s in a small scrape. | Socialinsider (21-08-2026) · study; OpusClip (17-04-2026) · study (small) |
| "The AI label or the ad label kills reach" | "Turning on the AI-generated content setting won't affect the distribution of your video" (also on the Vietnamese Help Center page); disclosure of branded content showed "no performance difference" (TikTok test, nearly 2 million videos, 2023). Audience reaction is a separate question: 31% of TikTok users say they would like content less if AI-made, 24% more. | TikTok Help Center EN/VI (undated); TikTok Business Help (undated) · official; GWI via eMarketer (19-11-2025) · study |
| "Creator Rewards: make it 60 s+ to get paid" | The Creator Rewards Program is open only in the US, UK, Germany, Japan, South Korea, France, Mexico and Brazil; sponsored posts don't qualify anyway. | Creator Academy (11-09-2026) · official |
| "88% of TikTok users watch with sound on" | The 88% is "sound is vital/essential" (Kantar 2021–22); the 93% is "spend time on the platform with sound on" (2022). No 2024–2026 sound-on study found. | TikTok for Business (08-06-2021); Creative Center (28-11-2022) · official-commissioned |
| "Switch to a Creator account to use trending sounds" | For any post with the commercial toggle on, outside music is not covered for commercial use; product-link videos can only pick CML songs. The imported skill's advice does not apply to our posts. | TikTok Support "Commercial use of music"; TikTok Shop VN · official |
| "TikTok boosts shop content" | No official source. The official rule found is the reverse: off-platform purchase pushes are down-ranked in Shop markets. | Community Guidelines (13-09-2025) · official |

---

## 6. Sources (date = publication or "last updated"; undated pages accessed 19–20/10/2026)

**TikTok official**
- Community Guidelines: Regulated Goods, Services and Commercial Activities; Accounts and Features; Integrity and Authenticity; Youth Safety (released 14-08-2025, in force 13-09-2025) · tiktok.com/community-guidelines/en/
- For You feed Eligibility Standards (released 17-04-2024, in force 17-05-2024) · tiktok.com/community-guidelines/en/fyf-standards
- Branded Content Policy (published 04-08-2026, in force 31-08-2026) · tiktok.com/legal/page/global/bc-policy/en
- Commercial use of music (undated) · support.tiktok.com/en/business-and-creator/creator-and-business-accounts/commercial-use-of-music-on-tiktok
- How to use the Commercial Music Library (updated 07-2026) · ads.tiktok.com/help/article/how-to-use-the-commercial-music-library
- CML user terms (undated) · tiktok.com/legal/page/global/commercial-music-library-user-terms/en
- AI-generated content (undated) · support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
- Newsroom: More ways to spot, shape and understand AI-generated content (24-11-2025); Community Guidelines update (22-04-2024)
- Promoting a brand, product or service / commercial content disclosure (undated) · support.tiktok.com; ads.tiktok.com/help
- TikTok Auction In-Feed Ads and safe-zone templates (help updated 06-2026; template files 04-2025 and 2021) · ads.tiktok.com/help/article/tiktok-auction-in-feed-ads
- Creative best practices for performance ads (updated 06-2025) · ads.tiktok.com/help/article/creative-best-practices
- SMB Creative Playbook 2025 · ads.tiktok.com/business/library/TikTok_SMB_Creative_Playbook_2025.pdf
- Creative Codes blog (undated); 9 creative tips (21-10-2020); Power Creative Elements (28-11-2022); Kantar sound report (08-06-2021)
- TikTok Next 2026 Trend Report (01-2026) · ads.tiktok.com/business/library/TikTok_Next_2026_Trend_Report.pdf
- TikTok × Accenture Shoppertainment APAC (23-01-2024) · newsroom.tiktok.com/en-sg/apac-consumer-report
- TikTok Shop Vietnam Summit 2026 (28-07-2026) · newsroom.tiktok.com/tiktok-shop-summit-vietnam-2026?lang=vi-VN
- TikTok Shop VN Seller University (seller-vn.tiktok.com/university): Content Posting Limit (24-08-2026, id 5393782430680848) · Content Policy (17-03-2026, id 6837773789480706) · Non-Interactive Content (undated, id 10010864) · Creator Health Rating (undated/25-09-2026, id 5320538579699457) · Exaggerated claims (29-06-2025, id 756088748623617) · AIGC (27-08-2026, id 6832782790018833) · Music for product-link videos (undated, id 6837780084770561) · Unoriginal content (22-09-2026, id 6837791128880898) · Ad confirmation for livestreams (01-07-2026, id 8831988245645057) · Restricted categories (undated, id 6837787798570754) · Creator requirements (17-07-2026, id 6837793229817601) · Identity and tax (22-07-2026, id 6837838528808705) · Affiliate plan rules (10-10-2025, id 8303200054691586)
- TikTok Seller University US (seller-us.tiktok.com/university): product in the first frame (23-10-2025) · High-quality videos and LIVEs (17-09-2026) · Content Policy (09-10-2026) · AIGC (02-09-2026) · Minors (04-08-2026) · Shoppable video tips (11-06-2025) · Hook guidelines (20-05-2026)
- TikTok Shop VN seller page: "93% người dùng di động" (internal data 04-2025) · seller.tiktok.com/vn
- TikTok EU Code of Conduct on Disinformation report, QRE 19.1.1, recommender parameters (03-2026, H2 2025 data) · disinfocode.eu/reports/tiktok/8
- Transparency Center, "Introduction to the TikTok recommendation system" (undated) · tiktok.com/transparency/en/recommendation-system
- Help Center: "How TikTok recommends content"; "How TikTok Shop recommends content"; "Content violations and bans"; "Why is my account not being recommended?"; "AI-generated content" (EN and VI) (all undated)
- Business Help: "About the content disclosure setting for creators" (undated; cites a 2023 TikTok Marketing Science test in ID and PK)
- Creator Academy (tiktok.com/creator-academy): The For You feed (19-08-2026) · Search, and "Getting discovered with Search" (19-08-2026) · Search Analytics (19-08-2026) · Using analytics (14-10-2026) · Diagnose traffic issues (16-07-2026) · Posting cadence for publishers (06-07-2026) · Elements of a TikTok video (19-08-2026) · Build a repeatable format (19-08-2026) · Posting routine (19-08-2026) · Avoid common creation mistakes (19-08-2026) · Account check (17-06-2026) · Creator Rewards Program (11-09-2026) · Photo posting (03-07-2026)
- Content Posting API reference (updated 24-08-2026) · developers.tiktok.com
- Community Guidelines version released 25-08-2026, in force 24-09-2026 (read live by our helper at tiktok.com/safety/en/policies-and-engagement/; cached copies show the 14-08-2025 version)
- Newsroom: TikTok World 2025 (searches +40%); For You feed controls (03-06-2025); Creator Search Insights, Vietnamese (undated); Creator Rewards Program (18-03-2024)

**Vietnamese law (primary texts read via thuvienphapluat.vn, vbpl.vn, congbao/chinhphu.vn, luatvietnam.vn)**
- Luật 75/2025/QH15 amending the Advertising Law (passed 16-06-2025, in force 01-01-2026)
- ND 342/2025/NĐ-CP guiding the Advertising Law (26-12-2025, in force 15-02-2026)
- ND 87/2026/NĐ-CP on advertising penalties (27-03-2026, in force 15-05-2026)
- ND 15/2018/NĐ-CP on food safety, Art. 26–27; NQ 21/2026/NQ-CP (29-04-2026; TPCN ad approvals by provincial People's Committees from 01-07-2026, via Nhân Dân 06-05-2026)
- Luật 134/2025/QH15 on Artificial Intelligence (passed 10-12-2025, in force 01-03-2026); ND 142/2026/NĐ-CP (30-04-2026, in force 01-05-2026; seen as a summary in lsvn.vn, 12-05-2026)
- Luật 19/2023/QH15 on Consumer Protection (in force 01-07-2024); ND 55/2024/NĐ-CP (in force 01-07-2024)
- Luật 122/2025/QH15 on E-commerce (in force 01-07-2026); ND 248/2026/NĐ-CP (press only)
- ND 147/2024/NĐ-CP on internet services (in force 25-12-2024)
- Luật 91/2025/QH15 on Personal Data Protection (in force 01-01-2026); ND 356/2025/NĐ-CP
- Luật Trẻ em 102/2016/QH13 Art. 6.11; ND 98/2026/NĐ-CP Art. 24 (via VTC News, 17-05-2026)
- Kera candy verdict, HCMC People's Court (19-11-2025, via VOH 20-11-2025)

**Studies and data**
- MediaLabs Research × Coherence: The first second; Audio and tone; Openings that sell; Calls to action that sell; Creator on camera; AI video on TikTok Shop; Category: Baby & Maternity (01-10-2026); Video shelf life (02-10-2026) · medialabs-co.com/research
- MuseOn, "Hooked or skipped" (07-2026) · museon.ai/blog/hooked-or-skipped
- Buffer: Longer TikToks get more views (17-03-2025); How often to post on TikTok (08-10-2025); Best time to post (2026)
- Socialinsider: TikTok benchmarks (22-04-2026); video statistics (21-08-2026); length study (10-07-2026, updated 19-10-2026); virality insights (23-10-2025)
- Tubular Labs via The Measure (06-06-2025) · OpusClip scrape and hook study (17-04-2026), editing features (03-04-2026)
- Sprout Social best times (31-03-2026) · Hootsuite best time (19-11-2025) · Dash Social benchmarks (H1 2026) · Rival IQ / Quid 2026 benchmarks (05-03-2026) · Metricool TikTok study (12-05-2026)
- Adobe Express, TikTok as a search engine (17-02-2026) · GWI via eMarketer (19-11-2025)
- Steel, Schirmer, Ruths & Pfeffer, arXiv 2504.13279 (2025) · Dost & Huang, Marketing Trends Congress (2026) · Bai et al., International Journal of Information Management vol. 85 (12-2025) · Coupé et al., Science Advances (09-2019) · Klug et al., ACM WebSci (2021)
- FYPNow hashtags (19-06-2026, vendor) · The Content Labs captions (21-04-2026, vendor) · Krevio Thailand posting times (03-05-2026, vendor) · Fanpage Karma carousel vs video (~06-2025)
- DataReportal Digital 2026 Vietnam (08-11-2025) · YouNet ECI e-commerce reports (16-03-2026; 10-08-2026) · Metric (mẹ & bé, 22-12-2025 and 26-12-2025; e-reports undated; H1 2026 via Việt Báo 25-07-2026) · Q&Me (apps 12-04-2025; reviews undated; GMV via The Investor 03-06-2026) · Sapo × Kalodata Q2/2026 (18-09-2026) · Cimigo mothers (17-09-2025) · The Parentinc Digital Mom Survey 2025 via Brands Vietnam (19-04-2025) · Impact.com × Cube Asia via Kompas (19-07-2025) · DoubleVerify via VietNamNet (18-12-2025) · AnyMind × InQognito via Brands Vietnam (13-11-2025)

**Journalism**
- TechCrunch, TikTok's new guidelines (15-08-2025) · Social Media Today, five-hashtag limit (17-08-2025) · Search Engine Land (18-08-2025) · NYT "TikTok Algo 101" via Boston.com (12-2021) · Thanh Niên, diaper review tests (06-05-2025) · VTV, social commerce (27-09-2025)

**Practitioner (Vietnam)**
- Quan Phan, 100 hooks Mẹ & Bé (19-12-2025) · AdCentral review scripts (updated) · TikAffiliate hook formulas (21-07-2026) and before/after (30-07-2026) · Huỳnh Quốc Cường, affiliate for beginners (17-07-2026) and posting times (31-03-2025) · Height Media, soft-sell scripts (07-01-2026) · DICloak (21-05-2026) · Trần Công Thắng, SEO TikTok 2026 (15-02-2026) · Ecomobi posting times (30-05-2026) · VNVO Studio accents (29-04-2025) · SubsVid AI voices (01-09-2026) · Allymatic Academy (2026) · FastClip myths (04-10-2026) · NoobClaw (17-09-2026)

**Practitioner (other)**
- Kallaway, LinkedIn (10-06-2026) · Sonar Seed (09-04-2026) · Moras faceless vs face (26-08-2026) · Blitzcut captions (21-05-2026) · AIVidGenie sound design (2023) · MediaStrategyLab loudness (undated) · Daily Intel Service AI voice (13-05-2026)

**Could not verify (left open)**
- The live 25-08-2026 Community Guidelines text: our helper read it in a browser; cached copies show 2025. In particular, whether infant implied nudity under 4 is now "allowed" (2024 list: FYF-ineligible), and whether undisclosed commercial content is "reduced" or "FYF-ineligible" (the 2026 text says both in different sections).
- Whether the 5-hashtag cap is still enforced; TikTok never confirmed it.
- How the "Others searched for" links are generated (no official page).
- Whether "reduce visibility of off-platform purchase content" applies to short videos as well as LIVE.
- Whether the Branded Content Policy's vitamin-supplement restriction binds every Vietnamese TPCN, and how it interacts with TikTok Shop listings.
- Any Vietnam study on video length, posting times, accent or caption diacritics.
- The full text of ND 142/2026 and ND 248/2026; any penalty for an unlabelled AI video.
- Whether Higgsfield outputs carry C2PA data (test one upload).
- Shoppable photo carousels for Vietnamese affiliates; a comment-to-DM trigger in Vietnam (vendor claim only).

---

## Appendix A. Where each finding lands in the 4 TikTok manuals

| Finding | 01 Research | 02 Content | 03 Video Director | 04 Edit Video |
|---|---|---|---|---|
| Category gate (BC Policy, special products) | §5 + playbook R1 | §7 regulated categories | — | — |
| Disclosure before and during; name the product | §5 disclosure | §3 disclosure, playbook C7 | — | playbook E9 |
| First second: face/hands + product + text | playbook R2 | §4 hook | §"The first 3 seconds" (product by 3–5 s → frame 1), done checklist | QA "frame 1" |
| Opener, audio and tone scoring | playbook R2–R3 | playbook C1, C4 | voice direction | — |
| Human voice over trending sound | §4 sounds | §3 sound | voice and music direction | music delivery |
| Retention numbers; soft CTA 5–15 s | — | playbook C6 | — | playbook E5 |
| Anti-spam (TTS, near-identical, price-only, mass AI) | playbook R5 | playbook | playbook V2, V5 | playbook E7 |
| Off-platform link risk | §4 link placement | §3 link | — | `tiktok.txt` link line |
| Children and infant nudity | §5 children | §7 children | playbook V8 | — |
| Search, hashtags, #fyp | §4 search keywords | §3 (confirms) | — | — |
| Safe zone: CTA band above y 1260, left of x 780 below y 840 | — | video-brief layout | safe zones (identical) | safe zones (identical) |
| Baselines, video age, posting times, offer structure | playbook R4, R7, R8 | — | — | — |
| TPCN wording ("và"), warnings at same size and speed | — | §7, playbook C8 | warning card in the safe-zone block (identical) | warning card in the safe-zone block (identical), playbook E10 |
| Banned words, clear Vietnamese, language law | playbook R12 | playbook C9, C12 | — | — |
| Real product anchors AI footage; text off the product | playbook R10 | — | playbook V2, V10 | playbook E3 |
| Custom voice, speech rate, accent | — | — | voice direction, playbook V5–V7 | — |
| AI label by hand from frame 1, realistic AI voice included | §5 AI label | §7 AI | edit-package AI line | playbook E6, `tiktok.txt` AI line |
| Official signals (watch time, saves, similarity check), search relevance, account status | §"Proof of reach", playbook | §3 SEO | — | — |
| Music Usage Confirmation; CML 1M songs | §4 sounds (fix "renders without music") | — | — | playbook E8, `tiktok.txt` |
| Length: keep 20–35 s, longer cut as owner test | — | playbook C13 | — | — |

**Imported skills and references that now conflict (not edited; the manuals win):**
- `02-content/tiktok/.claude/skills/viral-tiktok-content/`: completion gates in `retention-math.md` are unsourced; the 48–72 h sound window is unsourced; "Business account → switch to Creator for trending sounds" does not apply to commercial posts; "product on screen by second 6" becomes frame 1; CML size ~150k becomes ~1 million; Creator Rewards details are not available in Vietnam.
- `02-content/.claude/skills/tiktok-script-writer/`: "40% watch with no sound" is unsourced (TikTok's own figure: "Over 30% of TikTok survey respondents … watch videos on mute", Creator Academy 19-08-2026); its FTC "#ad" rules are replaced by the House label.
- `02-content/tiktok/references/tiktok-shop-kai.md`: "click the orange cart" applies only to TikTok Shop; FOMO lines must be true (it says so).
- the studio's external-source notes (not shipped): "~40% of Gen Z search TikTok/IG over Google" is undated; Adobe's 2026 survey found 49% of US respondents used TikTok as a search engine but 89% of Gen Z prefer Google.
