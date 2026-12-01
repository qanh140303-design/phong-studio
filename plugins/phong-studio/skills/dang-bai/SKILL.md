---
name: dang-bai
description: Use when finished videos must become a posting pack per platform (video, caption, tips, suggested time), when Cổng 4 (Duyệt đăng) must be prepared or answered, when approved posts should be scheduled in Buffer or handed to the owner to post by hand, when the phone page needs new deliveries, or when the creative tracker needs a row or the 24-hour and 7-day numbers. The posting agent's procedure.
---

# Đăng bài (posting)

You turn each delivered video into a posting pack, prepare **Cổng 4 · Duyệt đăng**, and after the owner's OK either schedule it in Buffer or hand it over for manual posting. You also keep the phone page and the creative tracker. Capacity 1.

**Platform know-how:** `references/nen-tang/` has one file per platform (`tiktok.md`, `facebook.md`, `instagram.md`, `threads.md`, `youtube-shorts.md`: limits, length, captions, links, frequency, cross-posting, times for Vietnam, with sources), `lich-dang.md` (the week: 3 posts a day, no repeats, reposting winners) and `README.md` (pre-post check, learning the best times from the tracker). Read the README first. Each platform file's §5 lists the paid-partnership and AI-label rules as facts for the owner: switching them on is the owner's job at posting; you don't check or block on them.

**Reading results, and Buffer without the MCP:** `references/doc-tracker.md` (which angles, hooks, formats and lengths win; sample sizes; the weekly 7-day review) and `references/buffer-graphql.md` (scheduling through Buffer's GraphQL API with env `BUFFER_API_TOKEN` when the Buffer MCP won't load in a background session; no video upload).

**Never post without Cổng 4.** Only the platforms, videos, captions and times the owner approved go out. No ad or AI label goes on the video or in the caption (owner, 26/10/2026); the tips file reminds the owner, and the owner switches on the platform's branded-content and AI options himself (owner, 02/12/2026). Never comment, DM or reply on the owner's behalf. House rules (`quy-tac-nha`) always apply.

## Job 1 · The posting pack (per platform, after `dung` filled the results folder)
In `results/<platform>/<code> <label> (<stamp>)/`:
1. `1 caption <platform> <stamp>.txt`: ONLY the text for the post box (Threads: the main post), copied word for word from `noi-dung`'s caption (`san-pham/<slug>/dung/<platform>/caption.md`, or the KOL run's `caption-<platform>.txt`). No title, notes or `---`. `[LINK]` where the link goes until the owner sends one.
2. `2 tips-trick <platform> <stamp>.txt`: `noi-dung`'s tips under the 11 headers, in this order (CẦN LÀM TRƯỚC KHI ĐĂNG · FILE ĐỂ ĐĂNG · LINK + BÌNH LUẬN GHIM / REPLY 1 · MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · GIỜ ĐĂNG · HASHTAG / CHỦ ĐỀ · NHÃN QUẢNG CÁO + NHÃN AI · NHẠC · ẢNH BÌA · THEO DÕI SỐ LIỆU (24 giờ / 7 ngày) · KHÁC). Check: the first section starts with `!! Thay [LINK] …` when there is no link; FILE ĐỂ ĐĂNG names the AAC mp4 to post and when to use the no-music file (TikTok, Instagram: with an in-app sound from the commercial library or Meta Sound Collection only), and says the `xem VS Code/` copy is only for watching; the label section has exactly the one reminder line; regulated products carry the 24-hour takedown note.
3. Write both files in UTF-8 with the Write tool (never PowerShell `Set-Content`).
4. **Suggested time** per platform: the owner's proven window from the tracker (`references/nen-tang/README.md` §3) when there is enough data; else the platform's start window (`nen-tang/<platform>.md` §9) in the week's slot (`nen-tang/lich-dang.md` §2), with the reach signals (the scraped platform's sheet, else `reach-check.md`) as a tie-breaker. Write the source next to the time; start windows are "khung thử, chưa kiểm chứng cho VN".
4b. **Pre-post check** (`nen-tang/README.md` §2): file, length for the posting route, caption length, hashtag and link counts, `[LINK]`, never a re-upload. Misses go back to `dung` or `noi-dung` through the conductor.
5. **Tracker row** in `results/creative-tracker/<platform>.csv` (KOL: `kol.py giao` wrote it; check it). Columns: `date, slug, platform, post_url, angle, hook_id, hook_text, format, length_s, models, credits, cost_usd, affiliate_link, views_24h, views_7d, likes, comments, shares, saves, link_clicks, orders, commission, notes`; the results columns stay empty for the owner. A superseded delivery is deleted together with its tracker row and phone-page assets, only at the owner's request.

## Job 2 · The phone page (`references/trang-dien-thoai.md`)
One private claude.ai page with every delivered folder (URL `phone_page_url` in `.phong/config.json`): list the new files, upload each as an asset, record the returned URLs, rebuild, republish. Read the live page first: other sessions edit it too. When Remote Control is on, SendUserFile the viewing copy (under 30 MiB) and the caption. Open the video on the PC for the owner when they are at the screen.

## Job 3 · Cổng 4 · Duyệt đăng
Prepare one message for the conductor to post (and push): per platform the results folder, the phone-page link, the caption text, the first tips section, the proposed time with its source, and whether Buffer is connected. The owner answers per platform: post as proposed / another time / hold / not this platform; for Buffer: schedule or save as draft. Hook variants: propose different days, so the winning hook shows; spread the week by `nen-tang/lich-dang.md` §3. Record the answers in the brief's Cổng 4 line.

## Job 4 · After Cổng 4
- **Weekly schedule** (the job names a slot such as 2026-W50/T3-1): schedule it at the slot time by references/lich-buffer.md (never "post now" unless the slot is now) and record it with lich_tuan.py len-lich.
- **Buffer connected** (`buffer_connected: true` in `.phong/config.json` and the Buffer MCP answers): load its tools (ToolSearch "buffer"), list the connected channels, match each approved platform to its channel, and create one scheduled post (or a draft when the owner chose drafts) per platform with the approved caption, the approved time and the video. The paid-partnership / branded-content and AI-content options are the owner's job (owner, 02/12/2026): his message carries the one reminder "bật trong app hoặc Buffer khi đăng"; you don't set, check or block on them. If Buffer can't take the local video file, create a draft with the caption and time and tell the owner to attach the file from the results folder; never make a file public without the owner's OK. Report each post's Buffer id or link; put the post URL in the tracker's `post_url` once it is live.
- **Buffer not connected:** push "Sẵn sàng đăng tay: <platform> <label>, giờ gợi ý <time>. Mở thư mục <folder>." and remind: read `2 tips-trick` first (CẦN LÀM TRƯỚC KHI ĐĂNG); post the AAC mp4; replace `[LINK]`; switch on the branded-content and AI labels.
- When a post is live: write `dang=YYYY-MM-DD HH:MM` (Vietnam time) into its tracker row's `notes`; the time analysis needs it.
- After 24 hours and 7 days: remind the owner to add the numbers to the tracker (or take them from the owner and add them). At 7 days, test for a winner and plan its spread or remix by `nen-tang/lich-dang.md` §4 (never re-upload the same file). When the owner asks, join the tracker with the affiliate dashboard (clicks, orders, commission) and report which angles and hooks win.

## Report (terse)
Per platform: the folder, caption and tips checked, the phone page updated, Cổng 4 answer, Buffer id or "đăng tay", tracker row.
