# Lịch tuần: the weekly schedule mode

Owner, 02/12/2026: the room drafts a whole week ahead (7 days × 3 posts by default), he approves it once, then the room makes the videos gradually and schedules them to post by themselves. Buffer (MCP server `buffer`, remote, OAuth) is the posting route once he signs up; until then each post falls back to a manual posting pack at the slot time. **Daily review is the default** (`duyet_hang_ngay: true`): each evening one Cổng 4 message with tomorrow's videos; after his OK the room schedules them. With `duyet_hang_ngay: false` the week approval counts as Cổng 4 and a slot is scheduled as soon as `kiem-duyet` passes its final check.

Owner, 02/12/2026 (labels): he switches on AI labels and handles copyright and paperwork himself. The weekly mode adds no label, licence or permission step or gate and never blocks on them. Each slot's posting pack and each nightly Cổng 4 message carry one line: **"Nhớ bật nhãn AI trên nền tảng"**.

## The tool
`S="${CLAUDE_PLUGIN_ROOT}/scripts"`; run from the workspace (or `--home`). State: `.phong/lich/<YYYY-Www>.json`. Commands (full help: `python "$S/lich_tuan.py" -h`):

| Command | Does |
|---|---|
| `tao [--nen-tang tiktok,facebook,…] [--tuan 2026-W50] [--gio …] [--bai-moi-ngay 3] [--ngan-sach N]` | skeleton week (default: next week; platforms from `nen_tang_mac_dinh`), times from `lich_khung_gio`, slots `T2-1` … `CN-3` |
| `cong0 <product> --hoi \| --xong --tra-loi "…"` | review slots: the week's one Cổng 0 for that product was asked / has passed |
| `dien <file.json>` | fill or change slots from the draft JSON (below); a changed approved slot goes back to `ke-hoach` |
| `duyet --tat-ca \| --ngay D \| T2-1 … --tra-loi "…" [--video]` | plan approval; `--video` = Cổng 4 for finished videos |
| `den-han [--trong H] [--json]` | slots whose production must start now, with the exact `board.py plan` command; late, missed and waiting-for-Cổng-4 slots |
| `gan <slot> --slug <run> [--credit N]` | link the board jobs (slot → `dang-lam`; its cut slots follow); `--credit` adds credits spent |
| `trang-thai [--ngay mai] [--json]`, `render` | Vietnamese summary / week table |
| `export --artifact-doc` | `{collection:"lich", doc_id:"<YYYY-Www>", data}` for the phone page |
| `len-lich <slot> --buffer-id ID \| --goi-dang-tay --thu-muc DIR [--nen-tang p]` | record the scheduling (refused without Cổng 4 when daily review is on) |
| `da-dang <slot> [--nen-tang p] [--url U]`, `loi <slot> --ly-do R`, `huy <slot…>` | posted / failed / dropped (huy prints the board jobs to drop and Buffer ids to delete) |

Status: `ke-hoach` → `da-duyet` → `dang-lam` → `cho-duyet-video` (read from the board: its posting job waits at Cổng 4) → `da-len-lich` → `da-dang`; side exits `loi`, `bo`. Deadline of a slot: its video is ready the evening before at `lich_han_gio` (18:00). Production starts by deadline − 60 min margin − the ETA chain of its mode (`eta.py` seeds, then history), placed backwards so at most `max_products` slots are made at once: a day's three slots don't all start at 15:30. Board jobs carry that deadline (`due`) and the slot; the board queue takes the earliest due first, then everything else.

**How the gates map in this mode:** the week approval is Cổng 1 (angle and hook per slot) and Cổng 2 (the week's credit budget, a hard cap) for every slot in it. No Cổng 3 by default (keep it with `--gates 3,4` for a character whose `nhan-vat.md` says "raw cut first", or when a remake needs credits beyond the budget). Cổng 4 is the nightly batch, or the week approval itself when `duyet_hang_ngay` is false.

## 1. Intake (`/phong-studio:tuan` or "lên lịch tuần")
Ask once, only what is missing (AskUserQuestion for closed questions):
- the products, each with the owner's affiliate link word for word (`[LINK]` until it comes; never build one);
- Gọn or KOL per product, and the characters for KOL (`kol/<nv>/` must exist; a new one runs `bible` with his OK first);
- the platforms (default `nen_tang_mac_dinh`: TikTok, Facebook, Instagram, Threads; YouTube Shorts, key `youtube`, only when the owner asks: `tao --nen-tang …,youtube`); posts per day (default `bai_moi_ngay` 3); posting times: the skeleton uses `lich_khung_gio` (default 12:00, 19:30, 21:15, from `lich-dang.md`), and the draft moves each slot into its platform's window from `skills/dang-bai/references/nen-tang/` (`lich-dang.md`: weekly quota, template week, repetition rules; each platform file's start windows for Vietnam);
- the week's credit budget (or "báo giá trước": the draft carries the estimate);
- daily review on or off (`duyet_hang_ngay`; default on), and whether Buffer is connected (`buffer_connected`).
Write the answers to `.phong/lich/<W>-brief.md` (the week's brief; every decision with its time).

## 2. Prep, once per product or character
Products without research get the normal stages as board jobs with the product slug and no due: Gọn `research` then `teardown` (`noi-dung`); KOL `facts`. New character: `bible`. The week's slots reuse them: Gọn `san-pham/<sp>/nghien-cuu/` and `noi-dung/teardown.md`, KOL `san-pham/<sp>/nghien-cuu/`.

**Review slots** (`cheDo: "review"`, the faceless review, `references/review.md`): the owner's footage is asked **once per product per week**, for all of that product's review slots, at the week's intake or at the latest when he approves the week. One Cổng 0 per product per week, never one per slot; the slots share `san-pham/<sp>/tai-nguyen/`.
1. Ask: `tai_nguyen.py kiem <sp> --nganh … --ten "…"`, `tai_nguyen.py yeu-cau <sp> --kieu checklist --ghi` (post its text; it starts the reminder clock), `lich_tuan.py cong0 <sp> --hoi`. Board: `facts` and `trend` for the product if missing, and one `audit` job (`board.py add --slug <sp>-<w> --stage audit --mode review`, e.g. `son-moi-2026-w50`) parked with `board.py gate <id> 0 --note "chờ bạn gửi tài nguyên"`.
2. Files in (chat attachments copied into `tai-nguyen/`): pass the audit gate, `dung` tags the footage; then one `shot-plan` job (`bien-kich`, `--after prev`) writes a shot list per slot (`kich-ban/shot-list-<slot>.json` in each slot's run folder) and runs `tai_nguyen.py khop` for them one at a time (`tai-nguyen.json` keeps only the latest match).
3. One Cổng 0 message for the product: the gaps of all its slots with the four options and the credit estimates (`references/review.md`); his answer by `tai_nguyen.py chon`; then `lich_tuan.py cong0 <sp> --xong --tra-loi "…"`.
Until then `den-han` lists the product as `HỎI TÀI NGUYÊN` (not asked yet) and its due slots as `CHỜ TÀI NGUYÊN` (waiting for the owner, not late production). After it, each review slot starts like any other: its `lenhBoard` skips `facts,trend,audit,shot-plan` and keeps only Cổng 4.

## 3. Drafting
1. `lich_tuan.py tao --nen-tang <all platforms> [--ngan-sach N]`.
2. `board.py add --slug lich-<w> --stage lich --agent noi-dung` (e.g. `lich-2026-w50`), start it, dispatch `noi-dung` with: the skeleton (`lich_tuan.py export --tuan <W>`), the week's brief, each product's facts and teardown, each character's `nhan-vat.md`, `skills/dang-bai/references/nen-tang/lich-dang.md` and the platform files (cite the folder; don't copy it), and the trackers `results/creative-tracker/*.csv`. It proposes per slot: time and platform, product, mode, character, angle, hook, caption idea, credits estimate; a concept's other-platform cuts on later days as cut slots (`nguon`, below). The platform mix and times come from `nen-tang/lich-dang.md`: per 21 posts TikTok 7, Facebook 5, Instagram 3, Threads 3, YouTube Shorts 3. The week uses the "YouTube off" variant (Shorts' three slots go to Instagram, Threads and Facebook) unless its platforms include `youtube` (export field `coYoutube`). A Shorts slot is usually a cut slot of a TikTok or Instagram video: its edit is mostly a re-export of the 9:16 cut under the Shorts rules in `nen-tang/youtube-shorts.md`, with short ETA seeds. Also its template week and its repetition rules (one post per platform per day, same product on one platform at least 2 days apart, hook variants on different days). Only the owner's platforms are used; their shares are scaled up to fill the week.
3. It writes `.phong/lich/<W>-de-xuat.json`:
```json
{"tuan": "2026-W50", "nganSach": 2400, "slots": [
 {"id": "T2-1", "gio": "11:45", "nenTang": ["facebook"], "sanPham": "mien-ga", "tenSanPham": "Miến gà", "link": "<owner link or [LINK]>",
  "cheDo": "kol", "nhanVat": "linh", "goc": "ăn khuya 3 phút", "hook": "11 giờ đêm đói mà lười nấu?", "yTuongCaption": "…", "creditDuKien": 150},
 {"id": "T3-2", "gio": "20:00", "nenTang": ["threads"], "nguon": "T2-1"},
 {"ngay": "2026-12-12", "gio": "08:00", "nenTang": ["tiktok"], "sanPham": "lotte", "cheDo": "gon", "goc": "…", "hook": "…", "creditDuKien": 300}]}
```
   A slot with `nguon` posts another platform's cut of that earlier slot's video (same week): no production of its own, the source is made for both platforms, it copies the source's product, mode, angle and hook. A slot without `id` but with `ngay` + `gio` is added. Credits: KOL about 150 per video; Gọn from the median `credits` of the tracker's Gọn rows, else the last quote.
4. `lich_tuan.py dien .phong/lich/<W>-de-xuat.json`, finish the `lich` job, `render`.

## 4. The approval (one message)
Post the `render` table in a code block, the budget (total, per slot), the mix (products, modes, platforms per day), what is still `[LINK]`, and how daily review works. Export to the week page (below). One PushNotification: "Duyệt lịch tuần 07–13/12: 21 bài, 2.400 credit. Mở trang lịch tuần." End the turn; no AskUserQuestion holding it.
Answers (chat or page): "duyệt cả tuần" → `duyet --tat-ca --tra-loi "…"` (also approves the budget); a day → `--ngay`; slots → ids. "Đổi T3-1: …" → change it (`noi-dung` for wording, or edit the JSON), `dien`, show that slot again, approve it alone. "Bỏ T4-2" → `huy`. Record every answer in the week's brief.

## 5. Production
- **The check** (CronCreate, recurring `*/30 * * * *`, prompt "Lịch tuần: kiểm tra việc đến hạn"): `lich_tuan.py den-han`. For each `ĐẾN HẠN` slot: run its `lenhBoard` (the `board.py plan … --skip … --gates 4|none --due … --slot …` line), `lich_tuan.py gan <slot> --slug <runSlug>`, then `board.py next --start` and dispatch exactly as in the normal flows (SKILL.md). `KHÔNG ĐỦ NGÂN SÁCH`: don't start it; Cổng 2 for the excess only. `TRỄ`: push once per slot ("Bài T3-1 trễ 40 phút so với hạn 18:00: …"), and say what is blocking. `LỠ GIỜ`: push once and ask: post later (new time with `dien --ep`) or drop. `THÊM BẢN CẮT`: the source is already in production, so queue that platform's `edit`, `final-check`, `fix`, `caption`, `posting` with `board.py add --slug <run> --stage <s> --platforms <p> --after prev --due <cut's deadline> --slot <cut>`, then `gan <cut> --jobs …`. If the room is idle and nothing is due, `den-han --trong 6` may start the next slots early.
- **Folders:** each slot is one run named `runSlug` (`<product>-<ddmm>-<n>`). Gọn: `san-pham/<run>/` with a `brief.md` from `brief-mau.md` that points to `../<sp>/nghien-cuu/` and `../<sp>/noi-dung/teardown.md` and records the slot's angle and hook as the picked option (Cổng 1 already passed: the week approval). KOL: `kol/<nv>/<run>/` as in `kol-run`; a character's KOL slots of one day may run as one `lo.py` batch.
- **Credits:** after each paid stage, `gan <slot> --credit <spent>` (the remaining budget shows in `render`). Over the budget: stop that slot's paid work and ask (Cổng 2 for the excess).
- Everything else (agents, models, review rounds, maker vs checker, fix lists) is the normal Gọn or KOL flow.

## 6. Cổng 4 each evening (`duyet_hang_ngay: true`)
**The batch** (CronCreate, recurring at `lich_gio_cong4`, default `0 20 * * *`, prompt "Lịch tuần: Cổng 4 tối nay"): `lich_tuan.py trang-thai --ngay mai`. `dang-bai` has made each ready slot's posting pack (its `posting` job waits at Cổng 4). Post one message: per ready slot the time, platform, product, hook, the viewing copy on the phone page, the caption's first line and the results folder; then the slots not ready yet with their finish estimate; then the line "Nhớ bật nhãn AI trên nền tảng". One PushNotification, e.g. "Duyệt 3 video đăng mai (11:45 FB, 20:00 Threads, 21:30 TikTok). Mở trang lịch tuần." A video that finishes after the batch gets its own short Cổng 4 message and push when it is ready.
**Answers:** "duyệt" (all, a day, or slots) → `duyet --ngay <mai> --video --tra-loi "…"` (or slot ids) and `board.py gate <posting job> --pass --answer "…"` for each; then dispatch `dang-bai` per slot to schedule (below). "Sửa …" → the maker fixes from the note; the slot goes back to `dang-lam` by itself and returns to Cổng 4 when ready. "Giữ lại" → nothing is scheduled; ask later for a new time. "Bỏ" → `huy`.
**No answer:** one more push an hour before the slot. Nothing posts without the answer; at the slot time it becomes `LỠ GIỜ` (above).
With `duyet_hang_ngay: false`: plan with `--gates none`; when a slot's `posting` job finishes (after the final check passed), dispatch `dang-bai` to schedule it. The evening message still goes out, as information: what is scheduled for tomorrow, plus the AI-label line.

## 7. Scheduling and posting
`dang-bai` follows `skills/dang-bai/references/lich-buffer.md`: with the Buffer MCP connected it creates the post at the slot time and records `lich_tuan.py len-lich <slot> --buffer-id <id> --nen-tang <p>`; otherwise `len-lich … --goi-dang-tay --thu-muc "<results folder>"` and a one-shot CronCreate at the slot time that pushes "Đến giờ đăng: <platform> <label> lúc <HH:MM>. Mở thư mục <folder>. Nhớ bật nhãn AI trên nền tảng." After the slot time: Buffer → check the post went out and `da-dang --url`; manual → `da-dang` when the owner says it is up. The tracker's `post_url` and the `dang=` note follow `dang-bai`.

## 8. The week page (phone)
`templates/phone-board/lich-tuan.html`: the week as 7 day columns of slot cards (time, platform, product, angle, status colour; red only where the owner must act), tap a card for its detail and next step, buttons "Duyệt cả tuần", "Duyệt ngày này", "Duyệt video ngày này", "Đổi". Make it once per machine (same steps as the board page, `references/van-hanh.md`), save its URL as `lich_url`. After every `lich_tuan.py` change: `export --artifact-doc`, ArtifactData `set` of `lich/<YYYY-Www>`. Its answers land in its own `tra-loi` collection; the 5-minute answer check reads both pages. Contract: `references/van-hanh.md`.

## 9. Crons die with the session
Session crons (CronCreate; load CronCreate, CronList, CronDelete and PushNotification with ToolSearch first) die when the session closes, fire only while it is idle, and a recurring one expires by itself after 7 days (7 ngày). The weekly mode needs, while any week has unfinished slots: the 30-minute check, the nightly batch, a one-shot per manual slot still ahead, and the 5-minute answer check.
- **Daily renewal:** each nightly batch deletes and re-creates the recurring lich crons (and the 5-minute answer check), so none reaches its 7-day expiry.
- **On resume** (the SessionStart hook prints a "Lịch tuần …" line, or the owner says "tiếp tục"): CronList; create what is missing; run `den-han` at once and act on it; if the batch time has passed and tomorrow has slots `cho-duyet-video` without an answer, send the batch now; re-create the one-shot for every `da-len-lich` manual slot still ahead.
- **Each run watches the other:** the 30-minute check re-creates a missing nightly batch cron and vice versa.
- **Keep it alive for the week:** run the room in a background session with Remote Control (`claude --bg --remote-control phong-lich`, `references/van-hanh.md`), start `giu-may-thuc.ps1 -Hours 26` from each nightly batch (Bash `run_in_background`), and ask the owner to keep the charger in and the lid open. When the last slot of the active weeks is `da-dang` or `bo`, delete the lich crons.

## 10. Changes during the week
- Ad-hoc `/video` and `/kol` requests have no due, so they queue behind the week's jobs; tell the owner the ETA, and give one a due (`board.py due --slug … --at …`) if he wants it first.
- Moving a slot's time: `dien` with the new `gio` (`--ep` when it is already in production) and `board.py due --slug <run> --at <new deadline>`. A posting already in Buffer: `dang-bai` moves or deletes it there first.
- Pausing the week: delete the 30-minute check; nothing new starts; slots in production finish and still go to Cổng 4.
- Next week: draft it from Thursday or Friday so the owner approves it before the weekend; `den-han` covers several weeks at once.
