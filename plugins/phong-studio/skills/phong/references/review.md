# Review: the faceless product review (mode `review`)

Owner request 02/12/2026: "video review sản phẩm không lộ mặt": hands, unboxing, close-ups, in-use shots, a Vietnamese voiceover and captions, no face. The owner's own footage is the picture; generated shots only fill the gaps he approved. Before any work starts the room asks for his resources, and when something is missing it asks again, or asks him to approve generating the missing shots with Flow or Higgsfield.

Tool: `python -X utf8 "${CLAUDE_PLUGIN_ROOT}/scripts/tai_nguyen.py" <cmd> <slug>` (inventory, contact sheets, tags, the match against the shot list, the owner messages, reminders). Run it from the workspace (or add `--home <workspace>` before the command). Shot types: `hook`, `mo-hop`, `can-chat-lieu`, `dang-dung`, `ket-qua-that`, `bao-bi`, `gia-cta`, `b-roll` (`tai_nguyen.py loai` lists them with the categories).

## Owner decisions for this mode (02/12/2026; they narrow the House rules for `review` only)
1. **His own photos and footage are the main visuals.** This narrows the 29/10 rule "the owner's phone photos are for reading the label only" for this mode. Listing photos he forwards are used with motion, crop and the price card, never posted as they are (House rule 6).
2. **The voice speaks as the owner, in the first person, and only about what his notes say** (`## Ghi chú trải nghiệm` in the brief, verbatim and dated). This replaces "the voice speaks as an independent partner" for this mode only.
3. **Labels, copyright and paperwork are the owner's.** The room adds no label step, no label check and no label gate, and never blocks on them. The posting pack carries at most one reminder line, the KOL rule (`kol-run`): "only the reminder in the tips file; the owner switches on the platform AI label". The platform disclosure facts are information for him in `skills/dang-bai/references/nen-tang/<platform>.md` §5; nobody checks them.
4. Choosing "Dựng bằng Flow" at Cổng 0 also accepts Flow's "Quyền sử dụng hình ảnh này" dialog for the product photos he sent and the official packshots; the gate message says so (rights are his call, decision 3).
5. The content-honesty rules below stay, always.

**Defaults the owner set (02/12/2026; config keys in `.phong/config.json`):**
- Reminder for missing files: one push 12 hours after the ask, at most 2 per ask, none from 22:00 to 07:00 (`nhac_tai_nguyen_sau_gio` 12, `nhac_tai_nguyen_toi_da` 2, `gio_yen_lang` "22-7").
- Voice: the approved AI voice from `giong-doc.md` by default; "tự thu" (he records it) when he says so (`review_giong` "ai" | "tu-thu").
- Under 50% of the runtime from his own footage: offer "Tôi quay thêm" or the Gọn mode (`review_ty_le_toi_thieu` 0.5; `khop` warns).
- Choosing Flow is consent to Flow's image-rights box for his own photos (decision 4).
- Health and beauty claims in his notes are not voiced unless the maker states them (honesty rule 3).
- No phone-page upload for now: he sends attachments in chat (intake step 5).
- In the weekly schedule, footage is asked once per product per week, for all its review slots (`lich-tuan.md`).

## Honesty rules (content; written into every agent's review reference)
1. **No fake results.** A generated shot never shows a result the product hasn't been shown to give: no before/after, no health, beauty, weight or body result, never a generated `ket-qua-that`. `tai_nguyen.py khop` refuses an AI file for `ket-qua-that` and never offers Flow or Higgsfield for it.
2. **No fake "đang dùng thật" proof.** Generated `mo-hop`, `dang-dung` and `b-roll` shots are illustrations: the voice over them names the step or the product, never "đây là mình đang dùng", "nhìn nè" or any line that presents the shot as the owner's own use.
3. **No invented personal experience.** The voice claims only what the owner wrote: how long he used it, what he liked, what he didn't, who it suits. Nothing added: no duration, result, feeling, comparison or family reaction he didn't give. Health and beauty effects are not spoken even when the notes say them, unless the product facts carry the same claim (House rule 1); taste, smell, texture, ease of use, delivery and packaging from the notes are fine.
4. **The product shown true to the real one.** Every generated shot starts from a real photo of the product; colour, label, shape, size and parts stay identical; a label is never redrawn (crop it out or cover it with the real packshot).
5. **His footage first.** Generated shots only for the gaps he approved at Cổng 0. When his own footage would cover under half the runtime, it is not a review: `khop` says so and the conductor offers "Tôi quay thêm" or the Gọn mode instead.
6. **Faceless and clean:** no face (mirrors and screens included), no other person, no other brand in frame; prices, vouchers and expiry exactly as the owner gave them; no fake numbers or scarcity.
Why the platforms reward this (information, from `dang-bai/references/nen-tang/`): Meta counts content "filmed or produced directly by" the page owner as original and pushes down re-uploads and low-value edits (`facebook.md` §7, `instagram.md` §7); TikTok makes unoriginal or reproduced content FYF-ineligible, and TikTok Shop's Creator Health Rating deducts points for unoriginal content and exaggerated claims (`tiktok.md` §4, §7).

## Stages, agents and seed minutes
`board.py plan --mode review` queues these (exact FLOWS and seeds: `INTEGRATION-REVIEW.md` at the repo root, until they are merged). Machine time for one platform about 3 h (2 h 30 without gap shots), plus the owner's own time at Cổng 0.

| # | Board stage | Agent · model | Seed (min) | What it does | Writes |
|---|---|---|---|---|---|
| 0 | intake (conductor) | — | — | the resource checklist, the brief, the folder | `brief.md`, `tai-nguyen/`, `tai-nguyen.json` |
| 1 | `facts` | `nghien-cuu` · sonnet | 15 | Job 1 (facts from the maker's page; skipped when they exist). Runs while the owner gathers files | `nghien-cuu/product-facts.md`, `photos/` |
| 2 | `trend*` | `nghien-cuu` · sonnet | 5 per platform | Job 3 (reach check; free) | `dung/<platform>/reach-check.md` |
| 3 | `audit` | `dung` · sonnet | 15 | waits at **Cổng 0, round A** (files); then `kiem`, `contact`, looks at every sheet and photo, `tag`s each usable segment, flags faces, other brands, shake, dark | `tai-nguyen.json`, `tai-nguyen/_contact/` |
| 4 | `shot-plan` @0 | `bien-kich` · sonnet | 10 | the shot list from the notes, the category and the tags (`bien-kich` references `review-khong-mat.md`); `khop` | `kich-ban/shot-list.json` |
| — | **Cổng 0 · Tài nguyên, round B** | | | the gaps and the four options | |
| 5 | `script` | `bien-kich` · opus | 15 | script.md on the shot list, from the notes and the facts | `kich-ban/script.md` |
| 6 | `review` @2 | `kiem-duyet` · sonnet | 8 | combined review + `review-cham.md` R1 | `qa/review-script.md` |
| — | **Cổng 2 · Duyệt chi phí** | | | music, voice, the exact gap-shot quote inside the Cổng 0 cap | |
| 7 | `voice` | `bien-kich` · sonnet | 8 | ElevenLabs long inputs, or the owner's own recording | `kich-ban/voice/` |
| 8 | `gap-shots` | `san-xuat-hinh` · sonnet | 30 | Flow or Higgsfield per `san-xuat-hinh` references `review-bu-canh.md`; dropped when nothing is generated | `tai-nguyen/_ai/`, `kich-ban/take-log.md` |
| 9 | `master` @3 | `dung` · opus | 30 | the review cut in HyperFrames (`dung` references `review-dung.md`) | `kich-ban/hf/`, `rough-cut.mp4`, `edit-package.md` |
| — | **Cổng 3 · Xem bản dựng** | | | | |
| 10 | `edit*` | `dung` · opus first, sonnet others | 20 per platform | per platform, as in Gọn | `dung/<platform>/…` |
| 11 | `final-check*` | `kiem-duyet` · sonnet | 5 per platform | `qa-tu-dong.sh` + `review-cham.md` R2 | `qa/final-<platform>.md` |
| 12 | `fix*` | `dung` · sonnet | 10 per platform | one pass from the list; files to `results/` | |
| 13 | `caption*` | `noi-dung` · sonnet | 4 per platform | caption + tips; the one reminder line | `dung/<platform>/caption.md`, `tips.md` |
| 14 | `posting*` @4 | `dang-bai` · sonnet | 5 per platform | posting pack, **Cổng 4**, Buffer or manual | `results/…` |

Note: the board stage `review` (the script review) is not the mode `review`; job IDs read `<slug>-review`.

## Intake: `review <link or product name> [platform …]`
1. Slug from the product name or link (lowercase, digits, hyphens). An existing `san-pham/<slug>/brief.md`: ask whether to continue or start again.
2. **Send the checklist first, before anything else is dispatched:**
   - `tai_nguyen.py kiem <slug> --nganh <category> --ten "<Tên sản phẩm>"` (creates `san-pham/<slug>/tai-nguyen/`). Categories: `do-an`, `my-pham`, `gia-dung`, `thoi-trang`, `cong-nghe`, `me-be`, `khac`; when the category isn't obvious from the link, ask it in the same message and use `khac` meanwhile.
   - `tai_nguyen.py yeu-cau <slug> --kieu checklist --ghi`, and post its text word for word. It lists the shots for that category with a short phone tip each (food: mở gói, cận sợi, đang nấu, gắp ăn, bao bì mặt sau, plus the hook, the price screenshot and optional b-roll), the common tips (dọc 9:16, ánh sáng ban ngày, 4–8 giây mỗi cảnh, tay chắc, không lộ mặt, không có nhãn hãng khác), and the fields: his honest notes on using the product, the price, the voucher with its expiry, his affiliate link, and whether he records the voice himself. `--ghi` starts the reminder clock.
   - One PushNotification: "Gửi video/ảnh review cho <tên>: mở gói, cận…, đang dùng… Xem danh sách trong chat."
   - In the same message, ask only what is missing: the platforms (default TikTok), the label for the results folders (default the slug). No scrape platform, no sample posts, no teardown: this mode has none.
3. Copy `brief-mau.md` to `san-pham/<slug>/brief.md` and add a `## Review (quyết định của owner)` section: category, platforms, price, voucher + expiry, `[LINK]` until his link comes, voice (AI from `giong-doc.md`, or his own recording), and later each Cổng 0 answer with its time. His notes go verbatim under `## Ghi chú trải nghiệm (owner, <date>)`; never edit them.
4. Board: `board.py plan --slug <slug> --product "<Tên>" --mode review --platforms <a,b>`, then `board.py gate <slug>-audit 0 --note "chờ bạn gửi tài nguyên"` (the audit shows "Chờ bạn" from the start), then `board.py next --start` and dispatch `facts` and `trend` (free; they run while he films).
5. **Where files go.** Attachments he sends in chat: copy each into `san-pham/<slug>/tai-nguyen/` under its own name (add `-2` on a clash; never overwrite, never delete); screenshots or photos from the shop or the maker go in `tai-nguyen/anh-san/`. Or he drops them there himself. Generated gap shots go in `tai-nguyen/_ai/` only (`san-xuat-hinh` names them `<shot>-<flow|higgsfield>-v<N>.<ext>`); contact sheets in `_contact/`.
6. When files arrive (or he says "đã gửi"): `board.py gate <slug>-audit --pass --answer "đã gửi"` and dispatch `dung` for the audit (it starts after `facts` and `trend` if they still run).

## Cổng 0 · Tài nguyên
One gate, two rounds, same name on the board and the phone (`board.py gate <ID> 0`).

**Round A · the files** (job `<slug>-audit`, from intake until his files are in). Reminder below.

**Round B · the gaps** (job `<slug>-shot-plan`, planned stop `@0`):
1. `shot-plan` reports; its `finish` puts the job at Cổng 0. Run `tai_nguyen.py khop <slug>` (cheap; `bien-kich` ran it too), then `tai_nguyen.py yeu-cau <slug> --ghi` and post the text word for word.
2. **No required gap:** the message says "Đủ cảnh để dựng, không cần bù". Pass the gate at once (`board.py gate <ID> --pass --answer "đủ tài nguyên"`), drop `gap-shots` (`board.py drop <slug>-gap-shots`), go on. No push.
3. **Gaps:** push "Cổng 0 · Tài nguyên <tên>: thiếu <n> cảnh. Chọn: quay thêm / Flow / Higgsfield / làm với cái đang có." and wait (never auto-pick: Cổng 0 can cost credits or the owner's time).

The gate message (made by `yeu-cau`; example wording):
```
Cổng 0 · Tài nguyên — Miến gà
Đã nhận 7 video, 4 ảnh. Khớp 6/9 cảnh; cảnh bạn quay phủ 78% thời lượng.

Còn thiếu:
1. S04 · Đang dùng (4,0 s): Đổ nước sôi vào tô. Mẹo: Từng bước theo hướng dẫn trên bao bì…
   Flow ≈24 credit · Higgsfield ≈10 credit (≈0,63 US$) · nên dùng Flow
2. S06 · Kết quả thật (4,0 s): Gắp sợi miến. Mẹo: Gắp đưa về phía máy ngay khi vừa nấu xong…
   Chỉ quay thật được: AI không dựng cảnh này.

Chọn một (hoặc ghi theo từng cảnh, ví dụ "S04 Flow, S06 tôi quay"):
A. Tôi quay thêm: quay đúng các cảnh trên theo mẹo, gửi lại là mình khớp tiếp.
B. Dựng bằng Flow: 1 cảnh, dự kiến 24 credit Flow, trần 48 (gồm 1 lần làm lại mỗi cảnh); chạy trên Chrome sau việc KOL đang chờ; chọn B là đồng ý hộp "Quyền sử dụng hình ảnh này" của Flow cho ảnh sản phẩm bạn gửi.
C. Dựng bằng Higgsfield: 1 cảnh, dự kiến 10 credit (≈0,63 US$), trần 20.
D. Làm với cái đang có: 0 credit; ảnh bạn gửi thành cảnh chuyển động (Ken Burns), cảnh không có ảnh thì bỏ, kịch bản ngắn lại.
Cảnh S06 không dựng bằng AI: nếu không quay thêm thì bỏ cảnh đó, và lời đọc không nói về nó.
Cảnh dựng bằng AI chỉ minh hoạ, không bao giờ làm bằng chứng kết quả; lời đọc chỉ kể điều bạn đã ghi.
```

**His answer** (chat, AskUserQuestion with the four options plus "Khác", or the phone page's `tra-loi` with `cong: 0`); record it with `tai_nguyen.py chon <slug> <quay-them|flow|higgsfield|dang-co> [--canh S04,S06]` (per shot when mixed), and in the brief with its time:
- **A · Tôi quay thêm:** keep `<slug>-shot-plan` waiting (`--note "chờ bạn quay thêm: S04, S06"`); restart the reminder clock with `yeu-cau <slug> --ghi` (don't re-post). When the new files come: copy them in, `board.py start --slug <slug> --stage audit --note "kiểm file quay thêm"`, `dung` tags only the new files, `finish`, then `khop` again: no gap left → pass the gate; gaps left → the new message (round B again).
- **B · Dựng bằng Flow / C · Dựng bằng Higgsfield:** the trần shown is the hard cap for `gap-shots`, written in the brief with the route per shot (`chon` refuses an AI route for a real-only shot). Real-only gaps still need A, or are dropped as in D. Pass the gate; `gap-shots` runs after Cổng 2.
- **D · Làm với cái đang có:** pass the gate; drop `gap-shots` unless another shot was approved for B or C. `bien-kich` covers each gap that `khop` gave an `anh_thay` (a real photo) with photo motion, and drops the others; a missing `ket-qua-that` means the script says nothing about results.
- After 2 unanswered reminders the job stays at "Chờ bạn" and nothing more is pushed.

**Credit estimates per missing shot** (`tai_nguyen.py`, overridable with `gia_credit` in `.phong/config.json`):
| Route | Per shot | Cap per shot | Source |
|---|---|---|---|
| Flow | 24 credits: one Omni 1.2 Flash 8 s clip at 720p; the start image (Nano Banana 2.1) is 0 | 48 (one retake) | `flow-browser/references/flow-ui.md` §3 (prices 11–12/2026); Veo retires 5/12/2026 |
| Higgsfield | 10 credits for a shot up to 5 s (Seedream 5.5 edit of the real photo 1.5 + Kling std 720p 5 s × 1.7); 18.5 up to 10 s; about US$0.0625 a credit | 20 / 37 (one retake) | `san-xuat-hinh/references/higgsfield-api.md` (prices 11/2026), `van-hanh.md` "Costs" |
| Photo motion, price card | 0 | 0 | built in the edit |
The exact quote replaces the estimate at Cổng 2 (`san-xuat-hinh` quotes the Higgsfield calls; Flow's settings chip shows the price before each submit). A quote above the Cổng 0 cap is asked again, never spent.

**Reminder** (configurable): while round A or B waits, the 5-minute phone-check cron of `van-hanh.md` also runs `tai_nguyen.py nhac <slug> --json` for each review product at Cổng 0. When it returns `"nhac": true`: one PushNotification with its `tin` (one Vietnamese line, under 200 characters), then `tai_nguyen.py nhac <slug> --ghi`. Config in `.phong/config.json`: `nhac_tai_nguyen_sau_gio` (default 12 hours since the ask or the last reminder), `nhac_tai_nguyen_toi_da` (default 2 reminders), `gio_yen_lang` (default `"22-7"`: no push from 22:00 to 07:00). New files or a `chon` answer stop it. With the session closed, run `nhac` for each waiting review at the next session start.

## The rest of the pipeline
- **`facts`** (`nghien-cuu` Job 1): the maker's facts, price and offer for the voice and the price card, official packshots in `nghien-cuu/photos/`. The category is noted for the script; papers are the owner's (decision 3): nothing blocks on them.
- **`audit`** (`dung`; `review-dung.md` §1): inventory, contact sheets, segment tags with a rating, flags. Reports: counts, usable seconds per shot type, files with faces or other brands, horizontal or short files.
- **`shot-plan`** (`bien-kich`; `review-khong-mat.md`): `kich-ban/shot-list.json`, 25–35 s, his footage first, `khop` clean of violations; reports the gaps.
- **`script`** (`bien-kich`): the hook from the review formulas, the beats on the shot list, the words only from his notes and the facts, through `humanizer` then `loi-noi-viet`; `kiem-tra-noi-dung.py` counts; the price card and the CTA from the brief.
- **`review`** (`kiem-duyet`): Check 1 plus `kiem-duyet` references `review-cham.md` R1 (every first-person line traced to the notes; claims against the facts; generated shots never carry results or proof lines). One fix list; `bien-kich` fixes once (`board.py add --stage script --note "sửa theo danh sách"`).
- **Cổng 2 · Duyệt chi phí:** the music (a new track per product; an old `kho-nhac/` track only after he listened), the voice (ElevenLabs characters, or his own recording at 0), and the exact quote of the approved gap shots inside the Cổng 0 cap. Approved amounts are hard caps.
- **`voice`** (`bien-kich` Job 2): long inputs, 2 takes, the approved voice; or his own recording, cut at the pauses and loudness-matched.
- **`gap-shots`** (`san-xuat-hinh`; `review-bu-canh.md`): only the approved shots, each from a real photo, inside the cap. Flow goes through the single Chrome lane and queues behind KOL work; Higgsfield runs through the API. Each file into `tai-nguyen/_ai/`, then `tai_nguyen.py tag` and `khop` again.
- **`master`** (`dung`; `review-dung.md`): his footage first, the approved generated shots only in their gaps, captions, the price chip, the CTA; Flow watermark removed by `scripts/kol/hau-ky/xoa_wm.py`. Then **Cổng 3** as in Gọn (rough cut OK, platforms, hook variants).
- **`edit*`, `final-check*` (with `review-cham.md` R2), `fix*`, `caption*`, `posting*` → Cổng 4:** as in Gọn (`gon.md`). The tips file carries the one reminder line and nothing else about labels.

## Changes after delivery
As in Gọn (`van-hanh.md`), plus: new footage from the owner → `audit` (new files only), `khop`, then the edit for the shots it replaces (a generated shot replaced by his real one is always worth it: no credits). A wording change goes to `bien-kich` first; a new personal line needs a new dated note from him first.

## Files
`san-pham/<slug>/`: `brief.md` (with `## Review (quyết định của owner)` and `## Ghi chú trải nghiệm`), `tai-nguyen/` (his files; `anh-san/` listing photos; `_ai/` generated gap shots; `_contact/` sheets), `tai-nguyen.json` (inventory, tags, match, asks and answers; written only by `tai_nguyen.py`), `nghien-cuu/`, `kich-ban/` (`shot-list.json`, `script.md`, `voice/`, `hf/`, `rough-cut.mp4`, `edit-package.md`, `take-log.md`), `qa/`, `dung/<platform>/`; deliveries in `results/` as in Gọn.
