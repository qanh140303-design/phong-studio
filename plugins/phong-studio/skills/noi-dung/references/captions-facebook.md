> **Adapted for phong-studio (2026-12-02)** from the studio's caption, link and comment manual for facebook. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# noi-dung · Content · Facebook: caption, link and comment rules

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

dung (`edit-video-facebook`) reads this file when it writes Facebook's `caption.md` (copied into `1 caption facebook <stamp>.txt`) and the link route, pinned comment and reply templates in `2 tips-trick facebook <stamp>.txt`. It writes them from the post-caption core in `san-pham/<slug>/kich-ban/script.md` §5. This file narrows the Facebook row of the Layout & SEO table in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md`; it never overrides the House rules.

## 1. Inputs
- `script.md` §5 (the hook line and main keyword, key message, CTA and offer wording, link mechanic, disclosure and AI lines, SEO keywords) and §4 (the mandatory lines). Use their words; never rewrite an offer, a claim or a mandatory line.
- The reach signals: §6 of `san-pham/<slug>/nghien-cuu/facebook/competitor-sheet.md` (and `san-pham/<slug>/nghien-cuu/meta-ad-library.md`) when Facebook was the scraped platform; otherwise `san-pham/<slug>/dung/facebook/reach-check.md`, marked "(chưa kiểm chứng)".
- The brief `san-pham/<slug>/brief.md` (the link, the owner's account facts, owner notes) and `san-pham/<slug>/nghien-cuu/product-facts.md`.
- Count with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py caption <caption.md> --platform facebook` and fix every FAIL.

## 2. Layout & SEO
- **Before "Xem thêm" (~125 characters):** hook + main keyword + the label. Line 1 is the hook with the keyword, line 2 is `#QuangCao · Link tiếp thị liên kết` (or the label first, then the hook).
- **Caption hook:** a question or a moment from the reader's own life, in the customer's words ("Nhà mình cũng vậy hả mẹ?"). It must work for someone who never plays the video, and tell the same story as the video: unrelated padding, generic tips or keyword lists make the post ineligible for recommendation to non-followers (Recommendation Guidelines, checked 19-10-2026).
- **Length:** 80–200 words, hashtags included.
- **Hashtags:** 2–4, counting #QuangCao (earlier run, 19/10/2026). Mix 1 broad · 1 niche/need · 1 branded when there's room. Vietnamese without diacritics, as people type them, at the end. Facebook winners often use few or none, so never pad.
- **Keywords:** the phrase moms search ("bé mấy tháng dùng được…", "cách chọn…", "có nên mua…") in the first sentence and once more where it reads naturally; 2–3 secondary keywords. Read it aloud: if it sounds stuffed, cut.
- **Mobile layout:** short paragraphs with a line break between ideas, ✅ 👉 bullets for benefits, 2–5 emojis. Paragraphs, not one sentence per line for the whole post.
- **Tone:** warm and story-led, the way Vietnamese mothers and real buyers talk in Facebook groups ("mẹ ơi", "nhà mình", "tối qua…"), in the register script.md uses; don't mix "nhé" and "nha". Full words in our copy (no "ko/dc/mn"), no Vietlish mixing (Art. 18.1a). The humanizer pass removes "không chỉ… mà còn…", one-line closers ("Đơn giản vậy thôi."), forced triads, dashes used as connectors, colon reveals, stock phrases ("hãy cùng khám phá", "giải pháp hoàn hảo", "hành trình") and salesy words ("siêu phẩm", "thần thánh", "giá sốc", "chân ái").

## 3. Link route
Pick one per post from the owner's two account facts in the competitor sheet's section 1 or the brief, and name it in the tips file:
1. **Product banner** when the partner link comes from a Facebook affiliate partner (e.g. Shopee Affiliate) and the owner's Page or professional profile is linked: tag the one product. The product must be visible, the Reel longer than 10 s, posted natively on Facebook (not cross-posted from Instagram); no banner in Groups or Live. The banner is exempt from Meta's link quota.
2. **Pinned first comment** otherwise, posted and pinned right after the post, never in the caption body. Since 15-09-2026 a Page in Meta's link test gets 2 link posts or comments a month without Meta One, and extra links show as plain text: say in CẦN LÀM TRƯỚC KHI ĐĂNG whether this post should use the quota.
3. **Groups:** only where the group's rules allow links, and only groups the owner is in.

The link carrier (pinned comment, or the caption next to a banner) repeats the label and the partner line. Only the link the owner sent, word for word; never a built partner code; `[LINK]` until there is one. Never show or say the bare website as the way in, and describe the click path only as the real link behaves. Shopee Affiliate credits an order only within 7 days of the click, so urgency stays honest: a real end date or a practical reason (Shopee Help Center, checked 19-10-2026).

## 4. Disclosure, AI and partner lines
- The label in line 1–2 of the caption and in the pinned comment; a partner line in the caption, e.g. "Mình không phải shop, chỉ là người giới thiệu độc lập." The text label is required even with the Branded content tool ("Nội dung có thương hiệu") on; the tips file says to turn it on and tag the shop's Page only if the page is eligible and the shop agrees.
- AI: when the voice is a realistic TTS or cloned voice, or a shot is realistic AI, the caption carries "Nội dung có sử dụng AI" and the tips file turns on Meta "AI info" (House rule 4: all three marks).

## 5. Pinned comment and reply templates
- **Pinned comment** (when it is the route): the link, the label, the partner line, verbatim in the tips file (LINK + BÌNH LUẬN GHIM / REPLY 1).
- **Comment prompt:** one real question that invites a short story or a choice ("Nhà mẹ ai hay…?"); it also fits Meta's comment-length and relevance signals. Meta's engagement-bait rule covers requests for comments, tags, shares, votes and reactions, so no "comment CÓ/LINK để nhận link", "tag 3 mẹ", "share để nhận…" or vote-bait.
- **Reply templates** (MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN): 2–3 short answers that keep the House rules: no diagnosis, no claim beyond the brief, an age gate where infant rules apply. Inbox / Zalo with a partner code only if the program credits that route, and then it replaces the pinned link as the one CTA.

## 6. Compliance in the caption and comments (Vietnam)
- **Claims:** brief, label, manufacturer or store page only. Quote the shop page word for word in quotation marks, credited ("Trang shop:"). No "chữa khỏi", "100%", "tốt nhất". No comparison with another brand without legal proof (Art. 8.10).
- **Regulated categories:** health supplements: "Thực phẩm bảo vệ sức khỏe" and the disclaimer verbatim, in the House rule 2 wording, also in the caption or the pinned comment. Infant nutrition rules cover comment and inbox replies, gifts named in the post, hashtags aimed at infant parents and the groups chosen; age-gate reply templates when the landing page shows such products.
- **Identity:** the profile or page is never named or styled as the shop. Don't imply personal use unless the owner confirms it (Art. 15a.3a). Never post in groups the owner isn't in, or whose rules forbid promotion; never use a group nickname or anonymous post to hide the affiliate link.
- **Takedowns:** for regulated products the tips file says the owner removes the post within 24 hours if an authority asks (House rule 12).

## 7. Viral playbook for the caption (Facebook, 2025–2026)
Detail and sources: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/facebook.md` (§2B, §3, §5).
1. **The caption tells the same story as the video** (§2). *(official, Recommendation Guidelines, checked 19-10-2026)*
2. **Story questions, never keyword comments** (§5). *(official, 06-10-2026)*
3. **Choose the link route deliberately** (§3). *(official Meta One plans + practitioner reports, 09–10-2026; Shopee × Meta in Vietnam, 22-10-2025)*
4. **Write the phrase moms search into line 1.** Reels show AI suggested searches, and Meta's Forum app answers questions from group posts. *(official, 07-10-2025 and 16-10-2026)*
5. **Posting time is a test:** the owner's "khi người theo dõi online" data if given; otherwise late morning before the lunch break and 20:00–21:30 (+07), marked as a hypothesis. *(study, Buffer 19-10-2026, Sprout 31-03-2026; practitioner)*
6. **Group version:** only when the program and the group allow it: a rewritten 150–250-word value post in the owner's own voice, disclosed, the product as one detail, never pasted across groups; at most 2 groups a day, replies in the first 2–4 hours. *(practitioner, Vietnamese seeding playbook, 2026; official, Meta Spam standard)*

## 8. Done checklist (Facebook caption)
- [ ] Hook, main keyword and `#QuangCao · Link tiếp thị liên kết` sit before "Xem thêm" (~125 characters, counted).
- [ ] 80–200 words (counted); 2–4 hashtags including #QuangCao; keyword in sentence 1 and once more; "(chưa kiểm chứng)" when Facebook wasn't scraped.
- [ ] Link route named (banner / pinned comment / group); never in the caption body; the carrier has the label and partner line; only the owner's link, or `[LINK]`.
- [ ] No comment-keyword, tag, share or vote CTA; AI line when needed; words match script.md.
