> **Adapted for phong-studio (2026-12-02)** from the studio's caption, link and comment manual for instagram. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# noi-dung · Content · Instagram: caption, link and comment rules

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

dung (`edit-video-instagram`) reads this file when it writes Instagram's `caption.md` (copied into `1 caption instagram <stamp>.txt`) and the comment keyword, DM template and reply templates in `2 tips-trick instagram <stamp>.txt`. It writes them from the post-caption core in `san-pham/<slug>/kich-ban/script.md` §5. This file narrows the Instagram row of the Layout & SEO table in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md`; it never overrides the House rules.

## 1. Inputs
- `script.md` §5 (the hook line and main keyword, key message, CTA and offer wording, link mechanic, disclosure and AI lines, comment keyword, SEO keywords) and §4 (the mandatory lines). Use their words; never rewrite an offer, a claim or a mandatory line.
- The reach signals: §6 of `san-pham/<slug>/nghien-cuu/instagram/competitor-sheet.md` (and `san-pham/<slug>/nghien-cuu/meta-ad-library.md`) when Instagram was the scraped platform; otherwise `san-pham/<slug>/dung/instagram/reach-check.md`, marked "(chưa kiểm chứng)". Instagram data often sits behind a login wall: when hashtags, audio or posting times are missing or borrowed from another platform, keep the flag ("chưa kiểm chứng trên IG"); never present borrowed signals as Instagram data.
- The brief `san-pham/<slug>/brief.md` (the link, owner notes) and `san-pham/<slug>/nghien-cuu/product-facts.md`.
- Count with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py caption <caption.md> --platform instagram` and fix every FAIL.

## 2. Layout & SEO
- **Before "… thêm" (~125 characters):** hook + main keyword + the label `#QuangCao · Link tiếp thị liên kết` (line 1 hook, line 2 label, or the reverse).
- **Caption for search:** line 1 is the plain phrase a buyer would type; keywords live in the caption, never only in a comment. Instagram search matches usernames, bios, captions, hashtags and places; public professional posts can show in Google since 10-07-2025.
- **Length:** 50–150 words, hashtags included.
- **Hashtags:** 3–5, counting #QuangCao: Instagram allows at most 5 per post (`${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/social/platform-limits.md`), so #QuangCao plus up to 4. Mix 1–2 broad · 1–2 niche/need · 1 branded. Vietnamese tags, not English ones (English tags pull the post into English feeds; earlier run, 19/10/2026). At the end of the caption.
- **Keywords:** the first sentence of the caption and the alt text of the cover (in the tips file, under ẢNH BÌA); 2–3 secondary keywords, never stuffed.
- **Tone:** aesthetic and worth saving, lighter and shorter than Facebook, friendly, never a lecture; the register script.md uses; don't mix "nhé" and "nha". 2–5 emojis. English loanwords only when the customer words use them. The humanizer pass removes "không chỉ… mà còn…", one-line closers, forced triads, dashes used as connectors, colon reveals, stock phrases and salesy words ("siêu phẩm", "thần thánh", "giá sốc").
- **Containers, not like-bait:** name the reference ("Checklist túi đi sinh 12 món"), one honest save line ("📌 Lưu lại…" only when the post is a real reference), one named-person send line. Like requests went with 4.9% fewer likes, save requests with 92% more saves (Metricool, 06-2026).

## 3. Link route
- If the store link is a Shopee Affiliate link and the owner's professional account has linked Shopee Affiliate (open in Vietnam since 01-07-2026), the first route is a product tag on the Reel (shopping icon, "đủ điều kiện nhận hoa hồng"). The feature is rolling out gradually: the owner checks in the app (CẦN LÀM TRƯỚC KHI ĐĂNG), and our text label stays.
- Otherwise captions aren't clickable, and clickable links in posts and Reels are now a paid Meta One allowance (since 15-09-2026), so never plan on one. The CTA names what the DM delivers and gives another way in: "Comment '<KEYWORD>' mình gửi link + <bảng size / cách chọn…> nha · hoặc link ở bio"; the owner then DMs the link with the DM template. Also the link in bio and a Story link sticker. No link text in the caption.
- Only the link the owner sent, word for word; never a built partner code; `[LINK]` until there is one. Never show the bare website as the way in, and describe the click path only as the real link behaves.

## 4. Disclosure, AI and partner lines
- The label in line 1–2 of the caption and in the DM template; a partner line in the caption ("Mình không phải shop, chỉ là người giới thiệu độc lập."). The tips file turns on the Paid partnership label ("Nhãn quan hệ đối tác trả phí") and tags the shop only if the account is eligible and the shop agrees: it costs no reach (Mosseri, 11-11-2024); the text label stays either way.
- AI: when the voiceover is a realistic TTS voice (even with no AI person on screen) or a shot is realistic AI, the caption carries "Nội dung có sử dụng AI" and the tips file turns on Meta "AI info" (House rule 4: all three marks; Nghị định 142/2026 Điều 18).

## 5. Comment keyword, DM and reply templates
- **Comment keyword:** honest only because a DM with the link really follows, and the keyword names the deliverable. Instagram doesn't recommend posts that ask for a specific word just to raise engagement, but says lead flows that really deliver are not engagement bait (05-06-2024). No "tag 3 người bạn", no giveaway bait.
- **DM template:** the link, the label on its own line, the partner line, the deliverable named in the CTA, and the offer with its expiry from script.md. If DMs are ever automated, Meta allows one private reply per commenter within 7 days, so the first DM carries everything (Meta developer docs, 10-2026).
- **Reply templates** (MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN): 2–3 short answers. End the caption with one answerable question ("Bé nhà mình mấy tháng rồi?": questions drew 36.7% more comments, Metricool 06-2026), and tell the owner to reply in the first hours: 70% of views come in the first 3 days.

## 6. Compliance in the caption and comments (Vietnam)
- **Claims:** brief, label, manufacturer or store page only. Shop-page quotes word for word in quotation marks, credited ("Trang shop:"). No "chữa khỏi", "100%", "tốt nhất". Sell the use (routine, how-to, texture, who it suits), never a health or body outcome: Instagram doesn't recommend posts that sell on health claims, and regulators have fined "personal experience" claims.
- **Regulated categories:** health supplements: "Thực phẩm bảo vệ sức khỏe" and the disclaimer verbatim, in the House rule 2 wording, wherever the caption makes the product claim. Infant nutrition rules cover DMs sent after the keyword, gifts named in the post and hashtags aimed at infant parents; age-gate the DM template when the landing page shows such products.
- **Identity:** the account is never named or styled as the shop. Don't imply personal use unless the owner confirms it (Luật 75 Điều 15a); the E-commerce Law 2025 bans fake reviews.
- **Takedowns:** for regulated products the tips file says the owner removes the post within 24 hours if an authority asks (House rule 12).

## 7. Viral playbook for the caption (Instagram, 2025–2026)
Detail and sources: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/instagram.md` (§2.2, §3, §5).
1. **One person, one problem:** open on her situation in her words, not the product name; sends weigh most for reaching non-followers. *official (Mosseri) 22-01-2025*
2. **Caption for search** (§2). *official 08-2021 · 07-2025*
3. **Sell the use, not the outcome** (§6). *official (recommendation guidelines; Luật 75)*
4. **Link route** (§3). *official 01-07-2026 · 05-06-2024*
5. **Posting time:** the reach signals' time, or a test window (+07) Wed/Thu 19:00–22:00, Wed 11:30–13:00, Sun 20:00–22:00 marked "khung thử"; avoid Friday and Saturday. *study (Buffer) 01-2026*
6. **Collab:** for the strongest post, the owner may invite a real mom creator or the shop as a Collab (both must accept; disclose the relationship). *study (Emplifi) 03-2025*

## 8. Done checklist (Instagram caption)
- [ ] Hook, main keyword and `#QuangCao · Link tiếp thị liên kết` sit before "… thêm" (~125 characters, counted).
- [ ] 50–150 words (counted); 3–5 hashtags including #QuangCao, never more than 5; Vietnamese tags; borrowed or unscraped signals flagged.
- [ ] No link in the caption; Shopee product tag (if eligible), keyword DM template naming the deliverable (with label), bio link and Story sticker in the tips; only the owner's link, or `[LINK]`.
- [ ] No health or body outcome promised; AI line when needed; alt text with the keyword; words match script.md.
