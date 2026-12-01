> **Adapted for phong-studio (2026-12-02)** from the studio's team excerpt `hook-bank-vn.md` (sources credited inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Hook bank (Vietnamese): pick the hook family by the problem you are solving

A short working excerpt for noi-dung (options A/B/C, hook variants, image-post slide 1, ad primary text). It adds a way to **choose** a hook frame by goal; `hook-writing` (triggers, awareness stages) and `hook-voice-patterns` (native sentence shapes) still do the writing.

Method from the Static-Ads hook bank by keith-wohnv (keith-wohnv/Static-Ads, `hook-bank.md`, which credits D-Double-U Media's Hook Bank; commit 8d270f6, MIT). The bank has 100 frames in 12 families. Below are the method and a small Vietnamese set adapted to our House rules; the English frames are not copied.

## 1 · Start from the goal, not from a favourite hook
Each frame in the bank carries tags for the problem it fixes. Pick the tag first, then a family:

| Goal tag | The problem | Families to try first |
|---|---|---|
| `ctr-thap` | People scroll past | Tò mò, Phá mẫu, Gọi đúng người |
| `hook-yeu` | They leave in the first 3 s | Tò mò, Phá mẫu, Câu chuyện |
| `cvr-thap` | They click or comment but don't buy | Bằng chứng, Cơ chế, Đối lập (giá) |
| `lanh` (TOFU) | First touch, cold viewer | Tò mò, Nỗi khó chịu, Gọi đúng người |
| `nong` (BOFU) | Retargeting, close the sale | Bằng chứng, Đối lập (giá), Gấp (only if true) |
| `niem-tin` | They don't believe it yet | Bằng chứng, Thú nhận, Cơ chế |
| `tu-nhien` | It must feel native, not like an ad | Câu chuyện, Thú nhận, Phá mẫu |

Read the goal from the research and the tracker: a hook type that lost in `creative-tracker.csv` is a reason to switch family, not to rephrase the same one.

## 2 · The families, with Vietnamese frames
Each frame is a shape to fill from `product-facts.md`, the research and the owner's voice sample. `[…]` slots are filled with real facts only.

**Tò mò (curiosity)**
- Vòng mở: "Có một điều về [loại sản phẩm] mà ít ai để ý…" (the answer comes from the label or the research, never from a claimed personal result)
- Lý do thật: "Lý do thật mà [tình huống quen] không phải tại [điều ai cũng nghĩ]."
- Chi tiết lạ: một con số cụ thể, có thật, đặt ở đầu câu ("100 ml, đúng một hộp vừa cặp…").

**Nỗi khó chịu (pain), told as a moment, never as the viewer's condition**
- Tấm gương: "Giờ ăn xế, [bé đòi nước ngọt], mình thì [phản ứng thật]…"
- Cái giá của việc chần chừ: "[Việc nhỏ] mỗi ngày, cộng lại một tháng là […]."
- Không còn: "Hết cảnh [rắc rối cụ thể] mỗi sáng."
Never "Con bạn biếng ăn?" or "Bạn đang bị…?": Meta's personal-attribute rule (`carousel-copy-vn/references/meta-ads.md` §5).

**Bằng chứng (proof), real and sourced only**
- Con số đếm được: "[Số] lượt bán trên [shop]" exactly as the shop page shows it, with the date read.
- Câu khen thật: a quote from a real public review, word for word, with its source, without the reviewer's name or photo. Never write a review, and never put it in an AI presenter's mouth.
- Phản bác: "Mấy mẹ hay hỏi: [băn khoăn thật từ comment]. Đây là câu trả lời trên nhãn: […]."

**Cơ chế (mechanism)**
- Một chi tiết nhỏ: "Khác biệt nằm ở [thành phần/quy trình có trên nhãn]."
- Không phải phép màu: "Không thần kỳ gì đâu, chỉ là [sự thật đơn giản]."

**Đối lập (contrast), against a habit, never a named rival**
- Cách cũ / cách mới: "Trước mình [thói quen], giờ [cách mới với sản phẩm]."
- Đổi góc giá: "[Giá] một hộp, rẻ hơn [một khoản quen thuộc]." Only with the shop's real price on the day.

**Câu chuyện (story)**
- Tình cờ phát hiện: "Đi siêu thị mua [thứ khác], thấy cái này…"
- Một ngày của: a beat-by-beat everyday moment where the product appears naturally.
- "Mình xem giùm rồi": "Mình đọc kỹ nhãn [sản phẩm] để mấy mẹ khỏi phải đoán." (what the speaker checked, never a result such as "dùng 2 tuần thấy khác hẳn")

**Thú nhận (confession)**
- Người hoài nghi: "Lúc đầu mình cũng nghĩ [nghi ngờ phổ biến]…" (a doubt answered by a fact, not by a result)
- Sự thật hơi ngại: an honest small admission that makes the rest believable.

**Phá mẫu (pattern break)**
- Mở lạnh: start mid-action, no greeting.
- Góc nhìn POV: "POV: [tình huống rất cụ thể]."
- Gọi đúng người: "Mẹ nào [hành động cụ thể, không phải bệnh] thì xem cái này."

**Gấp (urgency), only when true**
- Hạn thật: "[Ưu đãi] của shop đến [ngày]." Only the shop's own dated offer, never a made-up countdown.
- Theo mùa: tied to a real moment (năm học mới, Tết, mùa nóng).

Families in the bank we don't use as written: Before/After and Screenshot (we show no before/after and invent no screenshots), Credentials and Expert stamp unless the credential is real and allowed, Myth families that touch health.

## 3 · Rules on every hook
1. One hook, one idea, under about 12 words for slide 1 or the first spoken line.
2. Facts only from `product-facts.md`, the shop page or the research; no invented numbers, reviews, studies or results, and no first-person results (${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md, House rule 4).
3. Run the House rules check: claims, personal attributes, regulated categories (meta-ads.md §5).
4. Then `humanizer`, then the owner's voice sample ("## Giọng văn mẫu" in the brief); a spoken hook also goes through `loi-noi-viet`.
5. Record the family and the frame name with each option, so the tracker can show which ones win (`hook_id` in `creative-tracker.csv`).

---
Method adapted from Static-Ads (keith-wohnv/Static-Ads), Copyright (c) 2026 keith-wohnv, MIT License (https://github.com/keith-wohnv/Static-Ads/blob/main/LICENSE). The goal-tag method and the family names follow `hook-bank.md`; the Vietnamese frames and the House-rule limits are our own.
