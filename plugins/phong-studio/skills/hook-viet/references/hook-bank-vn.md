> **Adapted for phong-studio (2026-12-02)** from the studio's team excerpt `hook-bank-vn.md` (sources credited inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner. **Moved from `noi-dung` to `hook-viet` on 2026-12-02**, with the family index (§0) and six more families (§2, marked *mới*) added from `_vn-mkt-references` and the room's teardown craft.

# Hook bank (Vietnamese): pick the hook family by the problem you are solving

The verbal bank of `hook-viet` (options A/B/C, hook variants, image-post slide 1, ad primary text). It adds a way to **choose** a hook frame by goal. The principles that make a frame work are in `nguyen-tac-loi.md`; the first shots that go with each family are in `hook-hinh-bank.md`; native sentence shapes are in `hook-voice-patterns.md`.

Method from the Static-Ads hook bank by keith-wohnv (keith-wohnv/Static-Ads, `hook-bank.md`, which credits D-Double-U Media's Hook Bank; commit 8d270f6, MIT). The bank has 100 frames in 12 families. Below are the method and a small Vietnamese set adapted to our House rules; the English frames are not copied.

## 0 · Family index (one row per family; the code is the `hook_id` prefix)
Use the code as the first part of `hook_id` (`<lời>-<hình>-<yymmdd><a|b|c>`, e.g. `CH-XB-261202a`; visual codes in `hook-hinh-bank.md`), so the tracker can tell families apart. "Tactics" are names in `hook-tactics.md`, "trigger" the psychological triggers in `hook-writing.md`, "patterns" the cluster numbers in `hook-voice-patterns.md`, "teardown type" the owner's three types (fear, curiosity, striking image), "review #" the faceless-review formulas in `${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/references/review-khong-mat.md`.

| Code | Family | Goal tags | Tactics | Trigger | Patterns | Principles | Teardown type | Review # |
|---|---|---|---|---|---|---|---|---|
| TM | Tò mò | ctr-thap, hook-yeu, lanh | Curiosity, Explainer | Curiosity Gap | 1, 2, 9 | L6, L8 | curiosity | 1 |
| KC | Nỗi khó chịu | lanh | Relatability, If Then, Directive | Pain Agitation | 7, 10 | L4, L5 | fear | 7 |
| BC | Bằng chứng | cvr-thap, nong, niem-tin | Social Proof, Statistic | Social Proof | 1 | L9 | curiosity | 8 |
| CC | Cơ chế | cvr-thap, niem-tin | Explainer, Myth Busting | Contrarian/Myth-Busting | 9 | L7, L9 | curiosity | – |
| DL | Đối lập | cvr-thap, nong | Contrast, Price Anchor | Pattern Interrupt | 8 | L7, L13 | striking image | 5 |
| CT | Câu chuyện | hook-yeu, tu-nhien | Storytelling, Relatability | Pain Agitation, Curiosity Gap | 4 | L8, L12 | curiosity | – |
| TN | Thú nhận | niem-tin, tu-nhien | Confession | Social Proof | 1, 4 | L14 | curiosity | 4 |
| PM | Phá mẫu | ctr-thap, hook-yeu, tu-nhien | Shocking Statement, Direct Address, Demographic Callout | Pattern Interrupt, Identity Call-Out | 5, 7 | L1, L3 | striking image | 6 |
| GP | Gấp (chỉ khi thật) | nong | Urgency, FOMO | Urgency/Stakes | – | L16 | fear | – |
| SO | Con số dẫn đầu *mới* | ctr-thap, lanh | Statistic, Listicle, Reasons Why | Curiosity Gap, Social Proof | 9 | L9, L10 | curiosity | 8 |
| NG | Ngược đời *mới* | ctr-thap, hook-yeu | Contrarian, Myth Busting, Warning | Contrarian/Myth-Busting | 3 | L7, L8 | curiosity | – |
| CH | Câu hỏi của người mua *mới* | lanh, cvr-thap | Question, If Then | Curiosity Gap, Pain Agitation | 2 | L15 | curiosity | 2 |
| LI | Lợi ích trước *mới* | lanh, hook-yeu | Aspirational, How To | Aspiration/Desire | 7 | L5, L10 | curiosity | – |
| UD | Giá, ưu đãi thật *mới* | nong, cvr-thap | Offer Only, Price Anchor | Urgency/Stakes | – | L9, L16 | striking image | 3 |
| ME | Mẹo, cách làm *mới* | lanh, tu-nhien | How To, Listicle | Curiosity Gap | 4 | L10 | curiosity | – |

The room's older formula names map here too: shocking problem → KC or PM; a question that hits a nerve → CH; value promise up front → LI; objection as a question → CH or BC (Phản bác); curiosity gap → TM; contrarian → NG; POV → PM; number/list → SO; common mistake ("Sai lầm mà…") → ME or NG; visual pattern-interrupt → the visual bank (`hook-hinh-bank.md`).

## 1 · Start from the goal, not from a favourite hook
Each frame in the bank carries tags for the problem it fixes. Pick the tag first, then a family:

| Goal tag | The problem | Families to try first |
|---|---|---|
| `ctr-thap` | People scroll past | Tò mò, Phá mẫu, Gọi đúng người, Con số dẫn đầu, Ngược đời |
| `hook-yeu` | They leave in the first 3 s | Tò mò, Phá mẫu, Câu chuyện, Lợi ích trước |
| `cvr-thap` | They click or comment but don't buy | Bằng chứng, Cơ chế, Đối lập (giá), Giá thật, Câu hỏi của người mua |
| `lanh` (TOFU) | First touch, cold viewer | Tò mò, Nỗi khó chịu, Gọi đúng người, Lợi ích trước, Mẹo |
| `nong` (BOFU) | Retargeting, close the sale | Bằng chứng, Đối lập (giá), Giá thật, Gấp (only if true) |
| `niem-tin` | They don't believe it yet | Bằng chứng, Thú nhận, Cơ chế |
| `tu-nhien` | It must feel native, not like an ad | Câu chuyện, Thú nhận, Phá mẫu, Mẹo |

Read the goal from the research and the tracker: a hook type that lost in `creative-tracker.csv` is a reason to switch family, not to rephrase the same one (the learn step: `hoc-tu-tracker.md`).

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
Never "Con bạn biếng ăn?" or "Bạn đang bị…?": Meta's personal-attribute rule (`${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/carousel/meta-ads.md` §5).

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

**Con số dẫn đầu (number-led)** *mới*
- Số mở câu: "[Số thật trên nhãn] [đơn vị], [điều nó có nghĩa với người xem]." ("Tám lăm gam, vừa một bữa khuya.")
- Số rồi vế hai: line 1 the number, line 2 a turn that raises the stakes, never a repeat of line 1 ("Ba bước pha. Bước hai mới quyết định nước dùng.")
- Only label, shop or measured numbers (the owner's own timing in a review); never a percentage of "users" nobody measured.

**Ngược đời (contrarian), about a habit or a common belief, never about health** *mới*
- Lật thói quen: "Ai cũng [thói quen], nhưng [sự thật trên nhãn/hướng dẫn]." ("Ai cũng đổ nước tràn hộp, nhưng hộp có vạch đấy.")
- Cảnh báo nhẹ: "Đừng [làm sai một bước] trước khi xem cái này." (a step of use, never a medical warning)
- Never a myth about the body, a disease, a diet or another brand (House rules 1–2).

**Câu hỏi của người mua (the buyer's question)** *mới*
- Đáng không: "[Sản phẩm] [giá] thì có đáng không? Mình [xem kỹ nhãn / mua thử] rồi." (review: "mua thử" only if he did)
- Băn khoăn thật: "[Câu hỏi thật từ comment hoặc nghiên cứu]?" then the answer from the label in the next line.
- Never "Bạn có biết…?" or "Bạn có đang bị…?" (`loi-noi-viet` A7; Meta personal attributes).

**Lợi ích trước (the benefit first)** *mới*
- Muốn… thì…: "Muốn [kết quả đời thường, không phải sức khỏe] mà khỏi [việc phiền] thì [sản phẩm]."
- Ai cần…: "Ai cần [nhu cầu cụ thể] thì xem cái này." (the need, never the condition)

**Giá, ưu đãi thật (price and real offer)** *mới*
- Mở bằng giá: "[Giá] một [đơn vị], mở ra xem có gì." (review formula 3)
- Combo thật: "Combo [số] [đơn vị] đang [giá] tới [ngày]." Only the shop's price and dated offer, read on the day.

**Mẹo, cách làm (how-to, tips)** *mới*
- Mấy bước: "[Số] bước để [kết quả đời thường] với [sản phẩm]." (the steps as the label says)
- Lỗi hay gặp: "Lỗi hay gặp khi [dùng loại sản phẩm này]: [một bước sai có thật]."

Families in the bank we don't use as written: Before/After and Screenshot (we show no before/after and invent no screenshots), Credentials and Expert stamp unless the credential is real and allowed, Myth families that touch health. From `_vn-mkt-references/hook-formulas-vn.md` we also leave out **Biến đổi cá nhân** (a before/after with personal numbers) and **Mượn uy tín** (doctors, experts, famous brands or celebrities as backing), and keep **Khẩn cấp / dự báo** only as Gấp when the change or offer is real and dated. Its "Thú nhận" examples (money a business lost) are personal results; ours admits a doubt or a limit and answers it with a fact.

## 3 · Rules on every hook
The rules that used to sit here are now the gates and scorecards in `cham-diem.md`: one idea under about 12 words (G4, rule 2); facts only from `product-facts.md`, the shop page or the research, with no invented numbers, reviews, studies, results or first-person results (G1–G3); the House rules check on claims, personal attributes and regulated categories (G1, G5; `meta-ads.md` §5); then `humanizer`, the owner's voice sample ("## Giọng văn mẫu" in the brief) and, for a spoken hook, `loi-noi-viet` (the polish step in `../SKILL.md`). One rule stays here because it is about the bank itself:

5. Record the family and the frame name with each option, so the tracker can show which ones win: the family code goes first in `hook_id` in `creative-tracker.csv` (§0).

---
Method adapted from Static-Ads (keith-wohnv/Static-Ads), Copyright (c) 2026 keith-wohnv, MIT License (https://github.com/keith-wohnv/Static-Ads/blob/main/LICENSE). The goal-tag method and the family names follow `hook-bank.md`; the Vietnamese frames and the House-rule limits are our own. The families marked *mới* and the 3-part and on-ramp ideas draw on `hook-formulas-vn.md` and `content-angles.md` from minhnv0807/ai-business-skills (commit 0360adc, MIT; library copy `memo/skills/marketing/_vn-mkt-references/`), rewritten in house style; no text is copied.
