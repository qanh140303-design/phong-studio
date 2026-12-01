# Lịch tuần: scheduling one slot (Buffer, or the manual pack)

For the weekly mode (conductor: `skills/phong/references/lich-tuan.md`; the week's plan: `nen-tang/lich-dang.md`). The conductor dispatches you per slot with: the slot ref (`2026-W50/T3-1`), its platform(s), the results folder of each platform, the slot time, and the owner's Cổng 4 answer (or "week approval" when `duyet_hang_ngay` is false). The tool is `python "${CLAUDE_PLUGIN_ROOT}/scripts/lich_tuan.py"`, run from the workspace.

Owner, 02/12/2026: he switches on AI labels and handles copyright and paperwork himself. You add no label, licence or permission step and never hold a post for one. If Buffer offers an AI-content or branded-content flag, leave it unset. The tips file keeps its one reminder line, and your message to the conductor ends with "Nhớ bật nhãn AI trên nền tảng".

## 1. Before scheduling
- **Cổng 4:** `lich_tuan.py trang-thai --json` shows the slot as `cho-duyet-video` with `videoDuyet: true` (daily review), or with daily review off, the slot's `posting` job is done after the final check passed. `lich_tuan.py len-lich` refuses a slot without Cổng 4: never work around it.
- **The pack** exists in the results folder (Job 1) and passed the pre-post check (`nen-tang/README.md` §2: file, length for the API route, caption length, hashtags, links). `[LINK]` still in the caption: don't schedule that platform; report it so the conductor asks the owner for the link.
- **Buffer or manual:** Buffer only when `.phong/config.json` has `buffer_connected: true` and the MCP answers (§2). Otherwise go straight to the manual pack (§5).

## 2. Buffer: find the tools and channels
- The Buffer MCP is a remote server with OAuth; its tool names are not known until it is connected. Load them with ToolSearch "buffer" and read each tool's schema before the first call. Expect tools to list organizations or channels, create a post with a scheduled time, read or list posts, and update or delete a post.
- No tools found, or a call fails on sign-in: the OAuth link has lapsed. Don't retry in a loop. Tell the conductor ("Buffer cần đăng nhập lại: /mcp hoặc Settings > Connectors"), and use the manual pack for this slot.
- List the channels once per session and match each platform to its channel (TikTok account, Facebook Page, Instagram professional account, Threads; a YouTube channel for Shorts, platform key `youtube`, only when the week includes it). Write the match into the week's brief (`.phong/lich/<W>-brief.md`) so later slots reuse it. A platform without a channel: manual pack for it, and say so.

## 3. Create the scheduled post (one per platform)
- **Text:** `1 caption <platform> <stamp>.txt`, word for word.
- **Time:** the slot time, as an explicit scheduled time with its offset (Vietnam +07:00, from the slot's `luc`). Never "share now" / "post now", and never "add to queue" (Buffer would pick its own time). The one exception is a slot due within the next 10 minutes, or a missed slot the owner said to post now.
- **Check the time:** Buffer channels keep their own time zone. Read the post back and compare its scheduled time with the slot; if they differ, fix it (update, or delete and re-create) before reporting.
- **Video:** the AAC mp4 named in FILE ĐỂ ĐĂNG (TikTok and Instagram: the no-music file only when the tips say so). Uploading is the open question in §4.
- **Options:** post type Reel/video where Buffer asks (Instagram Reel, Facebook Reel). Leave the AI-content and branded-content flags unset. A draft only when the owner chose "lưu nháp" at Cổng 4.
- **TikTok first post:** TikTok lets an unaudited posting app publish only private videos, and whether Buffer's app is audited is unverified (`nen-tang/tiktok.md`). After the first TikTok post goes out, check that it is public, and tell the owner if it isn't.
- **Record:** `lich_tuan.py len-lich <slot> --buffer-id <id> --nen-tang <platform>`. The slot becomes `da-len-lich` once every platform has a record.

## 4. The unknown: uploading a local video
Buffer's public API has taken media as a link (a URL Buffer downloads), not a file. Whether the Buffer MCP can take a local file is unknown until it is connected (02/12/2026). On the first slot:
1. Read the create-post schema. If a media field takes a file, a path or file bytes, try it with that slot's mp4, read the post back, and ask the owner to check the video in the Buffer app before the slot time.
2. If it only takes a URL, don't upload the video anywhere public (a public link, an open artifact asset, a shared drive) without the owner's explicit OK. Tell the owner in one line and offer two routes: a Buffer draft with the caption and time, where he attaches the video in the Buffer app (the viewing copy is on the phone page); or the manual pack at the slot time. Record his choice in the week's brief (`buffer_video: nhap | tay`) and don't ask again that week.
3. Write what you learned (tool names, the media field, limits, error texts) to `.phong/lich/buffer-ghi-chu.md`, so later runs skip the discovery.

## 5. Free-plan queue limit: top up daily
Buffer's free plan caps how many posts can wait in each channel's queue (10 per channel when this was written; trust the error text or the plan page over this number).
- Daily review schedules only tomorrow's posts each evening, so a channel holds about one to three at a time.
- With daily review off, videos may be ready days early. Schedule only the next two days' slots, or until a channel holds 8 posts. Leave the rest ready (status stays as it is) and top up at each evening batch or 30-minute check.
- A limit error: don't retry in a loop and never delete the owner's own queued posts. Leave the slot unscheduled, report it, and top up after earlier posts go out. If the slot time comes first, use the manual pack.

## 6. The manual pack
- The pack is the results folder from Job 1: the AAC mp4, `1 caption …txt`, `2 tips-trick …txt`.
- `lich_tuan.py len-lich <slot> --goi-dang-tay --thu-muc "<results folder>" --nen-tang <platform>`.
- The conductor sets a one-shot CronCreate at the slot time. It pushes: "Đến giờ đăng: <platform> <label> lúc <HH:MM>. Mở thư mục <folder> hoặc trang điện thoại. Nhớ bật nhãn AI trên nền tảng." With Remote Control on, SendUserFile the viewing copy (under 30 MiB) and the caption text, so he can post from the phone.
- When he says it is up: `lich_tuan.py da-dang <slot> --nen-tang <platform> --url <link>`, the tracker's `post_url`, and `dang=YYYY-MM-DD HH:MM` in its notes (`nen-tang/README.md`).

## 7. After the slot time
- Buffer: at the next check after the slot time, read the post. Sent: `da-dang --nen-tang <platform> --url <link if Buffer gives one>`, tracker row, `dang=` note. Failed: push the owner one line ("Buffer đăng lỗi <platform> <label>: <lý do>. Gửi gói đăng tay."), then the manual pack (re-run `len-lich … --goi-dang-tay` for that platform).
- Moving or dropping a scheduled slot: change the time or delete the post in Buffer first, then the conductor runs `dien` or `huy` (`huy` lists the Buffer ids to delete).

## Report (terse)
Per platform: channel, Buffer post id and scheduled time as read back (or "gói đăng tay" + folder), the `len-lich` result, anything the owner must do, and the line "Nhớ bật nhãn AI trên nền tảng".

**Fallback without the MCP:** when the Buffer MCP has no tools in a (background) session and env `BUFFER_API_TOKEN` is set, schedule through Buffer's GraphQL API by `buffer-graphql.md`: the same rules (explicit time, read back, `len-lich`), no video upload.
