> **Adapted for phong-studio (2026-12-02)** from the studio's caption, link and comment manual for threads. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# noi-dung · Content · Threads: post, link and reply rules

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

dung (`edit-video-threads`) reads this file when it writes Threads' `caption.md` (the main post, copied into `1 caption threads <stamp>.txt`) and the reply chain, topic tag and reply templates in `2 tips-trick threads <stamp>.txt`. It writes them from the post-caption core in `san-pham/<slug>/kich-ban/script.md` §5. This file narrows the Threads row of the Layout & SEO table in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md`; it never overrides the House rules.

## 1. Inputs
- `script.md` §5 (the hook line and main keyword, key message, CTA and offer wording, link mechanic, disclosure and AI lines, SEO keywords) and §4 (the mandatory lines). Use their words; never rewrite an offer, a claim or a mandatory line.
- The reach signals: §6 of `san-pham/<slug>/nghien-cuu/threads/competitor-sheet.md` (topic tags, link placement, the conversation hooks that drew replies; and `san-pham/<slug>/nghien-cuu/meta-ad-library.md`) when Threads was the scraped platform; otherwise `san-pham/<slug>/dung/threads/reach-check.md`, marked "(chưa kiểm chứng)". Threads metrics are often thin: say what is proven and what isn't.
- The brief `san-pham/<slug>/brief.md` (the link, owner notes) and `san-pham/<slug>/nghien-cuu/product-facts.md`.
- Count with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py caption <caption.md> --platform threads` and fix every FAIL.

## 2. Layout & SEO
- **First line:** the hook with the keyword: an opinion, a warning, or a common belief turned into a question, in customer words. Line 1 or 2: `Quảng cáo · Link tiếp thị liên kết`, written without #, because Threads turns the first #word into the post's only topic tag (earlier runs, 19/10/2026). If the owner insists on `#QuangCao`, warn that it becomes the topic tag.
- **Length:** ≤ 500 characters per post, including the topic tag and any link, and the same for every reply. The counter normalises to NFC, counts each emoji as 2, adds the topic tag's length + 1 and keeps 10 characters of headroom; write the count next to the text ("468 + topic = 477/500"). The owner re-checks in the composer; limits change.
- **Topic tag:** exactly one, set in the composer's topic field, never typed with #. Prefer a Vietnamese topic (an English one pulls the post into English feeds). If it couldn't be verified, mark it "chưa kiểm chứng" and give a fallback.
- **Keywords:** in the first line; a secondary keyword once in the body if it reads naturally.
- **Layout:** 2–4 short paragraphs with plain line breaks, 2–5 emojis at most (each counts as 2). No walls of bullets, no one-sentence-per-line posts. The main post ends with "👇" when a chain follows.
- **Tone:** conversational, like friends chatting ("tám chuyện"): the partner's own observations ("mình đọc kỹ trang shop rồi…"), never invented results; the register script.md uses. Light Vietnamese slang is fine ("mấy bà", "xỉu"; use "ba mẹ" or "mọi người" when dads are in the brief); no English slang, no teencode ("ko/k/hok", "j", "z", "dc") (Art. 18.1a). The humanizer pass removes "không chỉ… mà còn…", one-line closers, forced triads, dashes used as connectors, colon reveals, stock phrases and salesy words.

## 3. Link route
- In the author's own first reply (reply 1), with the label and the partner line; the main post says "Link ở reply 👇". It is about readability and carrying the label twice, not a penalty: Mosseri said links are not downranked (11-2024). Never bury the link deeper in a chain.
- Only the link the owner sent, word for word, with no third-party shortener (Shopee's affiliate rules forbid them); never a built partner code; `[LINK]` until there is one. Never post our link under someone else's post. Never show the bare website as the way in, and describe the click path only as the real link behaves.

## 4. Disclosure, AI and partner lines
- The label in line 1–2 of the main post and again in the link reply; the partner line in the link reply ("Mình không phải shop, chỉ là người giới thiệu độc lập."). The tips file says to switch on "Mark as paid partnership" (the composer's ⋯ menu) if the account shows it.
- AI: when needed, all three marks (House rule 4): the AI chip on the video, the line "Nội dung có sử dụng AI." under line 1 of the main post (counted in the 500), and the composer's "Add AI label" if it is there (described in the Threads Help Center; check).

## 5. Reply chain and reply templates
- **Chain:** reply 1 = link + label + partner line; then one point per reply; the last reply recaps and repeats the closing question. Each reply ≤ 500 characters, verbatim in the tips file in posting order, each headed "Reply N".
- **Closing question:** real, answerable in one word or a number ("Bạn từng gặp trường hợp số mấy?"). No "Đồng ý không?" or "Mọi người nghĩ sao?" filler.
- **Reply plan** (MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN): three author follow-ups: ask why ("Số 2 hả, vì bé hay … đúng không?"), add one sourced fact ("Trang shop ghi: …"), and point to the next reply. Meta ranks replies-to-replies in the past hour and the past 6 hours (official, 07-03-2025). One follow-up per real reply; never reply to yourself to fake depth. Remind the owner to answer real replies in the first 1–2 hours and look once more before 6 hours. Answer criticism with a fact or "để mình hỏi shop".
- **Bait strings we never write:** "comment 'có'/'1' để nhận link", "ib để nhận", "thả tim nếu…", "tag 3 người", "share để nhận quà", "minigame", "comment số may mắn", "repost để được giảm" (Meta excludes contests, giveaways and engagement bait from recommendations, 21-10-2024).

## 6. Compliance in the posts and replies (Vietnam)
- **Claims:** brief, label, manufacturer or store page only, in every reply as well as the main post. Shop-page quotes word for word in quotation marks, credited ("Trang shop:", varied naturally across replies). No "chữa khỏi", "100%", "tốt nhất".
- **Regulated categories (Nghị định 342/2025):** supplements need "Thực phẩm bảo vệ sức khỏe", the product name, the responsible organisation's name and address, and the disclaimer in the House rule 2 wording; cosmetics their name, function, notifying organisation and warnings; complementary food for under 24 months the two House rule 2 sentences. They go in the post that makes the claim, never only in a later reply. If 500 characters can't hold them, a text attachment on that post may (uncertain: put it under CẦN LÀM TRƯỚC KHI ĐĂNG). Infant nutrition rules cover replies to readers and gifts named in the post.
- **Identity:** the account is never named or styled as the shop. Don't imply personal use unless the owner confirms it (Art. 15a.3a).
- **Originality:** borrow the conversation pattern, never the wording, series name or recurring opener of the post you copied. A new post needs a new angle, and each post gets one link reply.
- **Takedowns:** for regulated products the tips file says the owner removes the post within 24 hours if an authority asks (House rule 12).

## 7. Timing
Use the reach signals' test window. Without one, propose 20:00–22:00 Tue–Thu, 11:30–13:00 or 07:00–09:00, marked "giả thuyết cần test" (QSearch Taiwan, study, 25-02-2026), rather than Buffer's global mornings. Detail and sources: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/threads.md` (§2.2, §3, §4).

## 8. Done checklist (Threads posts)
- [ ] Every post and reply ≤ 500 characters including the topic tag and link, counted, with the count written next to it.
- [ ] No # anywhere in the pasted text; one Vietnamese topic tag for the composer, with a fallback, marked if unverified.
- [ ] Hook and keyword in line 1; the label in line 1–2 of the main post and in the link reply; the link in reply 1; only the owner's link, or `[LINK]`.
- [ ] The main post ends with an easy, real question, repeated in the last reply; three author follow-ups in the reply plan; no bait string; words match script.md.
