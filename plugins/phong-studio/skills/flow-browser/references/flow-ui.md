# Google Flow UI: what works (Claude in Chrome)

Learned driving flow.google.com for the owner from 27/11 to 02/12/2026 (Lotte, Linh, Huyền, Tâm and landing runs; about 60 clips and 80 stills). The Flow UI is in Vietnamese and changes often: treat every coordinate as "seen at a 1536 px wide window", and prefer `find` refs, `[role=…]` selectors and JS over fixed clicks.

## 1. Access
- Claude in Chrome works only in a session that **starts** with Chrome enabled (`claude --chrome`, or the extension on at session start). It did not load mid-session.
- Never use the chrome-devtools MCP window (or any automation browser) for Google: sign-in is blocked ("This browser or app may not be secure").
- One Chrome automation at a time, ever. Two sessions on one Chrome fight over the extension, and Flow then flags "hoạt động bất thường". Check `flow-worker.py dang-chay` first.
- The Claude tab group can vanish mid-run (often right after a submit, which still went through). Re-run `tabs_context_mcp` with `createIfEmpty`, reopen the project URL, wait about 10 s before resubmitting anything.
- The extension cannot open one.google.com (domain not allowed), and the Flow account buttons show no balance. Ask the owner for the balance, or read it in a normal tab: `one.google.com/ai/activity?utm_source=flow` (the Flow ledger; without `utm_source` it shows AI credits only). A ledger tab opened with `tabs_create_mcp` drops out of the group: navigate the Flow tab there instead.
- Screenshots often time out after a view change: hover, then take a new screenshot. `find` and `get_page_text` keep working meanwhile. The renderer can freeze for 1–3 min while another tab is selected; a screenshot call brought it back.

## 2. Projects
- New project: home "+ Dự án mới", click the title to rename, Ctrl+A, type, click the ✓.
- Characters ("Nhân vật") and uploaded images are per project. A character from another project: prompt-bar "+" → "Chọn dự án" dropdown → that project → Nhân vật filter → pick → "Thêm vào câu lệnh". The sidebar "Nhân vật" opens the NEW-character page, not the picker. The "+" picker resets to the current project every time; click the project option through `find` refs (a fixed coordinate once picked the wrong project).
- The image view's back arrow can land on the Flow home page, and Escape in an image view goes to the grid: reopen the project URL, or navigate by `/project/<id>/edit/<itemId>`.

## 3. Settings, cost and credits
- A Flow agent chat may be on by default. Turn it off with the sparkle toggle in the prompt bar ("Tắt Tác nhân Flow"); when it is already off the hidden tooltip reads "Bật Tác nhân Flow".
- The model chip opens the Image/Video settings: ratio, model, count, length and the credit cost. Read the cost in JS (`tốn \d+ tín dụng` in body text), then Escape; a second click on the chip toggles it closed.
- Switching the chip from Image back to Video lands on "Thành phần" (ingredients), not "Khung hình" (start frame): click "Khung hình" every time before using the "Bắt đầu" slot.
- Prices seen 11–12/2026 (8 s clip, 720p): Omni 1.2 Flash 24 credits (default), Veo 3.1 Fast 20, Veo 3.1 Quality 100 (Veo retires 5/12/2026). Nano Banana 2.1 images cost 0.
- Before each video submit, check the submit arrow: an orange "!" (button aria-label "Cảnh báo về việc không đủ tín dụng") means not enough credits. A banner "Bạn sắp dùng hết tín dụng Google Flow" means the balance is low: ask the owner for the balance before a 5-clip run.

## 4. Uploading files
- There is no file input in the DOM. Patch `HTMLInputElement.prototype.click` in the page so a click keeps the input (store it in `window.__keptInputs`) instead of opening the picker; click "Tải nội dung…" (or top-bar "Trình đơn thêm nội dung nghe nhìn" → "Tải lên"); then `file_upload` to that input.
- The kept input is detached right after the click: re-append `window.__keptInputs[0]` to `document.body` with a visible inline style (`position:fixed; display:block; z-index:…`) and an `aria-label` so `find` returns a file-input ref; hide it again after the upload.
- `file_upload` caps a call at about 10 MB: split big PNGs over several calls on the same kept input (re-append it right before the first call, else "no longer in the document"). If a second upload on the same input does not register (no new tiles), re-patch, click "Tải nội dung…" again and use the new input.
- `file_upload` refuses files outside the session's folders: copy them to the scratchpad under the same names first.
- Flow may show "Quyền sử dụng hình ảnh này" (usage rights for this image). Never click "Tôi đồng ý" on your own: the owner approves it at the gate (KOL: accepted for the official packshots).
- Uploaded files keep their names, so the pickers can search them ("R1.png", "chan-dung"). Generated images have no file name; their picker label is Flow's auto title. Re-uploading local copies makes them searchable.

## 5. References, start frames and prompts
- **Frames to video:** chip → Video → "Khung hình" → the "Bắt đầu" slot → picker. **Ingredients:** "Thành phần" mode, refs added from the "+" picker.
- Both pickers have a search box that filters by file name or Flow title; the single result is pre-highlighted. One click on it adds it (sometimes straight away, sometimes then "Thêm vào câu lệnh"; the button stays disabled until an option is clicked). Clicking an option that is already highlighted adds it at once and closes the picker. The picker hides refs already in the bar. Add refs one at a time, reopening "+" each time.
- Setting the picker search: use the native value setter plus an `input` event, then a real click on the single option. Read `[role=listbox] [role=option]` rects (getBoundingClientRect) instead of guessing coordinates.
- Always verify what is in the bar before a submit: chips are `img[alt="Hình ảnh thành phần"]` (inside `flow-image-ingredient-chip`); compare their `src` key (the part before `=`) with the grid tile or the image viewer's `img[alt="Chế độ xem hình ảnh chỉ có thể xem"]`. A 9:16 chip may use an `/asb/` URL with no grid key: check it by naturalWidth/Height (288×512). The start-frame picker lists the most recently used image first, and clicking a filled start slot clears it.
- **Prompts:** never use the `type` action for a long prompt (a 1,500-char `type` froze the renderer for 4+ minutes; another timed out but had typed it all). Focus `[contenteditable=true]` and run `document.execCommand('insertText', false, prompt)` in JS: instant and exact. Then compare the box `innerText` (NFC, trimmed) with the expected string.
- **Never type a newline** into the prompt: it can act as Enter and submit early (a scene once went out twice, the first without its last line). One line per prompt.
- Image submits drop the refs. A tile's ↻ "Sử dụng lại câu lệnh" refills prompt + all refs + ratio: find the button from the source tile in JS (img src key → parent → `button[aria-label="Sử dụng lại câu lệnh"]`, `scrollIntoView` first), hover + real click, insert the new prompt, check the chips, submit.
- Flow sometimes keeps the start slot and settings between submits and sometimes clears the slot: check it each time.

## 6. Submitting and waiting
- Leave 40–60 s between video submits (at least 10 s between image submits). Submits closer than about 15 s apart often fail at once with "Không thành công: Chúng tôi nhận thấy có hoạt động bất thường … tiện ích trình duyệt" (Flow flagged the automation; the tile promises a refund and the ledger showed no charge).
- A failed tile's "Thử lại" (the left icon under the message, or its `find` ref) resubmits the same prompt and frame and worked every time, once. It exists only in the session that saw the failure: after a reload the failed tile is gone and the clip must be resubmitted from scratch. If it recurs, pause a minute, retry once, or ask the owner to click "Thử lại" by hand.
- Timing seen: Omni clips 1–2 min each (4 parallel ≈ 2–5 min for all); NB2.1 stills about 30 s per batch. A clip stuck at 99% that vanishes on reload made no clip and no charge: regenerate it.
- Policy blocks: underwear demos with a person were blocked ("Lượt tạo này có thể vi phạm các chính sách", sexual-content policy) and refunded. Ask the owner before rewording anything a policy blocked.
- The grid is newest-first and a retried clip jumps ahead; tiles still rendering have no img, so indexes shift. Never identify by tile position or index.

## 7. Finding and downloading results
- Identify a clip by its prompt: in the editor, `document.body.innerText.includes('<its spoken line>')` (the "Hiện nhật ký" panel shows the prompt). Collect clip ids by clicking the editor's top-strip items (`find` refs by Flow title) and reading `location.href`; then navigate by `/project/<id>/edit/<clipId>`. The strip is virtualised, so title + occurrence picks drift. The first strip click after a download often does nothing: click again.
- In clip or scene view, Escape leaves the editor. Never click a clip's "Kéo dài lại" (regenerates, costs credits); click the clip body to select it.
- **Single clip:** in the editor, top-bar download icon ("Tải nội dung nghe nhìn xuống", about x 1220–1228, y 37) → menu: 270p / **720p "Kích thước gốc" (original, free)** / 1080p "Đã tăng độ phân giải" (an upscale; it showed no price and no prompt, took 50 s to 10 min each; run them one at a time) / 4K (greyed, "Nâng cấp" = plan upgrade). Find the menu item by `[role=menuitem]` innerText or its `find` ref; coordinate clicks on the 720p item missed. In an IMAGE's view the same top-bar spot is Share: don't click it there.
- **Images:** top-bar download → 1K "Kích thước gốc" (2K is an upscale, 4K an upgrade). From the grid without opening: JS `button[aria-label="Tuỳ chọn khác"].click()` → `[role=menuitem]` "Tải xuống" → "1K". An uploaded tile's "Tải xuống" downloads at once (no size menu). Files: 896×1200 for 3:4, 768×1376 for 9:16, 1376×768 for 16:9; grid thumbs are smaller (382×512 for 3:4).
- **Scene export:** in a Scene, the top-bar "Tải cảnh xuống" exports the whole scene as one 720p MP4 with audio, no credits, about 30 s ("Đang xuất cảnh…").
- Files land in the owner's Downloads folder, named by Flow's auto title (e.g. `Woman_holding_juice_pouch_<hash>.mp4`). After the first one or two downloads, Chrome often blocks the rest silently: when no file arrives within 20 s, switch to the blob + clipboard route in `download-workaround.md`. The second download in a row sometimes does nothing; one retry may work.

## 8. Extending and scenes
- Extend = timeline "+" → "Kéo dài". The slider defaults to 4 s and goes to 10 s: drag to max, then press Left twice = 8 s (24 credits on Omni).
- **Flow refuses to edit or extend any clip longer than 15 s.** Workaround: put the playhead on the seam (about 1 px per frame at default zoom; click the ruler and read the time box until it shows 08:00, 16:00 …), click the scissors under the playhead; Flow turns it into a Scene of separate clips; then select the last clip and extend again.
- For KOL videos, one clip speaks only its own scene's lines; never let Flow extend one take across two scenes (a joined scene dropped words on 27/11).

## 9. What the models do (watch for it)
- Nano Banana 2.1 with a full-body ref ignores "waist up / chest up" and gives knee- or thigh-up stills; "head and upper chest" for selfies worked once. Prompt-only frames drift: add the previous frame as a second ref (frame A for B, B for C) to keep the hallway and outfit.
- NB2.1 stills often carry a faint Gemini sparkle lower right; some come back with a grey "AI" chip baked into the lower-right corner (1 in 4 on some batches): regenerate those. Check hands at full resolution (overlay a fixed div with the viewer img scaled 2× at the hands, then screenshot): retakes grew an extra forearm or open splayed palms.
- A product ref or a product sentence pulls the product into frame: a "no bowl yet" still or clip got a cooked bowl. Drop the product sentence from scenes where it must not appear and say what must NOT be in frame ("her desk has no bowl, no food"). A rooms ref set gave the living room for "bedroom by day" until the prompt said "the camera stands inside the bedroom … living room and kitchen are not in view".
- Small label text (a chef's name on a lid) comes out garbled on every take; big logos and scripts stay right. A lid with a face photo puts a face in frame: "lid partly cut off by the frame edge, only the logo in frame".
- Omni 8 s clips often hard-cut to a new shot at about 1 s or 4–5 s, or morph food (noodles into gel strands). Detect cuts with ffmpeg `select='gt(scene,0.08)',showinfo` and look at an 8 fps strip around each hit: `gt(scene,0.25)` missed a real cut. Stillness check: `tblend` difference + `signalstats` YAVG per second (still ≈ under 1.0 at 270 px wide).
- Omni Ingredients clips with a full key-visual ref open on the whole layout and push in over 1.5–4 s, even with "stay in close-up … no pull-back". For a true macro, use only the ingredient ref, or a single-ingredient start frame in Khung hình mode.
- Flow's own Vietnamese voice can drift in accent and pace; KOL runs check it with Scribe and fix dropped lines with a cutaway plus the library voice (`kol-run`). Veo's Vietnamese lip-sync is unreliable for a talking presenter.
- Review clips locally: an ffmpeg `fps=4,tile=8x4` contact sheet per clip plus `volumedetect` (quiet ambience ≈ −48 dB mean).
