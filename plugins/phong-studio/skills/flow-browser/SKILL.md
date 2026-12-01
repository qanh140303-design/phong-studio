---
name: flow-browser
description: Use when making clips or stills in Google Flow (flow.google.com) in the owner's Chrome - KOL start images and scene clips, character-bible images, cutaway stills, landing-page clips for another agent - when quoting Flow credits, when a Flow download never arrives, when Flow says "hoạt động bất thường", or when this session has no Chrome tools and needs the background Chrome worker. Covers Claude in Chrome on Flow, the flow-worker, hand-over of each clip and the close-out report.
---

# Flow in the browser

Owned by `san-xuat-hinh`. Packaged from the owner's Flow runs of 27/11–02/12/2026. The UI detail is in `references/flow-ui.md`; the download fix in `references/download-workaround.md`; the worker job in `references/flow-worker.md`. Read the first two in full before driving Flow, every time: the UI changes and the notes carry the current tricks.

## Hard rules
- **One Chrome automation at a time, ever.** `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/flow-worker/flow-worker.py dang-chay` must print `none` before you start. The conductor's board shows `san-xuat-hinh` busy while a Flow job runs; no second job starts.
- **Chrome only from a session started with Chrome.** The Claude in Chrome tools (`mcp__claude-in-chrome__*`) load only at session start. Never use chrome-devtools or a Playwright window for Google: sign-in is blocked there.
- **Quote first, cap hard.** Every run has the owner's credit cap from Cổng 2 (`phong`). Read the cost on the settings chip before each submit; stop before a submit that would pass the cap. A bad clip is never regenerated without a new yes; one remake within the cap is allowed only where the KOL batch rules say so (`kol-run`).
- **Usage-rights dialog.** "Quyền sử dụng hình ảnh này": click "Tôi đồng ý" only when the owner accepted it at the gate (KOL: yes for the official packshots). Otherwise stop and ask.
- **No posting, no saving a Flow character** unless the job says so.
- Nano Banana 2.1 images cost 0 credits and may run before the owner's OK (KOL batch mode makes the start images first, so the owner approves scripts and real frames together).

## Route: drive it here, or start the worker
1. If this session has the `mcp__claude-in-chrome__*` tools, drive Flow yourself with `references/flow-ui.md`.
2. Otherwise use the **flow-worker**: a one-shot `claude -p --chrome` session in the owner's real Chrome, started from Bash in the background. Do not hand the job to another interactive session: on 01/12 a Remote Control session never acted on messages, and the main sessions had no Chrome. KOL steps start the worker for you (`kol.py flow`, `lo.py anh`, `lo.py clip`); for any other job use `flow-worker.py` as below.

## The worker procedure (any Flow job without Chrome here)
1. **Pin the spec.** Count of clips or images; the reference images (paths); the exact prompt per clip; mode (Khung hình = start frame, Thành phần = ingredient refs); ratio, length, model; the output folder and the exact file name of every clip; who receives them (the owner, or an agent). When another agent asked for the clips, send it your understanding as a numbered list and let it correct it before anything is spent. Write the final spec as a markdown file next to its work: constraints first, then each prompt as one line in its own code block. A spec change updates this file first.
2. **Quote and ask.** Clip count × price, the model, and a small first batch when the receiver wants to test early (prices in `references/flow-ui.md` §3). Ask with AskUserQuestion (or at the conductor's Cổng 2). The cap the owner names is a hard cap for the whole run.
3. **Fill the job.** Copy `${CLAUDE_PLUGIN_ROOT}/scripts/flow-worker/mau-job.txt` to the scratchpad and fill every `{PLACEHOLDER}` (details in `references/flow-worker.md`). The first line names the job; keep it unique, because `tien-do` finds the worker by it. `flow-worker.py` fills `{FLOW_SKILL}` (this skill's path) and `{DOWNLOADS}` itself; the job tells the worker to read this skill first, and this skill sends it to `references/flow-ui.md` and `references/download-workaround.md`. Folder cleanup the receiver needs (old placeholder clips) goes in `{CHUAN_BI}`: move to `_cu/`, never delete.
4. **Start it** with Bash `run_in_background` (timeout 2 h): `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/flow-worker/flow-worker.py chay "<scratchpad>/job.txt"`. Board: `san-xuat-hinh` busy on this job (`board.py start`).
5. **Hand over each clip as it lands.** Monitor (30 min max, re-arm with the names still missing): `flow-worker.py theo-doi "<out dir>" "01-a.mp4,02-b.mp4" "<scratchpad>/job.txt"`. On each `CLIP` line: ffprobe the file (resolution, length), tell the receiver the path and what is still coming, give the owner one line.
6. **"Xong chưa?"** `flow-worker.py tien-do "<scratchpad>/job.txt"` prints the worker's last steps (submitted n/N, credits so far, which clip is downloading).
7. **Close out.** Read `<job>.log`. Send the receiver the worker's per-clip QA (which seconds are usable, hard cuts, halos). Tell the owner: files, credits spent and refunded, download quality, problems per clip, and the price of any remake. Ask before remaking. `board.py finish`, and log the stage time for `eta.py`.

Timing seen: 1–2 min per Omni clip; all submits for 6 clips about 10 min; each 1080p upscale 1–10 min. Clip 1 about 15 min after the worker starts, 6 clips about 50 min. A KOL video (start image + 4 clips + download) takes 30–40 min.

## Driving Flow yourself: the loop
1. `tabs_context_mcp`, then a NEW tab at flow.google.com (already signed in). Open or create the project (`flow-ui.md` §2).
2. Agent toggle off; settings chip: mode, ratio, model, length, count; read the cost (§3).
3. Upload the references with the click patch (§4), at most about 10 MB per `file_upload` call.
4. Per clip or image: set the start frame or refs via the picker search, verify the chips by `src` key, insert the prompt with `execCommand('insertText')` (never `type`, never a newline), check the NFC text, submit (§5). Leave 40–60 s between video submits.
5. A tile failing at once with "hoạt động bất thường": click its "Thử lại" right away, in this session, once (§6).
6. Download each result at the highest quality that costs nothing extra (720p "Kích thước gốc" for clips, 1K for images). If no file arrives within 20 s, switch to the blob + clipboard route (`download-workaround.md`). Identify clips by their prompt text, never by tile position (§7).
7. Move each file to its run folder under its exact name; ffprobe it; make a 2 fps contact sheet; look for hard cuts (`select='gt(scene,0.08)'`), drifted faces, wrong props, garbled labels, a baked-in "AI" chip, extra hands (§9). In KOL runs the machine gates `soat_khung.py` / `soat_clip.py` do this (`kol-run`).
8. Close your tab. Report as in step 7 of the worker procedure.

## Prompt lines that worked
- Story logic in every prompt (KOL rule): one body, one camera position, one action; name what must NOT be in frame ("the counter is empty", "her desk has no bowl, no food").
- Keep the action inside the middle 80% of the frame when the page will crop; "ends with … still for the last 1 second"; "no text, no hands, no props" for clean plates; for food, "clear golden amber" broth.
- An adult character's age as a number ("29-year-old adult, youthful"); never the word "teen" in English prompts; no real person's likeness without consent on file.
- Drop the product sentence from any scene where the product must not appear yet.
- Remake a drifted face from a new start image matched to the batch's best-scoring frame, face lit from the front, not by remaking the clip (`kol-run`).

## Phone and owner
- Videos the owner wants on the phone: SendUserFile with the viewing copies (under 30 MiB), and the phone page (`dang-bai`). Pick distinct videos by label, not just the newest N: two takes of one video once pushed another video off the page.
