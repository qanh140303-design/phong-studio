> **Adapted for phong-studio (2026-12-02)** from the studio's viral research `_nghien-cuu-viral/facebook.md` (2025-2026 sources inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Facebook: what makes content spread and convert (2025–2026), for the Vietnam affiliate team

Research date: 19-10-2026. Author: Facebook research lead (phase 1, research only; no manual was edited).
Scope: product-agnostic template for mother-and-baby, family, health and beauty products sold through a partner store link, posted by the owner on Facebook in Vietnam.

**How to read this file**
- Every tip is tagged by what it does to the current team manuals: **[NEW]** not in our manuals yet · **[UPDATE]** changes or corrects a current rule · **[CONFIRMS]** a current rule, now backed by a dated source.
- Evidence strength: **official** (Meta's own docs, Vietnamese law) · **study** (large datasets from analytics firms or research agencies) · **practitioner** (agency or tool-vendor guides, consistent across several) · **anecdote** (single case or opinion). "Inference" means we connected an official signal to a tactic ourselves; Meta did not state the tactic.
- Dates are DD-MM-YYYY. "Checked 19-10-2026" means the page shows no date and we read it today.
- Research limits: the shared web-search budget ran out near the end. Items we could not re-verify are marked **(unverified)**. Two official pages could not be opened (Facebook's Page link-limit help article, Decree 342/2025/NĐ-CP full text); what we say about them comes from consistent secondary reports and is marked.

---

## 1. Summary: the 10 highest-impact tips

1. **Re-plan how the link gets in front of people. [UPDATE]** Since Meta One launched (15-09-2026), Pages caught in Meta's test can put external links in only **2 organic posts or comments per month**; links in comments now count, and extra links go out as plain, unclickable text. Exempt: links via Facebook's own affiliate partnerships, links to Meta apps, ads, and more links under a post that already used its quota. **For a Shopee partner link, the native Facebook × Shopee affiliate banner (live in Vietnam since 22-10-2025) is now the first choice**: one product per post or Reel, product visible, Reel longer than 10 s, posted natively on Facebook. Pinned-comment links become plan B for Pages, used on purpose. (official + practitioner; §2 C5, §4)
2. **Make it ours, never a re-up. [UPDATE]** Meta's originality guidelines (13-03-2026): content "filmed or produced directly by" the Page owner is original; re-uploads and "low-value changes" (borders, inserted captions, speed changes) are deprioritized, and accounts that mostly post such content can become non-recommendable and demonetized. Store photos and clips may be ingredients in a new story with our own voice, never the whole video. (official; V3)
3. **Build for sends, saves and screenshots, not likes. [NEW]** Meta's recommendation system for unconnected Feed content predicts sharing, **private sharing via Messenger and WhatsApp**, and **screenshots**; since 07-10-2025 saves also feed Reels recommendations. Checklists, "cách chọn" guides, size and age tables and price-per-use maths are what people send to a partner or screenshot. (official + inference; R1, C1)
4. **Stay recommendable: the caption must be about the media. [NEW]** Facebook's Recommendation Guidelines list "long captions unrelated to the core content", unoriginal content, coordinated comment networks, posts selling weight-loss products and content promoting cosmetic surgery as **ineligible for recommendation**, and accounts that repeat them can lose recommendation eligibility. Long story captions are fine when the story is the content. (official; C2, §4)
5. **Ask for stories, not keywords. [UPDATE]** Meta defines engagement bait as posts that "explicitly request engagement (such as votes, shares, comments, tags, likes…)" outside a specific call to action. "Comment 'CÓ' để nhận link" is at best ambiguous. Meta's Feed explainer lists **average comment length** and **comment relevance to the topic** as inputs, so a real question that draws a short story ("Bé nhà mình hồi mấy tháng thì…?") works with the system, not against it. (official + inference; C4)
6. **Use Meta's own Reels creative levers. [NEW]** Meta + Toluna (published 12-2025; ~100 ads, 65+ variables, 4 markets): for direct-response ads, showing the product more than once → 2.7× more likely to be top-20% for purchase intent; adding USPs/context → 5.3×; brand presence kept ≤25% of the runtime → 4.8×; speech + music → 2.1×; a CTA said or shown → 1.9×; native emoji → 2.5×; an audio + visual hook → 1.5×. (official-sponsored study; V1, E3)
7. **Vietnamese law sets the label and disclaimer mechanics. [UPDATE]** Luật 75/2025/QH15 (in force 01-01-2026): influencers must announce the ad "ngay trước và trong khi" advertising (Art. 15a.3b) and must not introduce products they have not used or do not clearly understand (15a.3a); social-network users must mark ads or sponsored content (Art. 23.2đ); required warnings must be **no smaller than the ad's other text, in a contrasting colour, and read at the same speed and volume as the rest** (Art. 19.2); ad wording must be clear, proper Vietnamese (Art. 18.1a); comparative claims need legal proof (Art. 8.10). (official; §4)
8. **Label realistic AI voice, not only AI faces. [UPDATE]** Meta requires self-disclosure for organic content with "photorealistic video **or realistic-sounding audio**" that was digitally created or altered, and may penalise missing labels. A realistic TTS voiceover therefore needs "AI info" even when it never says "mình". Vietnam's AI Law (134/2025/QH15, from 01-03-2026, Art. 11.4) requires a label when AI simulates a real person's appearance or voice or recreates real events. (official; V8, §4)
9. **Groups: real names, value first, measured cadence. [NEW]** Keep the useful parts of the Vietnamese seeding playbook (groups >5,000 members, >10 approved posts/day, an active admin, rules that allow it; 1–2 posts/week/group, 3–5 days apart, max 2 groups/day; reply within 2–4 h) and drop its persona accounts, customer-style reviews and staged threads: Meta excludes coordinated comment networks from recommendations, and the law treats undisclosed reviews as ads. Native affiliate banners do not work in Groups. (official + practitioner; §3)
10. **Treat length and posting time as tests, not rules. [UPDATE]** Meta (07-10-2025): Reels over 1 minute are >50% of Facebook watch time; Socialinsider (2025–2026 data) finds Facebook Reels engagement rising up to 120–180 s. Posting-time studies disagree with each other (Buffer: weekday mornings; Sprout: Tue–Wed 12–8 p.m.). Keep 20–40 s as the default, test a 60–120 s story cut, test two Vietnamese windows, and log results in the tracker. Fresh posts get a push (Meta: 50% more same-day Reels surfaced). (official + study; V5, §3)

---

## 2. Tips by agent role

### A. nghien-cuu · Research: signals to look for

**R1. Score share-, send- and save-worthiness, not just reactions. [NEW]**
- Tip: For each candidate post record shares ÷ reactions and note whether the content is something people forward or keep (checklist, comparison, how-to, price maths, age/size chart). Flag "high shares, few comments" posts: they are often being sent privately.
- Why: Meta's unconnected-Feed recommender predicts sharing, private sharing via Messenger and WhatsApp, and screenshots; Meta said in 10-2025 that saves now tune Reels recommendations. Likes are only one of many predictions.
- Apply: Add a "share/send pattern" line per pick in the competitor sheet; prefer patterns built to be forwarded.
- Source: Meta Transparency Center, Facebook Feed Recommendations AI system (updated 24-06-2026); Meta Reels update via Social Media Today and BetaNews (07/08-10-2025).
- Evidence: official (signals) + inference (the metric).

**R2. Read the comments for length and topic, not only counts. [NEW]**
- Tip: Note the share of comments that are real stories or questions (more than a few words, on topic) versus one-word or tag comments. A post full of "có" or tags is often bait-driven.
- Why: Meta's Feed explainer lists "average comment length" and "comment relevance to the topic" among inputs, and the Recommendation Guidelines exclude content boosted by coordinated comment networks.
- Apply: Add "story-comment share" to the proof block; keep the existing buying-intent share.
- Source: Meta Transparency Center, Facebook Feed AI system (updated 06-10-2026); Facebook Help Center, Recommendation Guidelines (checked 19-10-2026).
- Evidence: official + inference.

**R3. Note how the winner gets the click: native affiliate banner, comment link, inbox, or bio. [NEW]**
- Tip: Record whether rival posts use Facebook's native affiliate product banner (Shopee and other partners), a link in the caption, a link comment, Messenger/Zalo, or nothing. Note whether comment links are clickable or have turned into plain text.
- Why: Shopee joined Facebook Affiliate Partnerships in Vietnam on 22-10-2025 (product tag + banner on posts and Reels). Since 15-09-2026 some Pages are limited to 2 link posts or comments a month, and links over the limit show as plain text.
- Apply: Extend Research §4 "Link placement" with these options and their observed frequency.
- Source: VietNamNet and CafeBiz on the Shopee × Meta launch (22-10-2025); Meta One plans (Meta Help Center, checked 19-10-2026); Sprout Social support note (01-10-2026); We Are Main Street (07-10-2026).
- Evidence: official (Meta One page, Shopee press release) + practitioner (limit details).

**R4. Ask the owner two account facts before Content plans the link. [NEW]**
- Tip: In section 1, record (from the owner, since agents never log in): does the owner's Page or professional profile show a monthly link-limit notice, and is it linked to a Shopee Affiliate (or other partner) account in Facebook's affiliate partnerships?
- Why: The answer decides whether the post uses the native banner, a pinned comment, or both (§2 C5). Rollout of the link limit is not uniform.
- Apply: Two yes/no fields under "Sources & coverage".
- Source: Meta One plans page (checked 19-10-2026); Stellar Media and Third Street Digital reports on the Page link test (10-2026); CafeBiz (22-10-2025).
- Evidence: official + practitioner.

**R5. Check originality before recommending a pattern. [CONFIRMS + UPDATE]**
- Tip: Flag winners that are re-uploads, watch-along reactions, stitched compilations or narration over someone else's footage; prefer winners whose maker filmed or produced the content.
- Why: Meta's 13-03-2026 guidelines deprioritize exactly these; repeat posting can make an account non-recommendable. A winner that grew on borrowed footage is a weak model for us.
- Apply: Add "original / remix-with-value / re-up" to each pick.
- Source: Meta Newsroom, "Rewarding Original Creators on Facebook" (13-03-2026); TechCrunch (13-03-2026).
- Evidence: official.

**R6. Use the owner's Page size to choose which format to copy. [NEW]**
- Tip: In "How to choose", weight formats by the owner's follower tier. Socialinsider's Jan–Sep 2026 data: albums lead engagement for 1–5K-follower brands, status (text) posts for 5–50K, Reels above 50K; Reels get roughly 4–6× more views than other formats at every size.
- Why: A pattern that wins for a 500K Page may not be the best first move for a small affiliate Page; Reels remain the reach format.
- Apply: Note the tier next to each pick and say which job it does (reach = Reel; engagement on a small Page = album or text story).
- Source: Socialinsider, "What to post on social media in 2026" (15-10-2026; 36.8M Facebook posts, Jan–Sep 2026).
- Evidence: study (brand Pages; engagement by followers).

**R7. Capture freshness and timing as data, not lore. [CONFIRMS]**
- Tip: Keep logging post timestamps (+07) and the date checked; note how old a Reel was when it peaked if visible.
- Why: Meta said its Reels recommender surfaces 50% more Reels published the same day; large studies disagree on the "best" hour (see §3).
- Apply: As today; add the follower tier and format so the tracker can learn per niche.
- Source: Meta via TechCrunch (07-10-2025); Buffer (19-10-2026); Sprout Social (31-03-2026).
- Evidence: official + study.

**R8. Group research uses thresholds and rules, from public groups only. [NEW]**
- Tip: For each candidate group record member count, approved posts per day, whether admins are active, the promo rules (bans, "chợ phiên" days, approval), whether anonymous/nickname posting is on, and whether links are allowed.
- Why: The Vietnamese seeding playbook uses >5,000 members, >10 approved posts/day, active admins and rules that allow sharing as the bar; Facebook added group nicknames (11-2025), which matters when judging how honest a group's "reviews" are.
- Apply: A short group table for Content; customer words stay aggregated and anonymous.
- Source: minhnv0807/ai-business-skills, 38-seeding-plan (VN, 2026); TechCrunch on group nicknames (24-11-2025).
- Evidence: practitioner + official-reported.

**R9. Flag the new bait shapes, not only "comment CÓ". [UPDATE]**
- Tip: Flag "tag 3 mẹ", "share về tường để nhận…", "thả tim nếu…", "bình chọn A/B" (when used just to farm votes) and comment-keyword CTAs as organic risks.
- Why: Meta's definition covers votes, shares, comments, tags, likes and reactions requested for purposes other than a specific call to action.
- Apply: Put them in "Watch out" and the do-not-copy list.
- Source: Meta Transparency Center, Content Distribution Guidelines: Engagement Bait (checked 19-10-2026).
- Evidence: official.

**R10. Flag health and body framing that blocks ads and recommendations. [CONFIRMS + UPDATE]**
- Tip: Keep flagging "Bạn đang bị…?" hooks; also flag statements that attack appearance ("da xấu", "bụng xệ"), close-ups pinching body fat, cure claims, and weight-loss selling.
- Why: Meta's ad standards ban implying a viewer's health condition and "statements of inferiority" about appearance; the Recommendation Guidelines make posts selling weight-loss products ineligible for recommendation.
- Apply: Same sections as today; note "boost would be rejected" vs "organic recommendation blocked".
- Source: Meta Advertising Standards, Privacy Violations and Personal Attributes; Health and Wellness (checked 19-10-2026); Facebook Recommendation Guidelines (checked 19-10-2026).
- Evidence: official.

**R11. Note what Vietnamese buyers say makes a review believable. [NEW]**
- Tip: When collecting customer words, note mentions of real photos/videos, detailed use notes, and doubts about fake reviews ("seeding", "review ảo", "ảnh mạng").
- Why: Q&Me (n=200, HCMC/Hanoi, 20–49): photos or video (69%) and detailed content (60%) matter more than star ratings (51%); 54% trust ordinary users over KOLs (13% the reverse); people spot fakes by missing real photos, generic text and suspicious accounts. Decision Lab: ≥67% discover products through Facebook and Zalo groups.
- Apply: A "trust cues" line in Customer words for Content.
- Source: Q&Me, "How Vietnamese consumers trust online reviews" (undated; site © 2026); Decision Lab, "Embracing social commerce" (undated).
- Evidence: study (small sample for Q&Me; dates not shown).

### B. noi-dung · Content and copy

**C1. Write posts people forward, keep or screenshot. [NEW]**
- Tip: Give each option at least one "send or save" asset: a checklist, a "cách chọn theo tháng tuổi" table, a cost-per-use breakdown from the brief's price, or "3 điều cần kiểm tra trước khi mua". Albums/carousels are the natural home.
- Why: Meta predicts sharing, Messenger/WhatsApp shares and screenshots for recommendations; saves now feed Reels recommendations. Socialinsider's benchmark finds albums lead shares and views among non-video formats; Metricool finds albums have the highest engagement metric on Facebook.
- Apply: Add a "save/send asset" field to each Part A option; make slide 2 or 3 the screenshot slide.
- Source: Meta Feed Recommendations explainer (24-06-2026); Meta Reels update (07-10-2025); Socialinsider 2026 Facebook Benchmarks (23-03-2026; 25M posts); Metricool Social Media Study 2026 (10-12-2025; 39.8M posts).
- Evidence: official + study + inference.

**C2. The caption must stay on the subject of the video or photos. [NEW]**
- Tip: A long story caption is fine when it tells the same story as the media; never pad with unrelated text, generic tips or keyword lists.
- Why: Facebook's Recommendation Guidelines list "long captions unrelated to the core content" as low-quality posting that is ineligible for recommendation.
- Apply: Add a check: every caption paragraph refers to what the Reel or album shows.
- Source: Facebook Help Center, Recommendation Guidelines (checked 19-10-2026).
- Evidence: official.

**C3. Front-load the words moms actually search. [CONFIRMS + NEW]**
- Tip: Keep the main keyword in line 1 and spoken in the first 5 s; phrase it the way people search or ask ("bé mấy tháng dùng được…", "cách chọn…", "có nên mua…").
- Why: Meta added AI-powered suggested searches under Reels (10-2025) and its Reels ranking matches a Reel's topic to topics viewers watch and click; Meta's Groups app Forum (global 10-2026) has an AI "Ask" that compiles answers from group discussions.
- Apply: As today, plus one "search phrase" per option.
- Source: Social Media Today (07-10-2025); Meta Reels AI system (19-06-2026); Small Business Trends on Forum (16-10-2026).
- Evidence: official + inference.

**C4. Replace comment-keyword CTAs with story questions. [UPDATE]**
- Tip: No "comment 'CÓ'/'LINK' để nhận link", no tag/share/vote requests. Use one real question that invites a short experience ("Nhà mình bé hay quấy giờ nào nhất?"). Answers to organic "xin link / giá bao nhiêu" comments can go out by private reply (owner's job).
- Why: Meta's engagement-bait definition covers comments, tags, shares and votes; whether "comment X for the link" counts as a "specific call to action" is unresolved. Meta's Feed explainer rewards comment length and relevance. Meta's 2017 engagement-bait announcement said posts asking for advice or recommendations are not penalised (not re-fetched this session).
- Apply: Reply templates stay; the CTA points to the banner or pinned comment.
- Source: Meta CDG Engagement Bait (checked 19-10-2026); Meta Feed AI system (06-10-2026); Aubrium analysis of comment-to-DM (20-08-2026).
- Evidence: official + practitioner.

**C5. Choose the link route per account, in this order. [UPDATE]**
- Tip:
  1. **Native affiliate banner** when the partner link is Shopee Affiliate (or another Facebook affiliate partner) and the owner's Page or professional profile is linked: tag the one product in the post or Reel. The product must be visible; Reels must run longer than 10 s; post natively on Facebook (cross-posts from Instagram do not carry the banner); banners do not appear in Groups or Live; viewers must be in the creator's country.
  2. **Pinned first comment** otherwise. If the Page is in Meta's link test, it has 2 link posts or comments a month (free tier): spend them on the strongest posts, and put any extra links under a post that already used its link, which reportedly does not count again.
  3. **Groups:** follow each group's link rules; the Page link test reportedly does not cover Groups or personal profiles.
- Why: Meta One (15-09-2026) put link quotas on some Pages and now counts comment links; affiliate-partnership links are exempt. In 12-2025 the test exempted comment links; that is no longer true.
- Apply: A "link route" field in final-post.md; "Link ở bình luận ghim" becomes "Bấm vào thẻ sản phẩm" when the banner is used.
- Source: Meta One plans (checked 19-10-2026); Blotato (23-09-2026) and NC State Extension (05-10-2026) quoting Meta's help article; Sprout Social support (01-10-2026); TechCrunch (17-12-2025); CafeBiz (22-10-2025); Metricool, Facebook affiliate marketing (06-05-2026).
- Evidence: official (plans, exemptions) + practitioner (banner requirements, groups/profiles scope). Verify in the owner's Professional Dashboard.

**C6. Disclose "before and during", in words a mom reads in one glance. [CONFIRMS + UPDATE]**
- Tip: Keep `#QuangCao · Link tiếp thị liên kết` in line 1–2 and the on-video chip from 0.0 s to the end; add it to the pinned comment and the first carousel image. Use the Branded content tool when a brand or shop gives money or free products and agrees; keep the text label regardless.
- Why: Art. 15a.3b requires influencers to announce the ad right before and during it; Art. 23.2đ requires social-network users to mark ads or sponsored content. Meta's branded content rule: content made for "an exchange of value (e.g., monetary payment or free gifts)" must tag the business. Whether affiliate commission alone triggers the tag is not stated by Meta (unverified).
- Apply: No change to the label text; add the legal basis to the compliance check.
- Source: Luật 75/2025/QH15 (16-06-2025, in force 01-01-2026); Meta Branded Content on Reels announcement via Adweek (17-10-2022).
- Evidence: official.

**C7. Never imply personal use you cannot prove. [CONFIRMS]**
- Tip: Speak from documents and the brief ("theo trang shop", "nhà sản xuất ghi"); first-person use only if the owner confirms it.
- Why: Art. 15a.3a: an influencer who has not used or does not clearly understand a product must not introduce it. Q&Me: buyers distrust generic text without real photos.
- Apply: As today.
- Source: Luật 75/2025/QH15 Art. 15a (in force 01-01-2026); Q&Me (undated).
- Evidence: official + study.

**C8. Clear Vietnamese: warm, but no teencode in our own copy. [NEW]**
- Tip: Keep the mom-to-mom voice, but write full words in captions and on-screen text ("không", "được", "inbox" only if unavoidable); no "ko/dc/mn", no heavy Vietlish. Customer words may stay verbatim in research.
- Why: Art. 18.1a (new): Vietnamese wording in ads must preserve the clarity of Vietnamese, be clear and easy to understand, and convey content accurately.
- Apply: Add to the humanizer pass.
- Source: Luật 75/2025/QH15 Art. 18.1a.
- Evidence: official (law) + inference (how strictly it is applied is unknown).

**C9. Use specifics Vietnamese buyers trust. [NEW]**
- Tip: Lead proof with real product photos or a screen walk-through of the store page, concrete use details (how, when, for what age), and the official-store signal where true; avoid generic praise.
- Why: Q&Me: photos/video (69%) and detailed content (60%) beat star ratings (51%); 54% trust ordinary users over KOLs. Cimigo (n=1,500 mothers): official stores on marketplaces like Shopee have become the trust benchmark; in Hanoi 63% have bought on a KOL's recommendation.
- Apply: Proof points in "Dữ kiện dùng chung" ranked by these cues.
- Source: Q&Me (undated); Cimigo, Mother & baby market (17-09-2025).
- Evidence: study.

**C10. Match the format to the job and the Page size. [NEW]**
- Tip: Reels for reach; album/carousel for small Pages and for saves/shares; a text-led story with one image when the Page is 5–50K or the idea is an opinion or Q&A.
- Why: Socialinsider (2026): status posts had the top average engagement rate in 2025 (0.20%), albums 0.18%, Reels 0.18%, images 0.15%, links 0.05%; by tier, albums lead under 5K followers, status posts 5–50K, Reels above 50K; Reels get ~4–6× the views. Buffer (2026): format gaps on Facebook are small by reach-based engagement (images 5.20%, video 4.84%, text 4.76%, links 4.43%).
- Apply: The Facebook line in "How to choose" names the job of the format.
- Source: Socialinsider Benchmarks (23-03-2026) and "What to post" (15-10-2026); Buffer State of Social Media Engagement 2026 (05-03-2026; 52M+ posts).
- Evidence: study.

**C11. Honest urgency only, timed to the partner's attribution window. [NEW]**
- Tip: If the offer has a real end date, say it; otherwise make the reason to act now practical ("trước khi bé vào tháng thứ…"). Never invent stock or deadlines.
- Why: Shopee Affiliate credits an order only if the buyer orders within 7 days of clicking the partner link; fake scarcity breaks House rule 4 and consumer-protection duties in Art. 15a.2a.
- Apply: Note the attribution window in the brief when the partner is Shopee.
- Source: Shopee Help Center, "Cách ghi nhận hoa hồng chương trình Shopee Affiliate" (checked 19-10-2026); Luật 75/2025/QH15.
- Evidence: official.

**C12. No comparative or medical framing without proof. [CONFIRMS + NEW]**
- Tip: No "tốt hơn hãng X", no "Bạn đang bị…?", no appearance-shaming lines, no cure verbs.
- Why: Art. 8.10 bans comparisons without legal proof; Meta ad rules ban implied health conditions and statements of inferiority about appearance; weight-loss selling is not recommendable.
- Apply: Add Art. 8.10 to the compliance checker list.
- Source: Luật 75/2025/QH15 Art. 8.10; Meta Advertising Standards (checked 19-10-2026); Facebook Recommendation Guidelines (checked 19-10-2026).
- Evidence: official.

**C13. Group versions: rewrite, don't paste. [NEW]**
- Tip: The group version is a 150–250-word value post in the owner's own voice (experience, checklist or question), disclosed, with the product as one detail; no copy-paste across groups.
- Why: The Vietnamese playbook's post length and "no copy-paste across groups" rule; Meta's Spam standard targets "posting repetitive content"; group admins remove cold promos.
- Apply: Group version field gets its own short text, not the Page caption.
- Source: 38-seeding-plan (VN, 2026); Meta Community Standards: Spam (checked 19-10-2026).
- Evidence: practitioner + official.

### C. bien-kich · Video direction and voiceover

**V1. Plan product appearances, USPs and a CTA into the storyboard. [NEW]**
- Tip: Show the product in use at least twice, in different scenes or angles; give 2–3 concrete USPs from the brief (on screen and spoken); end with a CTA that is both said and shown.
- Why: Meta + Toluna (DR ads): product shown more than once 2.7×, extra context/USPs 5.3×, CTA 1.9× more likely to be top-20% for purchase intent.
- Apply: A "product beats" row in the shot list (first appearance by ~5 s, second in the proof beat).
- Source: Meta Reels creative guidance based on Toluna research, via Social Media Today (02-12-2025) and PPC Land (18-05-2026).
- Evidence: study commissioned by Meta (ads, Instagram Reels feed simulation, Germany/UK/Italy/Turkey; not Vietnam, not organic).

**V2. Keep brand cards short; let the product, not the logo, carry the screen time. [NEW]**
- Tip: Logo or brand-name cards and packaging hero shots together should stay under a quarter of the runtime; hands using the product are not "brand time".
- Why: Same study: brand present but ≤25% of duration → 4.8× for purchase intent in DR ads.
- Apply: Note brand-on-screen seconds in the production bible.
- Source: as V1.
- Evidence: study (Meta-commissioned).

**V3. Originality by construction. [UPDATE]**
- Tip: Every video is a new story we produce (our Higgsfield footage, our voice, our structure). Real store photos and any store clip are ingredients inside that story, never the backbone; no rival footage, no re-cut of a brand's own ad, no "watch-along".
- Why: Meta (13-03-2026): duplicative content and low-value changes such as added borders, inserted captions or speed changes are deprioritized; remixes count as original only when they add something genuinely new.
- Apply: In the plan, list what is new in each shot; if a store clip is more than a short insert, replace it.
- Source: Meta Newsroom (13-03-2026); TechCrunch (13-03-2026).
- Evidence: official.

**V4. First seconds: an audio + visual hook, the message by 5 s. [CONFIRMS]**
- Tip: Frame 1 shows the moment (problem or wanted result) with hook text; the voice starts at once; product and main message are on screen within 5 s.
- Why: Meta + Toluna: an audio-plus-visual hook → 1.5×; brand and main message within the first 5 s → 1.7× (brand ads). Meta's Reels ranking predicts "watch rather than skip".
- Apply: As today.
- Source: as V1; Meta Reels AI system (19-06-2026).
- Evidence: study + official.

**V5. Default 20–40 s, plus a planned long-cut test. [UPDATE]**
- Tip: Keep 20–40 s as the default; when the idea is a story or a how-to, storyboard an optional 60–120 s cut from the same shots (more steps, more proof, no extra claims) so the owner can test it.
- Why: Meta (07-10-2025): Reels over 1 minute are a quarter of Reels from creators with >10K followers and over 50% of Facebook watch time. Socialinsider: Facebook Reels engagement rises from 0.20% (0–30 s) to 0.50% (120–180 s), views from 2,825 to 4,170 (111K videos, Jan–Jun 2026); a 2025 dataset of 39M Facebook videos peaks at 120–180 s (0.25%). These are correlations across different accounts, not tests of the same video.
- Apply: Mark the optional long cut in the edit package; cost it with reused shots only.
- Source: Meta via Social Media Today (07-10-2025); Socialinsider video statistics (21-08-2026) and "How long can a video be on Facebook" (27-04-2026); Ethos Engine critique of length studies (14-10-2026).
- Evidence: official + study.

**V6. Everyday "slice of life" scenes with ordinary-looking people or hands. [CONFIRMS]**
- Tip: Stage the persona's real moments (night feed, school run, bath time) with adult hands or adults, never an identifiable real child.
- Why: Meta + Toluna: people in everyday situations → 1.5× for purchase intent (brand ads). Q&Me: 54% trust ordinary users over KOLs.
- Apply: As today.
- Source: as V1; Q&Me (undated).
- Evidence: study.

**V7. The voice: one warm, ordinary Vietnamese voice, regional register matched to the audience. [CONFIRMS + NEW]**
- Tip: Keep the human, emotional delivery notes. Choose the regional voice from the store context's main buyer region; if unknown, test Northern vs Southern voice across runs and log it in the tracker.
- Why: Meta + Toluna: speech + music together → 2.0–2.1×; message both spoken and on screen → 1.8×. We found no Vietnamese study on accent choice for Facebook ads, so accent is a test, not a rule.
- Apply: Add "voice region" to the tracker row.
- Source: as V1; no accent source found (anecdote level).
- Evidence: study (speech + music) + anecdote (accent).

**V8. Treat a realistic TTS or cloned voice as AI content. [UPDATE]**
- Tip: If the voiceover is realistic synthetic speech, plan the "AI info" label and the AI chip, whether or not it speaks as "mình". Never clone or imitate a real person's voice; never give the AI voice first-person results.
- Why: Meta requires the disclosure tool for organic content with photorealistic video **or realistic-sounding audio** that was digitally created or altered, and "may apply penalties". Vietnam's AI Law Art. 11.4: label AI audio, images or video that simulate a real person's appearance or voice or recreate real events (from 01-03-2026).
- Apply: Edit package states "AI label: on" whenever realistic AI voice, people or scenes appear.
- Source: Partnership on AI, Meta case study (11-2024) quoting Meta's policy; Meta Transparency Center, Labeling AI Content (19-02-2025); LuatVietnam, AI Law labelling (2026).
- Evidence: official.

**V9. Mandatory warnings: same size, contrast, speed and loudness. [NEW]**
- Tip: Where a disclaimer is required (e.g., TPCN), give it its own card: text no smaller than the main captions, contrasting colour, read at the same pace and volume as the other lines (no speed-up, no whisper, music ducked as for any line).
- Why: Art. 19.2 of the amended Advertising Law states exactly these four conditions.
- Apply: Time the disclaimer card at a natural reading pace in the plan run (it often needs 3+ s; time it, don't guess).
- Source: Luật 75/2025/QH15 Art. 19.2 (in force 01-01-2026).
- Evidence: official.

**V10. Native emoji and simple on-screen elements, used sparingly. [NEW]**
- Tip: Allow 1–3 native emoji or sticker-style elements (check, pointing hand) on benefit chips or the CTA.
- Why: Meta + Toluna: emoji as a native element → 2.5× for purchase intent (DR ads).
- Apply: Mark them in the storyboard; keep them inside the safe box.
- Source: as V1.
- Evidence: study (Meta-commissioned).

**V11. Safe zones still pay. [CONFIRMS]**
- Tip: Keep the team's load-bearing box.
- Why: Meta's Reels guide (2023) reported that ads violating the Reels safe zone had 28% lower click-through on average.
- Apply: No change.
- Source: Meta Reels creative guidance (2023), via Logie (30-06-2023).
- Evidence: official-reported (older, ads).

**V12. Plan for both sound-on and sound-off. [CONFIRMS + UPDATE]**
- Tip: Every key beat has a voice line and on-screen text; the hook reads without sound and sounds good with it.
- Why: Meta says over 80% of Reels played on Instagram each day have sound on; the old "85% of Facebook video is watched muted" figure is a 2016 estimate about feed video (unverified this session). Facebook-specific sound-on data was not found.
- Apply: As today; drop "most people watch muted" as a stated fact.
- Source: Meta via PPC Land (18-05-2026) and Booyah/Meta (25-10-2023).
- Evidence: official (Instagram) + inference (Facebook).

### D. dung · Editing, captions and sound

**E1. Disclaimer card to the Art. 19.2 standard. [NEW]**
- Tip: Render required warnings at no less than the caption size (68 px today), high contrast, on their own card; mix the warning voice at the same loudness as the rest (do not duck or speed it).
- Why: Luật 75/2025/QH15 Art. 19.2: warning text not smaller than the ad's text, contrasting colour, read at equivalent speed and volume.
- Apply: QA check "disclaimer size ≥ caption size; disclaimer VO loudness ≈ other VO".
- Source: Luật 75/2025/QH15 (in force 01-01-2026).
- Evidence: official.

**E2. Make the "Quảng cáo" chip clearly readable. [UPDATE]**
- Tip: Keep the chip from frame 1 to the end, but check it reads at a glance on a phone; consider a larger size than 26 px.
- Why: Art. 23.2a requires a "clear" identifying sign for online ads; Art. 15a.3b requires notice before and during. The law gives no pixel number, so legibility is the test.
- Apply: Phone-size legibility check on the 9-frame grid.
- Source: Luật 75/2025/QH15 Art. 23, 15a.
- Evidence: official + inference (size).

**E3. Speech plus music, message in both channels. [CONFIRMS]**
- Tip: Keep VO + licensed music + captions; every claim that is spoken is also written.
- Why: Meta + Toluna: speech + music → 2.0–2.1×; message via audio and visuals → 1.8×. Meta's 2023 Reels guide: ads with music and voice-over scored 15 points higher on positive response.
- Apply: No change.
- Source: as V1; Booyah/Meta (25-10-2023).
- Evidence: study + official-reported.

**E4. Music: licensed, documented, Facebook-only tracks stay on Facebook. [CONFIRMS + NEW]**
- Tip: Keep the licence line. Meta Sound Collection (over 14,000 tracks and effects, cleared for commercial use on Meta's apps) is a possible free source for the Facebook render only; do not reuse a Sound Collection track in TikTok or other renders. Check its terms before first use.
- Why: Business accounts on Meta are generally limited to the Sound Collection rather than the personal-use music library; Rights Manager matches can mute or block a video, and a saved licence is the evidence for a dispute.
- Apply: Add Sound Collection as an option in the music policy, with the "Meta-only" note.
- Source: Epidemic Sound (02-09-2025); Universal Music for Creators (19-05-2025); Audiodrome (12-09-2025); Sound Collection terms not opened this session (unverified).
- Evidence: practitioner.

**E5. Native-only upload, no watermarks, and the banner rules. [NEW]**
- Tip: Deliver a clean facebook.mp4 (no other app's watermark). If the post will carry an affiliate banner, QA that the Reel is longer than 10 s and the product is clearly visible.
- Why: Banner requirements (product visible, Reel >10 s, native Facebook post) per Meta's affiliate guidance as reported; practitioners report watermarked cross-posts underperform.
- Apply: Two QA lines when "link route = banner".
- Source: Metricool (06-05-2026); Digilogy (02-04-2026); Hootsuite Facebook Reels guide (07-02-2025).
- Evidence: practitioner (citing Meta).

**E6. Count product appearances and brand time in QA. [NEW]**
- Tip: On the frame grid, confirm the product appears in at least two distinct beats and brand cards stay under ~25% of the runtime.
- Why: V1/V2 levers from Meta + Toluna.
- Apply: Add to edit-log.md.
- Source: as V1.
- Evidence: study.

**E7. Emoji and chips: native look, inside the box. [NEW]**
- Tip: If the edit package marks emoji elements, render them as platform-native-looking stickers, not clip-art, inside x 70–930, y 290–1420.
- Why: V10.
- Apply: Motion-graphics chip variant with emoji.
- Source: as V1.
- Evidence: study.

**E8. Manual AI label after re-encoding. [CONFIRMS + UPDATE]**
- Tip: The facebook.txt toggle line says "Gắn nhãn AI: BẬT" whenever realistic AI people, scenes **or voice** are present.
- Why: Re-encoding drops C2PA Content Credentials, so Meta's auto-detection will not fire; Meta requires self-disclosure for realistic video or audio.
- Apply: Update the toggle reason text to include "giọng đọc AI giống thật".
- Source: team skill video-spec-sheet (2026); Meta policy as in V8.
- Evidence: official.

**E9. Optional long cut for testing. [NEW]**
- Tip: When the edit package includes a 60–120 s story cut, export it as facebook-long.mp4 from the same project; same captions, label and disclaimer rules.
- Why: V5.
- Apply: Only when Content or the owner asks; it is a test.
- Source: as V5.
- Evidence: official + study.

**E10. Cover frame that works in Feed and as a screenshot. [CONFIRMS]**
- Tip: Keep the ~0.5 s cover with hook + chip; for albums, design the first 3–4 images to read as one set in the Feed collage.
- Why: Socialinsider: the Feed shows only the first few album images as a collage, so the lead images should work together.
- Apply: Album delivery note.
- Source: Socialinsider, "What to post" (15-10-2026).
- Evidence: practitioner.

---

## 3. Vietnam specifics

### 3.1 The audience
- Facebook's ad reach in Vietnam: **79.0M** in late 2025, +5.30M (+7.2%) year on year, equal to 92.3% of internet users; 50.2% of the adult ad audience is female (DataReportal Digital 2026 Vietnam, 08-11-2025; Meta ad-tool data, not active-user counts). (study)
- 18+ Meta audience: 74.1M; the largest age band is 25–34 (23.9M), then 35–44 (16.1M); Meta's "Parents" segment is concentrated in 35–44 (Affect Group, 04-03-2026; Marketing API pull). (study)
- Must-have platforms across generations: Facebook 93%, Zalo 90%, YouTube 89%, TikTok 77%; livestream use: Facebook 62%, TikTok 59%, Shopee 32% (Decision Lab Connected Consumer Q2 2025). (study)
- Mothers: >70% buy baby items online; marketplace official stores (e.g., Shopee) are the trust benchmark; 63% of Hanoi mothers have bought on a KOL's recommendation; authenticity, user reviews and visible safety certification persuade more than ads (Cimigo, 17-09-2025, n=1,500 mothers 25–44 in HCMC, Hanoi, Da Nang, Can Tho). (study)
- Social commerce trust: ≥67% discover products through Facebook and Zalo groups; half chat with the seller before buying; 75% buy from familiar shops; 60% have received products that did not match the images (Decision Lab, undated). (study)

### 3.2 Groups (nhóm mẹ bỉm and family groups)
- **Why groups matter:** discovery happens there (Decision Lab ≥67%); Meta's Feed explainer predicts "deep/strong intent to engage with posts from a group"; Meta launched a groups-first app, Forum, with AI "Ask" answers drawn from group discussions (iOS test 05-2026, iOS and Android 10-2026). (official + study)
- **Choosing groups (keep from the VN playbook):** >5,000 members; >10 approved posts/day; active admins who approve and reply; rules that allow sharing or Q&A in the niche; members who match the persona. (practitioner)
- **Cadence (keep):** per real account, max 2 groups a day; 3–5 days between posts in the same group; 1–2 posts a week per group; reply to comments within the first 2–4 hours; no copy-paste across groups. (practitioner)
- **Value-to-promo ratio:** the VN playbook uses 4:1; the same author's global version moved to 9:1 (the Reddit norm) after removing astroturfing tactics. For a pure affiliate presence, aim closer to 9:1. (practitioner)
- **What we drop from the playbook, with the reason:** persona or "warmed-up" accounts, customer-style reviews written by the seller, staged "ai biết chỗ mua…" threads answered by our own accounts. Meta: coordinated comment networks and deceptive follower growth make content and accounts non-recommendable; Spam standard bans fake engagement exchanges; Luật 75/2025 Art. 15a/23 make undisclosed promotion an ad violation; Decree 147/2024 ties every posting account to a verified Vietnamese phone number or ID. (official)
- **Disclosure in groups:** the owner posts under their real profile, discloses in the post ("mình có link tiếp thị liên kết"), and never uses a group nickname or anonymous posting to hide the affiliation (nicknames exist since 11-2025; admins and Meta still see the real profile). (official + House rules)
- **Links in groups:** follow each group's rules; many ban links or allow promo only on set days. Affiliate banners are not supported in Groups. The Page link test is reported not to cover Groups. Meta removed its old "high-frequency group/link sharing" demotion (12-2023) and the whole Inauthentic Sharing guideline (07-2025), but the Spam standard still bans very high frequency and repetitive posting, and admins remove spam. (official + practitioner)

### 3.3 Posting times (+07): hypotheses to test, not facts
- Global studies disagree because they measure different things: Buffer (14M posts, 19-10-2026): weekday mornings 6–11 a.m., Thursday 9 a.m. best, Saturday worst; Sprout Social (~2B engagements, 27-11-2025 to 27-02-2026): Tuesday–Wednesday 12–8 p.m., weekends worst; Hootsuite 2025 (reported by SocialKit): 5–8 a.m. All are in local time and skewed to Western customers. (study)
- Vietnamese agency guides converge on **11:00–13:00** and **19:00–22:00**, with mothers often online late after children sleep (~21:00–23:00); none shows its data, and one (OneZ Digital, 31-03-2026) says plainly that these are starting hypotheses. (practitioner/anecdote)
- What to do: test two windows (late morning before the lunch break, and 20:00–21:30), check Meta Business Suite "when your followers are online", and log time, format and result in the creative tracker. Freshness matters (Meta surfaces 50% more same-day Reels), so post when the audience is awake rather than overnight. (official + practitioner)
- Consistency beats a perfect hour: Buffer found weeks without a post underperform an account's own baseline growth (4.8M channel-weeks, ~161,000 profiles), while reach per post falls at very high frequency (15.7M posts). (study)

### 3.4 Language and voice
- Write as Vietnamese mothers talk in groups (team rule), but keep ad wording clear and proper (Art. 18.1a): full words, no "ko/dc/mn", little Vietlish. (official + House rule)
- Hashtags without diacritics, as typed (team rule); evidence that hashtags lift Facebook reach is weak (practitioner consensus; no Meta statement found).
- One regional register per video; accent choice is untested for Facebook in Vietnam, so log it and learn (anecdote).

### 3.5 Commerce rails specific to Vietnam
- **Facebook × Shopee Affiliate Partnerships:** live in Vietnam since 22-10-2025 (Shopee was the first partner; also SG, MY, TH, TW, ID, PH, BR). One product tag and banner per post or Reel; each Page or professional profile links to one Shopee Affiliate account; Shopee says affiliate marketing is about 30% of its sales; Shopee runs Facebook Reels incentive campaigns for affiliates (e.g., Tết 2026). Collaborative Ads inside Facebook Live are in pilot in VN, TH, ID, PH. (official-reported)
- **Live:** not in our scope. If ever used: commercial livestreams require ID-verified accounts under Decree 147/2024; affiliate banners do not show in Live; Socialinsider found Live engagement peaks at 40–50 minutes (39M videos, 2025). (official + study)
- **Messenger and Zalo:** Meta predicts private shares via Messenger and WhatsApp for recommendations; a Page can send one private reply to a commenter within 7 days (Meta's private-replies rule). Inbox or Zalo CTAs replace the link only if the partner program credits that route (team rule); we never pose as the shop. (official)

---

## 4. Compliance and suppression risks

| Risk | What happens | Rule and source | Team action |
|---|---|---|---|
| Engagement bait (comment, tag, share, vote, react requests) | Reduced distribution | Meta CDG Engagement Bait (checked 19-10-2026); Types of content we demote (02-07-2025) | Story questions only; no keyword-comment CTA in organic |
| Clickbait links, withheld information | Reduced distribution | Types of content we demote (02-07-2025) | Link goes to exactly what the post promises |
| Unoriginal content, re-uploads, low-value edits | Deprioritized; account may become non-recommendable and demonetized | Meta Newsroom 13-03-2026; crackdown 14-07-2025 | Produce our own; store assets only as ingredients |
| Caption unrelated to media; coordinated comment networks; bought likes | Not eligible for recommendation; repeat accounts not recommended | Facebook Recommendation Guidelines (checked 19-10-2026) | Caption = media story; no seeding networks |
| Selling weight-loss products; promoting cosmetic surgery | Not eligible for recommendation (organic); ads 18+ only with claim limits | Recommendation Guidelines; Meta Ad Standards Health & Wellness | Flag at intake; expect followers-only reach |
| "Bạn đang bị…?", implied health conditions, appearance-shaming, fat-pinch close-ups, cure claims for listed diseases, health clickbait | Ad rejected if boosted; also House-rule breaches | Meta Ad Standards: Personal Attributes; Health & Wellness | Benefit framing, no "you have X" |
| Before/after | Meta ads allow before/after for general cosmetic products when targeted 18+, but our House rules forbid it and Meta bans appearance-shaming | Meta Health & Wellness ad standard (checked 19-10-2026); House rules | Keep the ban |
| Minors | Child-safety enforcement; on Instagram, adult-run accounts mainly featuring children get stricter settings and limited discovery to suspicious adults (07-2025); since 2024 such accounts cannot sell subscriptions or receive gifts | TechCrunch 23-07-2025; The Verge 23-07-2025 | No identifiable real child (House rule 7) |
| Missing disclosure | Breach of Vietnamese law; Meta branded content rules | Luật 75/2025 Art. 15a.3b, 23.2đ; Meta branded content (2022) | Label before and during; Branded content tool when value is exchanged and the partner agrees |
| Influencer claims without use or understanding | Legal liability, possible criminal liability and compensation | Luật 75/2025 Art. 11, 15a.3a, 19.1 | Documents only; no implied personal use |
| Comparative claims without proof | Banned act | Luật 75/2025 Art. 8.10 | No "tốt hơn X" |
| Warning text or voice smaller, faster or quieter than the rest | Breach | Luật 75/2025 Art. 19.2 | Disclaimer card rule (V9, E1) |
| Unclear ad Vietnamese | Breach | Luật 75/2025 Art. 18.1a | Clear wording (C8) |
| Realistic AI video or audio without label | Meta "may apply penalties"; VN AI Law labelling duty | Meta AI labeling policy (2024–2025); Luật 134/2025/QH15 Art. 11.4 (from 01-03-2026) | Label realistic AI people, scenes and voice |
| Link quota (Pages in Meta's test) | Links over 2/month (posts + comments) show as plain text | Meta One plans; reports 09–10-2026 | Banner first; budget links (C5) |
| Spam behaviour (very high frequency, repetitive content, misleading links, redirects to a "substantially different domain" without user action) | Content removal or account restriction | Meta Community Standards: Spam | Official partner links only; no cloakers or chains of shorteners |
| Copyrighted music | Muted or blocked video | Rights Manager (practitioner reports 2025) | Licensed tracks with saved licence |
| Commercial livestream from an unverified account | Not allowed in Vietnam | Decree 147/2024/NĐ-CP (from 25-12-2024) | Not in scope |

Notes:
- Meta removed 14 Content Distribution Guidelines in 07-2025, including "Sensationalist Health Content and Commercial Health Posts" and "Inauthentic Sharing". Organic health posts are therefore governed mainly by Community Standards, the Recommendation Guidelines and Vietnamese law, and by ad policy the moment a post is boosted. This does not make health claims safer for us: the law and the House rules are stricter than Meta. (official)
- Decree 342/2025/NĐ-CP (26-12-2025) guides the amended Advertising Law; we could not open its full text (403). Research should read its influencer and online-ad articles on the first run of each regulated category. (official, not reviewed)

---

## 5. Myths to avoid

1. **"Links in the comments are always free."** False since 15-09-2026 for Pages in Meta's test: comment links count toward the 2-per-month free quota; affiliate-partnership links, Meta-app links and ads are exempt (Meta One plans; Blotato 23-09-2026; NC State 05-10-2026). It was true in the 12-2025 test (TechCrunch 17-12-2025).
2. **"Link posts get no reach at all."** Overstated. By follower-based engagement, link posts trail badly (Socialinsider: 0.05% vs 0.15% average); by reach-based engagement the gap is small (Buffer: 4.43% vs 5.20% for images). Our reading: links get shown to fewer people, but those who see them engage almost as much. Meta's Feed model even predicts each user's likelihood to click an outside link (Feed explainer, 06-10-2026). The new problem is the quota, not a zero.
3. **"Facebook organic is dead."** Metricool's 2025 data (39.8M posts) shows Facebook reach +51%, impressions +57%, interactions +56% year on year; Buffer's median Facebook engagement rose ~11% to ~5.6% in 2025. The often-quoted "~1.65% of followers" (in our current references) has no dated primary source we could find.
4. **"There is one golden hour."** Buffer says weekday mornings, Sprout says Tue–Wed afternoons into evening, Hootsuite says 5–8 a.m.; methods differ (total engagement vs engagement rate). Midweek beats weekends in all three; the rest is testing.
5. **"85% of Facebook videos are watched without sound."** A 2016 estimate about feed video (unverified this session). Meta says over 80% of Instagram Reels plays have sound on. Design for both.
6. **"Short is always better on Facebook."** Meta says Reels over 1 minute are over half of Facebook watch time; Socialinsider's engagement peaks at 120–180 s. Correlational, so test, but don't assume 15 s wins.
7. **"Ten comments in the first 30 minutes give 3–5× reach" / "the algorithm reads your last 9–12 posts."** Both appear in our current references with no primary source. What is documented: Meta uses short-window signals and boosts fresh Reels; replying to comments was associated with +9.5% reactions and helped about 54% of Pages (Buffer 2026). Be present early; don't treat the numbers as rules.
8. **"Groups reach 20–40% of members" / "video is shared 1,200% more."** No dated primary source found for either; do not quote them.
9. **"Facebook penalises AI content."** Meta has not said so; its rules target unoriginal and unlabelled realistic AI content. Low-effort AI that re-uses others' material is what loses reach (Meta 13-03-2026). Label and make it original.
10. **"Engagement bait only means 'like if…'."** Meta's definition includes comments, shares, tags and votes. "Tag 3 mẹ", "share để nhận quà" and keyword-comment CTAs are in scope or at best ambiguous. (Note: a Socialinsider tip to put "tag someone who'd relate" inside the video conflicts with Meta's definition; we don't follow it.)
11. **"Meta bans all before/after."** Meta's ad policy allows before/after for general cosmetic products when targeted 18+, while banning appearance-shaming and fat-pinch close-ups. We still never use before/after (House rules, Vietnamese consumer law risk).
12. **"Health posts are demoted by a special Facebook rule."** That guideline was removed in 07-2025; health-claim risk now comes from Vietnamese law, ad policy when boosted, and recommendation rules (weight-loss selling, cosmetic surgery). Being legal-safe is the real constraint.
13. **"Hashtags drive Facebook reach."** No Meta statement supports it; practitioners rate them low on Facebook. Keep them few and real.
14. **"A seeding network of warm accounts is the Vietnamese way."** It is common, but Meta excludes coordinated comment networks from recommendations, Decree 147/2024 ties accounts to real identities, and Luật 75/2025 treats undisclosed promotion as an ad. Even the playbook's author removed these tactics from his global version.

---

## 6. Sources (with dates)

**Meta, official**
- Meta Transparency Center, Facebook Reels AI system, updated 19-06-2026. https://transparency.meta.com/features/explaining-ranking/fb-reels/
- Meta Transparency Center, Facebook Feed AI system, updated 06-10-2026. https://transparency.meta.com/features/explaining-ranking/fb-feed/
- Meta Transparency Center, Facebook Feed Recommendations AI system, updated 24-06-2026. https://transparency.meta.com/features/explaining-ranking/fb-feed-recommendations/
- Meta Transparency Center, Types of content we demote, updated 02-07-2025. https://transparency.meta.com/features/approach-to-ranking/types-of-content-we-demote/
- Meta Transparency Center, Content Distribution Guidelines: Engagement Bait, checked 19-10-2026. https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/
- Meta Transparency Center, CDG changes and corrections (latest entry 07-2025). https://transparency.meta.com/features/approach-to-ranking/cdgs-changes-corrections/
- Meta Community Standards: Spam, latest dated change 26-06-2024, checked 19-10-2026. https://transparency.meta.com/policies/community-standards/spam/
- Facebook Help Center, Recommendation Guidelines ("What are recommendations on Facebook?"), checked 19-10-2026. https://www.facebook.com/help/1257205004624246
- Meta Newsroom, "Rewarding Original Creators on Facebook", 13-03-2026 (read via PublicNow mirror). https://www.publicnow.com/view/58F9890D7361818ABAACF0B81F332996267588B3 ; TechCrunch, 13-03-2026. https://techcrunch.com/2026/03/13/facebook-makes-it-easier-for-creators-to-report-impersonators/
- Meta crackdown on unoriginal content, 14-07-2025, via Tubefilter 15-07-2025. https://www.tubefilter.com/2025/07/15/ai-slop-unoriginal-repetitive-content-monetization-facebook-meta/
- Meta Facebook Reels and Feed update (same-day Reels, >1-min Reels share, saves, friend bubbles, AI suggested search), 07-10-2025, via TechCrunch https://techcrunch.com/2025/10/07/facebook-updates-its-algorithm-to-give-users-more-control-over-which-videos-they-see/ , Social Media Today https://www.socialmediatoday.com/news/facebook-improves-reels-recommendations-friend-bubbles/802263/ , BetaNews 08-10-2025.
- Meta Transparency Center, Labeling AI Content, 19-02-2025. https://transparency.meta.com/governance/tracking-impact/labeling-ai-content/ ; Partnership on AI, Meta case study (quotes the self-disclosure rule), 11-2024. https://partnershiponai.org/wp-content/uploads/2024/11/case-study-meta.pdf
- Meta Help Center, How AI-generated images in ads are labeled, checked 19-10-2026. https://www.meta.com/help/artificial-intelligence/355108217670024/
- Meta Advertising Standards: Privacy Violations and Personal Attributes; Health and Wellness, checked 19-10-2026. https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/ ; https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness
- Meta Help Center, About Meta One plans; How to add links with Meta One, checked 19-10-2026. https://www.meta.com/help/subscriptions/960854640235758/ ; https://www.meta.com/help/subscriptions/1121274400471172/
- Meta Branded Content on Facebook Reels (exchange of value must tag), 17-10-2022, via Adweek. https://www.adweek.com/social-marketing/branded-content-on-facebook-reels-rolls-out-globally/
- Meta Reels creative guidance from Toluna research, 12-2025: Social Media Today 02-12-2025 https://www.socialmediatoday.com/news/meta-shares-reels-tips-for-marketers/806808/ ; PPC Land 18-05-2026 https://ppc.land/meta-and-toluna-study-finds-emojis-lift-reels-purchase-intent-2-5x/ ; Toluna 04-08-2026 https://tolunacorporate.com/what-makes-short-form-video-ads-work-meta-toluna-study/
- Meta Reels creative essentials (80% Instagram Reels sound-on; safe-zone CTR; music + VO), 2023: Logie 30-06-2023 https://logie.ai/news/a-meta-guide-to-creating-winning-reels/ ; Booyah with Meta 25-10-2023 https://www.booyah.com/blog/why-you-should-use-creative-designed-specifically-for-reels/
- Facebook link-limit test, 17-12-2025, TechCrunch. https://techcrunch.com/2025/12/17/facebook-is-testing-a-link-posting-limit-for-professional-accounts-and-pages
- Groups nicknames, TechCrunch 24-11-2025. https://techcrunch.com/2025/11/24/facebook-takes-on-reddit-with-launch-of-nicknames-for-facebook-groups/ ; Forum app: BetaNews 22-05-2026, Small Business Trends 16-10-2026. https://smallbiztrends.com/facebook-launches-forum-app-to-enhance-community-engagement-in-groups/
- Instagram protections for adult-managed accounts featuring children, TechCrunch 23-07-2025. https://techcrunch.com/2025/07/23/instagram-adds-new-protections-for-accounts-that-primarily-feature-children/
- Meta private replies (one message within 7 days), as quoted by Aubrium 20-08-2026. https://aubrium.com/blog/comment-x-and-ill-dm-you

**Link limits and affiliate partnerships (secondary reports of Meta docs)**
- Sprout Social support, Meta One and Facebook link limits, updated 01-10-2026. https://support.sproutsocial.com/hc/en-us/articles/49307491653773
- Blotato, Meta One link limits, 23-09-2026. https://www.blotato.com/blog/meta-one-link-limits
- NC State Extension, New Facebook link limits, 05-10-2026. https://marketing.ces.ncsu.edu/news/new-facebook-link-limits-what-you-need-to-know/
- We Are Main Street, 07-10-2026. https://wearemainstreet.org/world/us/2026/10/07/meta-restricts-external-business-links
- VietNamNet, Shopee and Meta launch affiliate tools for Vietnamese creators, 22-10-2025. https://vietnamnet.vn/en/shopee-and-meta-launch-affiliate-tools-for-vietnamese-creators-2455262.html
- CafeBiz, Facebook × Shopee Affiliate linking in Vietnam, 22-10-2025. https://cafebiz.vn/chinh-thuc-nguoi-dung-viet-nam-da-co-the-lien-ket-tai-khoan-facebook-voi-shopee-de-gan-link-affiliate-176251022144036158.chn
- Metricool, Facebook affiliate marketing 2026 (banner requirements), 06-05-2026. https://metricool.com/facebook-affiliate-marketing/ ; Digilogy, 02-04-2026.
- Shopee Help Center, Shopee Affiliate commission recording (7-day window), checked 19-10-2026. https://help.shopee.vn/portal/10/article/122941

**Studies**
- Socialinsider, 2026 Facebook Benchmarks (25M posts, 130,683 Pages, 01-2024 to 12-2025), 23-03-2026 with quarterly updates. https://www.socialinsider.io/social-media-benchmarks/facebook
- Socialinsider, What to post on social media in 2026 (36.8M Facebook posts, 01–09-2026), 15-10-2026. https://www.socialinsider.io/blog/what-to-post-on-social-media/
- Socialinsider, Social media video statistics (111K videos, 01–06-2026), 21-08-2026. https://www.socialinsider.io/social-media-benchmarks/social-media-video-statistics ; How long can a video be on Facebook (39M videos, 2025), 27-04-2026. https://www.socialinsider.io/blog/how-long-can-a-video-be-on-facebook/
- Buffer, State of Social Media Engagement 2026 (52M+ posts), 05-03-2026. https://buffer.com/resources/state-of-social-media-engagement-2026/
- Buffer, Best time to post on Facebook (14M posts), 19-10-2026. https://buffer.com/resources/best-time-to-post-on-facebook/
- Sprout Social, Best times to post on Facebook 2026 (~2B engagements, 27-11-2025 to 27-02-2026), 31-03-2026. https://sproutsocial.com/insights/best-times-to-post-on-facebook/
- SocialKit, studies compared (reports Hootsuite 2025: 1M+ posts, 118 countries). https://socialk.it/en/best-time-to-post/facebook
- Metricool, Social Media Study 2026 (39,762,999 posts; 1,059,949 accounts), 10-12-2025. https://metricool.com/press-release-2026-social-media-study/
- Ethos Engine, length studies count views, not who stays, 14-10-2026. https://ethosengine.io/insights/reel-tiktok-video-length-views-vs-watch-time

**Vietnam**
- DataReportal, Digital 2026: Vietnam, 08-11-2025. https://datareportal.com/reports/digital-2026-vietnam
- Affect Group, Vietnam Meta Ads audience by age and gender 2026, 04-03-2026. https://affectgroup.com/blog/vietnam-meta-ads-audience-breakdown-by-age-gender-2026/
- Decision Lab, Connected Consumer Q2 2025. https://www.decisionlab.co/decision-lab-connected-consumer-q2-2025 ; Embracing social commerce (undated). https://www.decisionlab.co/blog/embracing-social-commerce
- Cimigo, Thị trường ngành hàng chăm sóc mẹ và bé, 17-09-2025. https://www.cimigo.com/vi/trends/thi-truong-nganh-hang-cham-soc-me-va-be/
- Q&Me, How Vietnamese consumers trust online reviews (undated; n=200). https://qandme.net/en/report/how-vietnamese-consumers-trust-online-reviews.html
- Luật số 75/2025/QH15 sửa đổi Luật Quảng cáo, passed 16-06-2025, in force 01-01-2026; Công báo 967+968, 24-07-2025. https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45566/57708-1-2025967-96875-2025-qh15.pdf ; https://thuvienphapluat.vn/van-ban/Thuong-mai/Luat-Quang-cao-sua-doi-2025-so-75-2025-QH15-555035.aspx
- Nghị định 342/2025/NĐ-CP hướng dẫn Luật Quảng cáo, 26-12-2025 (full text not opened). https://thuvienphapluat.vn/van-ban/Thuong-mai/Nghi-dinh-342-2025-ND-CP-huong-dan-Luat-Quang-cao-687658.aspx
- Luật Trí tuệ nhân tạo số 134/2025/QH15, passed 10-12-2025, in force 01-03-2026 (Art. 11.4), via LuatVietnam. https://english.luatvietnam.vn/legal-updates/ai-generated-images-and-videos-must-be-labelled-starting-march-1-2026-892-107386-article.html
- Nghị định 147/2024/NĐ-CP (account authentication; commercial livestream ID), in force 25-12-2024, via VnEconomy. https://vneconomy.vn/tu-ngay-25-12-tai-khoan-mang-xa-hoi-phai-xac-thuc-so-dien-thoai-moi-duoc-dang-bai.htm
- Advertising Vietnam (REVU), Luật Quảng cáo áp dụng từ 2026 với Influencer Marketing, 28-11-2025. https://advertisingvietnam.com/article/luat-quang-cao-ap-dung-tu-2026-doi-voi-influencer-marketing-p27549 ; Brands Vietnam, 13-12-2025.
- minhnv0807/ai-business-skills: 38-seeding-plan (VN) and 38-community-seeding-global, 2026 (read via skillsdirectory.com and skillnavigator.directory mirrors; changelog on GitHub). https://github.com/minhnv0807/ai-business-skills
- Vietnamese timing guides (practitioner): OneZ Digital 31-03-2026 https://onezdigital.vn/blog/toi-uu-gio-vang-facebook-2026 ; Kmedia 15-12-2025 https://kmedia.vn/lich-dang-bai-fanpage-theo-nganh/ ; Social Boost Asia 28-03-2026.

**Practitioner**
- Hootsuite, Facebook Reels guide, 07-02-2025. https://blog.hootsuite.com/facebook-reels/
- Epidemic Sound, brands using music on social, 02-09-2025; Universal Music for Creators, cross-platform licensing, 19-05-2025; Audiodrome, Facebook music copyright rules, 12-09-2025.
- Third Street Digital and Stellar Media Marketing on the Page link test, 10-2026.

---

## Appendix: where this changes the current team docs (input for phase 2)

| Current text | Where | What the research says |
|---|---|---|
| "links in comments were reported as exempt" | ${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/platform-facebook.md §4 | Outdated since 15-09-2026 for Pages in the test; add the native affiliate banner route (C5, R3, R4) |
| Link only in pinned comment | ${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-facebook.md §3, final-post template | Make "link route" a choice: banner, pinned comment, group rules (C5) |
| AI label "when the voice is TTS speaking as 'mình'" | 02-content §6–7, 04-edit-video facebook.txt line | Meta requires disclosure for realistic-sounding AI audio regardless of person (V8, E8) |
| Disclaimer "in the top band during the CTA" | 04 facebook manual | Art. 19.2: warning text not smaller than other text, same speed and volume; give it its own card (V9, E1) |
| Chip "≥ 26 px" | 04 facebook manual | Law asks for a clear sign; check legibility, consider larger (E2) |
| "Before/After or Listicle" as Facebook default framework | 02-content/.claude/skills/viral-post-writer | Before/After conflicts with House rules; use Listicle/checklist or story (C1) |
| Reels "15–30 sec" | 02-content/.claude/skills/social | Facebook data favours longer; keep 20–40 s default and test a long cut (V5) |
| "Best times: 1–4 pm weekdays" | social/references/platforms.md | US-centred; Vietnamese windows are hypotheses to test (§3.3) |
| 1.65% reach, 3–5× in 30 min, last 9–12 posts, Groups 20–40%, 1,200% shares | 02-content/facebook/references and the studio's external-source notes (not shipped) facebook-2026-reality.md | No dated primary source; mark as unverified or remove (Myths 3, 7, 8) |
| "Meta restricts before/after for health and cosmetic ads" | 01-research/facebook §5 | Partly outdated: allowed for general cosmetics at 18+; our ban stays (Myth 11) |
| Format choice without Page size | 02-content §2, 01-research §7 | Add the follower tier and the job of each format (R6, C10) |
| No group thresholds or cadence | 02-content §2 "Group version" | Add thresholds, cadence and the real-name/disclosure rules (§3.2, C13) |
