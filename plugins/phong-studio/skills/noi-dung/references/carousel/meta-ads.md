> **Adapted for phong-studio (2026-12-02)** from the studio's team reference `carousel-copy-vn/references/meta-ads.md`. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Meta ads rules for image posts and carousels

Shared reference for `carousel-copy-vn` (noi-dung, the words) and `carousel-still` (dung, the layout). The two copies are identical; change both together. Read 2026-10-26. Meta changes these pages without notice, so re-check the sources before a big spend.

The team posts organically and the owner posts by hand. A boosted post is an ad: it goes through ad review and gets the Advantage+ settings below. Write and lay out every image post as if it will be boosted.

## 1 · Placements and sizes
| Placement | Ratio we deliver | Notes |
|---|---|---|
| Facebook and Instagram Feed, single image | 4:5, 1080×1350 | 1:1 also runs |
| Instagram Feed carousel | 4:5 (or 1:1) | every card the same ratio |
| Facebook Feed carousel | Meta's spec is 1:1 | a 4:5 card can be shown cropped to 1:1 |
| Stories and Reels (FB and IG) | 9:16, 1080×1920 | safe zone below |

- **Facebook Feed carousel crop:** keep the key content (hook text, product, CTA) inside the central 1080×1080 of a 1080×1350 card, that is between y = 135 and y = 1215. Combined with our own safe area (top 8%, bottom 12%), slide text sits between y = 135 and y = 1188.
- **Stories and Reels safe zone:** keep text, logos and the product out of the top 14% (269 px), the bottom 35% (672 px) and 6% (65 px) on each side of a 1080×1920 frame. If the ad carries a disclaimer, keep the bottom 40% (768 px) clear. Meta's diagram also marks a right-hand column (about 21% wide) where the clear area rises to 40%: keep the action-button side empty.
- On screens taller than 9:16, Meta may zoom the creative and crop outside the safe zone. In Ads Manager, switch on the "Safe zone" guardrail and look at the yellow overlay.

## 2 · Carousel cards
- **Same ratio on every card.** Meta shows a carousel at one ratio; a card with a different ratio gets cropped.
- **Card 1 must stand alone.** Most people see only card 1. It carries the hook and shows the product, and it must make sense without card 2.
- **Every card makes sense on its own.** Meta can reorder cards ("show the best-performing cards first", "Highlight carousel card"). Switch that off when the story needs the order, and still write each card so it survives out of order.
- One idea per card, the CTA on the last card, never the link in the image (it goes in the post text or the pinned comment).

## 3 · Less text in the image
- The 20% text rule is gone (since September 2020): Meta no longer penalises image text in delivery.
- Meta still says images with less than 20% text generally perform better, and heavy image text can raise costs. Put the message in the primary text and headline; keep the image to a hook line or a short label.
- Our caps (25 words a card, 12 on card 1) already fit this. When in doubt, cut words before shrinking type.
- Meta's recommended field lengths: primary text 50–150 characters on Facebook (Instagram cuts at about 125), headline about 27 characters on Facebook and 40 on Instagram.

## 4 · Turn off Advantage+ creative enhancements
Meta can change an ad after upload: crop or expand the image with generated pixels, add text overlays, rewrite or move our text, generate backgrounds, adjust brightness and contrast, add music or animation, translate. Generated pixels can redraw the pack, and rewritten text can add a health claim we never wrote. Tell the owner, in `2 tips-trick <platform> <stamp>.txt`, to do this before any boost or ad:

1. **Ad level (every ad, every time):** Ad creative → Advantage+ creative (older screens: "Standard enhancements") → Edit → switch off at least: Visual touch-ups, Add overlays, Text improvements, Enhance media text, Text generation, Image generation, Generate backgrounds, Expand image, Adjust brightness and contrast, Add animation, Add music, Translate text. Then open Advanced preview → the Advantage+ creative tab: some switches live only there. Check "Review defaults" for anything on by default.
2. **Account level:** Ads Manager → Advertising settings → Creative features → untick "Test new creative features". Meta documents this as the only account-wide switch, and it covers test features only. It does not turn the standard enhancements off, so step 1 is still needed.
3. **Duplicates reset.** A duplicated or imported ad starts again from Meta's defaults. Check step 1 again on every copy.
4. **Check each placement's preview** (Feed, Stories, Reels, the Facebook Feed carousel crop) before publishing. Nothing important may sit under the interface or outside the crop.

## 5 · Policy traps
**Personal attributes (Meta Advertising Standards, "Privacy violations and personal attributes").** An ad may not assert or imply that the viewer or their family has a personal attribute: health or medical condition, age, financial status, and so on. "Bạn/con bạn" + a condition is the trap.
- No: "Con bạn biếng ăn?", "Bé nhà bạn hay ốm vặt?", "Bạn đang thiếu ngủ?", "Mẹ bỉm đang stress?".
- Yes: talk about the moment or the product. "Giờ ăn xế mà bé chỉ đòi nước ngọt…", "Hộp nhỏ, bỏ vừa cặp đi học", "Mấy mẹ hay hỏi: nước ép này có đường không?" (the speaker's own story, or a general situation).
- Allowed: "you/bạn" without an attribute, a passing mention of an age group, describing the product.

**Exaggerated health claims (Meta "Unacceptable Business Practices", and "Health and Wellness").** No deceptive or exaggerated claims about health benefits. No clickbait in a health context: no sensational wording, no promised result in a fixed time.
- At risk: "tăng đề kháng", "hết biếng ăn", "giúp bé cao lớn", "khỏe hơn sau 7 ngày", "bác sĩ khuyên dùng" (unless proven and allowed).
- Safe: the label's own facts, quoted word for word with their source line (`Nguồn dữ kiện`). Vietnamese law says the same: ad content must be truthful and must not mislead about function or effect (Luật Quảng cáo, Article 19 as amended by Law 75/2025/QH15).

**Supplements and dietary products are 18+ on Meta.** Ads that promote dietary, health, or weight-loss and weight-gain products and services must target people aged 18 or older. A kids' drink or snack sold as "health" or "nutrition" is in this class: the post speaks to parents, and the owner sets the age to 18+ when boosting. No statements of inferiority about appearance.

**Vietnamese law for products for young children.**
- **Banned from advertising** (Luật Quảng cáo, Article 7.4): breast-milk substitutes for children under 24 months, supplementary nutrition products for children under 6 months, feeding bottles and artificial teats. If the label says the product is for a child under 24 months, stop and ask the owner before any copy or image.
- **Complementary foods for children under 24 months** (Decree 342/2025/NĐ-CP, Article 6, in force 15/02/2026) must open with "Sản phẩm này là thức ăn bổ sung và được ăn thêm cùng với sữa mẹ dùng cho trẻ trên 06 tháng tuổi" and carry "Sữa mẹ là thức ăn tốt nhất cho sức khỏe và sự phát triển toàn diện của trẻ nhỏ".
- **Milk and nutrition products for young children** outside Article 7.4 must name the product and the responsible company with its address (Decree 342/2025, Article 6.1).
- **Health supplements** ("thực phẩm bảo vệ sức khỏe") must carry that phrase and "Thực phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh" (Decree 342/2025, Article 5). Where a warning is required, it must be clear, in a contrasting colour and no smaller than the ad's other text (Article 19.2 as amended).
- Mandatory sentences are real HTML text from `slides.md`, never drawn by the image model.

## 6 · Pre-flight check before a boost
Run it on the finished slides or video, after QA and before the owner boosts. It adds the audit steps of `ads-creative` (claude-ads) to §1–§5.
1. **Specs are current.** Placement sizes, safe zones, text lengths and the enhancement switches change without notice. Check them against the Ads Manager screen the owner will use. If a spec can't be confirmed, write "cần kiểm tra" in the tips file; don't guess.
2. **One concept, many sizes is not a test.** A 4:5 card and its 9:16 resize are coverage of one concept. A test needs different concepts (different angle, layout or hook): see `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/static-ad-families-vn.md` §1.
3. **Every placement preview passes.** The hook, the product, the brand and any required notice are readable in each preview (Feed, Stories, Reels, the Facebook Feed carousel crop), not only inside a pixel zone on paper.
4. **Carousel cards are separate assets.** Each card has its own file, its own text and its own source line; card 1 stands alone (§2).
5. **Asset list in the tips file.** One line per delivered file: concept and angle, placement, ratio and size, format (and length for video), the source of every image (real shop photo, Higgsfield job, our render), the music licence where there is music, the QA result, and "Advantage+ creative: off" once the owner confirms.
6. **Keep three things apart in any review:** creative quality (hook, clarity, fit), format compliance (sizes, safe zones, rules) and measured results. A post that breaks a rule is fixed even if it performs; a post that performs badly is not "non-compliant".
7. **Fatigue comes from numbers over time, not age.** Call a post tired only from falling 24-hour and 7-day results in `results/creative-tracker/<platform>.csv`, never because it is "old". Don't promise a refresh cadence, a number of creatives or a "best ratio".
8. **People judge feeling and culture.** Whether a line is warm, awkward or tone-deaf for Vietnamese parents is the owner's call after our checks, not a score.

## Sources (all read 2026-10-26)
- Meta Transparency Center, "Privacy Violations and Personal Attributes": https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes (Vietnamese version: `/vi-vn/` in the same path)
- Meta Transparency Center, "Health and Wellness": https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness
- Meta Transparency Center, "Unacceptable Business Practices": https://transparency.meta.com/policies/ad-standards/fraud-scams/unacceptable-business-practices
- Meta Ads Guide and the Business Help article "Text overlays and the safe zone in Stories and Reels ads", as quoted and measured by https://terrads.com/blog/meta-safe-zones-are-percentages (guide read by them 2026-10-16) and https://www.solidlabs.com/social-safe-zones (checked 2026-08-07). Meta's help page renders by script, so it was not read directly.
- Advantage+ creative enhancements: Meta's "Turn off Advantage+ creative enhancements in Meta Ads Manager", as summarised by https://mockingbird.digital/blog/advantage-plus-creative-enhancements (2026-10-09); the account-level limit from https://adlio.ai/blog/turn-off-advantage-plus-creative-enhancements (2026-08-30) and https://www.jonloomer.com/meta-advertising-settings/ (2026-01-26).
- 20% text rule removed, less text still recommended: Facebook's statement to advertisers (September 2020), quoted at https://openmoves.com/blog/two-facebook-instagram-ads-platform-changes-with-big-impact-this-q4/; field lengths from https://help.metadata.io/portal/articles/what-are-the-limitations-for-ad-text
- Luật Quảng cáo 2012, consolidated text 04/VBHN-VPQH (2025), Articles 7 and 20: https://thuvienphapluat.vn/van-ban/Thuong-mai/Van-ban-hop-nhat-04-VBHN-VPQH-2025-Luat-Quang-cao-650898.aspx; Law 75/2025/QH15 amending it (16/06/2025): https://congbao.chinhphu.vn/van-ban/luat-so-75-2025-qh15-45566.htm
- Decree 342/2025/NĐ-CP (26/12/2025, in force 15/02/2026), Articles 5 and 6: https://camnangphapluat.com/van-ban/quy-dinh-chi-tiet-mot-so-dieu-cua-luat-quang-cao-185624 and https://luatvietnam.vn/linh-vuc-khac/yeu-cau-bat-buoc-doi-voi-noi-dung-quang-cao-tu-15-2-2026-883-106300-article.html
- Pre-flight check (§6): the `ads-creative` skill of claude-ads by Daniel Agrici (AgriciDaniel/claude-ads, `skills/ads-creative/SKILL.md` and `references/meta-creative-specs.md`, commit fc3908e, MIT License, Copyright (c) 2026 Daniel Agrici), rewritten in our own words.
- Not a lawyer's opinion. When a product touches a regulated category, the owner decides.
