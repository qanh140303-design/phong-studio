> **Adapted for phong-studio (2026-12-02)** from the studio's caption, link and comment manual for tiktok. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# noi-dung · Content · TikTok: caption, link and comment rules

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

dung (`edit-video-tiktok`) reads this file when it writes TikTok's `caption.md` (copied into `1 caption tiktok <stamp>.txt`) and the pinned comment, DM template and reply templates in `2 tips-trick tiktok <stamp>.txt`. It writes them from the post-caption core in `san-pham/<slug>/kich-ban/script.md` §5. This file narrows the TikTok row of the Layout & SEO table in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md`; it never overrides the House rules.

## 1. Inputs
- `script.md` §5 (the hook line and main keyword, key message, CTA and offer wording, link mechanic, disclosure and AI lines, comment keyword, SEO keywords) and §4 (the mandatory lines). Use their words; never rewrite an offer, a claim or a mandatory line.
- The reach signals: §6 of `san-pham/<slug>/nghien-cuu/tiktok/competitor-sheet.md` when TikTok was the scraped platform (hashtags with post counts, comment-keyword CTAs, CML list, posting times); otherwise `san-pham/<slug>/dung/tiktok/reach-check.md`, marked "(chưa kiểm chứng)".
- The brief `san-pham/<slug>/brief.md` (the link, owner notes) and `san-pham/<slug>/nghien-cuu/product-facts.md`.
- Count with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py caption <caption.md> --platform tiktok` and fix every FAIL.

## 2. Layout & SEO
- **First line:** hook + main keyword. The label `#QuangCao · Link tiếp thị liên kết` leads line 1 or sits on line 2 at the latest, so it shows before "thêm".
- **Length:** 100–300 characters including hashtags, emoji and the label. Reviewers flagged long TikTok captions in an earlier run: if a verbatim mandatory line won't fit, keep it verbatim on screen, in the voiceover and in the pinned comment, keep only the label in the caption, and say so in the tips file. Never shorten a verbatim line.
- **Hashtags:** 3–5, counting #QuangCao: TikTok caps a post at 5 (`${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/social/platform-limits.md`). Mix 1–2 broad · 1–2 niche/need · 1 branded, from the reach signals with post counts. Skip tags that imply a personal review (#review…) unless the owner really used the product, and tags aimed at audiences the House rules exclude. TikTok recommends "2 to 3 relevant hashtags" and flags keyword stacking as spam (Creator Academy, 08-2026).
- **Keywords:** in the caption's first sentence (script.md already puts them on screen and in the first 5 s of the voice); 2–3 secondary keywords, never stuffed.
- **Tone:** fast, native, trend-aware: it should read like a phone post, not a TV ad. 2–5 emojis. Spoken TikTok Vietnamese, the register script.md uses; the humanizer pass removes "không chỉ… mà còn…", one-line closers, forced triads, dashes used as connectors, colon reveals, stock phrases ("hãy cùng khám phá", "giải pháp hoàn hảo") and salesy words ("siêu phẩm", "thần thánh", "giá sốc").

## 3. Link route
- The comment keyword is the main route: "Comment '<KEYWORD>' mình gửi link", then the owner DMs the link with the DM template (with the label). The pinned comment holds the link + label, since links in comments may not be clickable. Link in bio if the account is eligible (1,000 followers or a business account: the owner checks in the app, under CẦN LÀM TRƯỚC KHI ĐĂNG).
- Only the link the owner sent, word for word; never a built partner code; `[LINK]` until there is one. Never show or say the bare website as the way in, and describe the click path only as the real link behaves.
- Keep the buying push soft: TikTok reduces the visibility of off-platform purchase pushes in TikTok Shop markets (stated for LIVE; scope for videos unverified) and sorts link comments lower as spam. If the store also sells on TikTok Shop, say so in the tips file.

## 4. Disclosure, AI and partner lines
- The label in the caption (§2); the pinned comment and the DM carry the label and the partner line ("Mình không phải shop, chỉ là người giới thiệu độc lập.").
- Content disclosure → Branded content in the tips file (the in-app names may differ in the Vietnamese UI). Name the product in the caption: TikTok's Branded Content Policy (in force 31-08-2026) wants it identifiable without the profile or a link.
- AI: when the voice is a realistic AI or TTS voice, or a shot is realistic AI, the caption carries "Nội dung có sử dụng AI" (counted in the 300 characters), and the tips file turns on the AI-generated label (House rule 4: all three marks).

## 5. Pinned comment, DM and reply templates
- **Pinned comment:** link + label + partner line, verbatim in the tips file (LINK + BÌNH LUẬN GHIM / REPLY 1).
- **DM template:** sent by the owner to people who comment the keyword: the link, the label on its own line, the partner line, and the offer with its expiry from script.md.
- **Reply templates** (MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN): 2–3 short answers to the likely questions. No judgement on anyone's numbers or body, no claim beyond the brief, an age gate where infant rules apply. Never promise replies the owner can't send.
- **Honest comment bait only:** the keyword CTA, because the owner really DMs the link; one real, answerable question; never a reward for commenting (FYF-ineligible). Suggest a "Trả lời bình luận" reply video as a follow-up, with the commenter's name hidden.

## 6. Compliance in the caption and comments (Vietnam)
- **Claims:** brief, label, manufacturer or store page only. Shop-page quotes word for word in quotation marks, credited ("Trang shop:"). No "chữa khỏi", "100%", "tốt nhất", no medical advice. "Nhất / duy nhất / tốt nhất / số một" without proof (10–20 million VND), comparisons without legal proof (40–60 million), "phòng, chữa, điều trị, giảm nhẹ bệnh" for non-drugs (30–40 million), "Top selling on TikTok Shop" or "rẻ nhất" without evidence are fined (Luật 75/2025 Art. 8.10–8.11; ND 87/2026).
- **Regulated categories:** the TPBVSK disclaimer in the House rule 2 wording wherever the caption or a reply makes the product claim. Infant nutrition rules cover comment replies, DMs, gifts named in the post and hashtags aimed at infant parents; age-gate the reply and DM templates when the landing page shows such products. A category TikTok bans as branded content is a blocker: say so.
- **Identity:** the account is never named or styled as the shop; don't imply personal use unless the owner confirms it (Art. 15a.3a).
- **Language:** clear Vietnamese, no teencode or diacritic-less spelling (Art. 18.1a); English names at most 3/4 the size of the Vietnamese and after it (House rule 11).
- **Takedowns:** for regulated products the tips file says the owner removes the post within 24 hours if an authority asks (House rule 12).

## 7. Viral playbook for the caption (TikTok, 2025–2026)
Detail and sources: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/tiktok.md` §2.2.
1. **First line: the real offer or a true, specific claim, for a named buyer.** Price/deal openers sold 1.53×, bold claims 1.28×. Prices current and checkable; "giá gốc" only with proof. · study, MediaLabs 10-2026 (US TikTok Shop)
2. **Name the product once in the caption.** · official, Branded Content Policy 08-2026
3. **Hashtags and search:** relevance ranks, so the keyword sits in line 1; 3–5 tags including #QuangCao. · official, Creator Academy 08-2026
4. **Comments:** one real, answerable question; the keyword CTA only because the owner really sends the link. Plan "Tập 2" reply videos from real questions. · official, TikTok 2026; study, Metricool 05-2026

## 8. Done checklist (TikTok caption)
- [ ] Line 1 has the hook + main keyword; the label is on line 1 or 2; the product is named.
- [ ] 100–300 characters including hashtags, emoji and label (counted); 3–5 hashtags including #QuangCao, never more than 5; "(chưa kiểm chứng)" when TikTok wasn't scraped.
- [ ] Link route set: keyword → DM template, pinned comment with label and partner line, bio if eligible; only the owner's link, or `[LINK]`.
- [ ] AI line in the caption when the voice or a shot is realistic AI; no banned words; words match script.md.
