# The four gates in detail

At every gate: post the summary, one PushNotification, `board.py gate <ID> <n>`, wait. When the owner answers: write the decision and its time in the brief, `board.py gate <ID> --pass --answer "…"`, then `board.py next --start` and dispatch. A decision recorded in the brief is never asked again in a resumed session.

## Cổng 0 · Tài nguyên (mode review only)
The resource checklist at intake, then the gaps with four options (Tôi quay thêm / Dựng bằng Flow / Dựng bằng Higgsfield / Làm với cái đang có) and credit estimates per missing shot; never auto-picked; reminders by `tai_nguyen.py nhac`. Full procedure: `review.md`.

## After research (no gate)
When `research` reports, post a short message: the product (price, offer and expiry, regulated flag, link or "[LINK] missing", anything that needs the owner); the top 3 as a table (ID · account · format · metrics · why it made the top 3, "the owner's pick" for owner posts · link); on a Meta platform the number of ads and the path of `meta-ad-library.md` (or "skipped: the owner sent the posts"); the sheet path. Settle the voice sample, then dispatch `teardown` in the same turn. With fewer than 3 usable posts, say so and go on unless there are none.

## Cổng 1 · Chọn hướng
**Gọn** (auto-pick after about 30 min):
1. Post the options as a table (ID · angle · hook · beats in short · score), the recommended pick and why, anything that needs attention, and the paths of `teardown.md` and `options.md`.
2. Push, e.g. "Chọn phương án A/B/C cho <slug> (đề xuất B). Sau 30 phút không trả lời, Claude chọn B." Write the time posted in the brief.
3. Unless the owner said "để tôi chọn": a one-shot CronCreate (`recurring: false`, a 5-field cron in local time 30 min from now) with a prompt such as "Cổng 1 của <slug> hết giờ: nếu owner chưa chọn phương án, chọn <X> theo luật của owner, ghi vào brief, báo một dòng rồi chạy bước script." Keep the job id. (CronCreate, CronDelete and PushNotification may be deferred tools: load them with ToolSearch first.)
4. End the turn. Don't ask with AskUserQuestion here: it holds the turn, and a cron only fires while the session is idle.
5. Owner answers first: CronDelete, use their choice. Cron fires first: check the conversation and the brief for a pick; if none, take the recommended option and say so in one line. Cron couldn't fire (sleep, closed session): on the next turn, if more than 30 min have passed since the time in the brief, pick at once and push "Đã quá 30 phút: Claude chọn B cho <slug> theo luật của owner. Muốn đổi thì nhắn."
6. The owner's rule: the easiest to replicate (no real face or actor, no before/after, no other brand named) with the strongest proven reach (the source post's views, saves and replies, or ad longevity). Skip an option that a compliance note leaves open. Prefer one cross-format idea that works on every platform.

**KOL:** the lines of every product in the batch, plus (batch mode) the real start frames from `lo.py anh`, with the soat_khung results. Combine with Cổng 2 in one message: one approval covers lines, frames, credits, music and platforms. Characters whose `nhan-vat.md` says "auto-approve the script" skip the lines part but never the credits.

## Cổng 2 · Duyệt chi phí (always waits)
**Gọn**, when the review and its fixes are done:
- Post: the links to `script.md` and `production-bible.md`; the hook and length; the combined review (findings, what was fixed, nits); the quote: full, cheaper and free (credits, what, other cost each), retakes, balance; the UGC-preset trial when the quote has one; the music: the new track and its cost, and when an old `kho-nhac/` track also fits, send that file to the owner to listen to (SendUserFile with Remote Control, else its path) with why and the products that used it.
- Right before asking, re-read the Higgsfield balance (API client) and subtract credits approved for another product but not yet spent.
- Push, e.g. "Cần duyệt credit cho <slug>: đủ 1.240 · rẻ 620 · miễn phí 0. Mở app Claude để chọn."
- AskUserQuestion: "Credits": approve full (Recommended) / cheaper / free only; "UGC preset" when offered: try it (credits) / no; "Nhạc nền" only when an old track is offered: new track (Recommended) / the old track (đã nghe). Never pick the old track for the owner. A further question for any install, paid voice or paid music.
- Record the decision; the approved amount is the hard cap for `assets`/`master`. A UGC preset is a trial beside the hand edit, never a replacement.
- **Balance stop:** before the first paid call, `san-xuat-hinh` reads the balance again. If it is below the credits still approved, nothing is spent: tell the owner, push, and ask for a lower cap (at most the balance), the free plan, or a top-up the owner makes. Never buy a top-up.

**KOL:** the Flow credits (4 × the character's credits per clip, plus a retry cap; about 150 per video), the music (approved track for the character or product, else a `kho-nhac/` offer or a new one), the platforms, and that the room will accept Flow's "Quyền sử dụng hình ảnh này" for the official packshots. Ask the owner for the Flow balance before a large batch when the low-credit banner showed.

## Cổng 3 · Xem bản dựng (always waits)
**Gọn**, when the master reports:
- Post the rough cut path (open it in a media player; VS Code can't play AAC), length, music and licence, credits spent of the cap and the balance after, the edit package, the UGC-preset ad if made, anything to decide. A pending quote (more credits needed) is asked first, with a push.
- Push, e.g. "Xem rough cut <slug> rồi chọn nền tảng (1–4). Mở app Claude."
- AskUserQuestion: "Rough cut": OK (Recommended) / needs changes (the owner writes what); "Nền tảng" (multiSelect: TikTok, Facebook, Instagram, Threads; the scraped platform first when picked, else the owner's order: the first gets the full edit, the others are cut from it); the label if still open; "Biến thể hook": none / 3 (Recommended) / up to 5 (about 2–3k VND of voice each, no credits, about 40 min for all).
- Changes: wording goes to `script.md` first (`bien-kich`, humanizer and loi-noi-viet on every changed spoken line, re-record only what changed, re-cut); a new angle or beat structure re-runs `script`, the review and Cổng 2.
- Then queue per platform: `trend` (unscraped platforms), `caption`, `edit`, `final-check`, `posting` (`board.py add --slug … --stage … --platforms …`).

**KOL:** only when list B of `qa/sua.md` (remakes) needs credits, or the owner's character rules ask to hear the raw cut first: post the list with one consolidated Flow prompt per scene and the credit total; never remake without the OK. Free fixes (list A) need no gate.

## Cổng 4 · Duyệt đăng (always waits; `dang-bai` prepares it)
- Post per platform: the results folder, the viewing copy on the phone page, the caption (exact text), the tips file's first section (CẦN LÀM TRƯỚC KHI ĐĂNG), and the proposed posting time with its source ("chưa kiểm chứng" for platforms not scraped). Remind: replace `[LINK]` if it is still there; switch on the platform's branded-content and AI labels when posting (or `dang-bai` sets them in Buffer where Buffer offers it).
- Push, e.g. "Duyệt đăng <label>: TikTok 20h hôm nay, Facebook 11h mai. Mở trang điện thoại để xem."
- AskUserQuestion per platform: post as proposed / change the time / hold / not this platform; for Buffer, "lên lịch" or "lưu nháp".
- After the OK: `dang-bai` creates the Buffer posts (scheduled or drafts) when `.phong/config.json` has `buffer_connected: true` and the Buffer MCP answers; otherwise it pushes "sẵn sàng đăng tay" with the folder. Nothing goes out for a platform the owner did not approve.
- Hook variants: post them on different days, or run them side by side as ads, so the winning hook shows.
- After 24 hours and 7 days: remind the owner to add the numbers to `results/creative-tracker/<platform>.csv` (or tell you, and `dang-bai` adds them).
