# The flow-worker job

`${CLAUDE_PLUGIN_ROOT}/scripts/flow-worker/flow-worker.py` runs a Google Flow job in the owner's Chrome from a session that has no Chrome tools. It starts `claude -p --chrome` with the job text on stdin (on Windows `claude` is a `.cmd` shim, and a multi-line argument breaks through cmd.exe), with a fixed tool allow-list (Claude in Chrome, PowerShell, Read, ffmpeg/ffprobe, mkdir/mv/cp/ls, and the KOL gates `soat_khung.py` / `soat_clip.py`).

| Command | What it does |
|---|---|
| `flow-worker.py chay <job.txt>` | Runs the worker. Log: `<job>.log`, last line `exit N`. Start with Bash `run_in_background`; 10–60 min. Refuses a job that still has `{PLACEHOLDERS}`. |
| `flow-worker.py theo-doi <out dir> <a.mp4,b.mp4,…> <job.txt>` | One line per finished file (`CLIP <name> <HH:MM> <bytes>`), `XONG` when all exist, `WORKER THOAT exit N; thieu: …` when the worker ends first. Use it as the Monitor command. |
| `flow-worker.py tien-do <job.txt> [n]` | The worker's last n narration lines (default 15), to answer "xong chưa?". |
| `flow-worker.py dang-chay` | Lists running Chrome workers. Must print `none` before you start one. |

## Placeholders in `mau-job.txt`

| Placeholder | Fill with |
|---|---|
| `{DU_AN}` | A unique job name (first line; `tien-do` finds the worker by it). |
| `{VIEC}` | What to make, in one sentence ("6 Omni Ingredients clips for the landing hero"). |
| `{CAP}` | The owner's credit cap for the whole job. |
| `{SPEC}` | The absolute path of the job spec file (prompts in code blocks, constraints first). |
| `{DU_AN_BUOC}` | Which Flow project to open or create, and its name. |
| `{ANH}` | The images to upload (absolute paths) and how to use them (start frame, ingredient refs, character refs). |
| `{CAI_DAT}` | Settings chip: mode, model, ratio, length, count, expected cost per submit. |
| `{CLIP}` | The clips in order: start frame or refs + prompt reference for each. |
| `{CHAT_LUONG}` | Download quality (720p "Kích thước gốc" unless the receiver needs the free 1080p upscale). |
| `{CHUAN_BI}` | Folder preparation (move old placeholder clips to `_cu/`; never delete). |
| `{OUT}` / `{TEN}` | The output folder and the exact file name of each clip. |
| `{KIEM}` | What to look for in each clip (wrong props, faces, text, cuts). |

`{FLOW_SKILL}` (the path of `flow-browser/SKILL.md`) and `{DOWNLOADS}` (the `downloads_dir` in `.phong/config.json`, default the owner's Downloads folder) are filled by `flow-worker.py` itself. The worker runs in the workspace folder and reads this skill first, then `flow-ui.md` and `download-workaround.md`.

## Seen on real jobs
- 01/12, one no-bowl remake: 1 Omni clip, 24 credits, done about 70 s after submit.
- 01/12, landing hero: 6 Omni Ingredients clips, 144 credits, about 50 minutes, handed one by one to the landing agent. Remake of 3 with "Stay in close-up … no pull-back" (72 credits) held the close-up after a 1–2 s wide opening but did not remove it, and one take gained a hard cut at 4 s: tell the receiver which seconds are usable. Flow adds a small ✦ mark lower right; "flat background" came back with a faint halo.
- The headless worker worked first time when the main session had lost Claude in Chrome mid-run.
