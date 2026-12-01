# Soát vùng an toàn: a second look at the platform UI (ffmpeg-check)

Two scripts taken from kajisho5/ffmpeg-skill (commit `e710a9a`, MIT) live in `${CLAUDE_PLUGIN_ROOT}/scripts/vendor/ffmpeg-check/`: `look.py --safe` shades what the app's own UI covers on a contact sheet, and `check.py --platform` prints a PASS/WARN/FAIL table of the file's specs. They only read the video and write one PNG where you tell them. Neither replaces `kiem-tra-video.sh` or `qa-tu-dong.sh`: they are a second opinion.

**The house numbers win.** The keep-clear zones in `platform-<platform>.md` (box x 70–930, y 290–1420; TikTok's hook/CTA band above y 1260 and left of x 780 below y 840) and in `noi-dung`'s caption manuals are the rule. ffmpeg-skill's own zones differ (TikTok: top 12.5 %, bottom 22 %, left 6 %, right 17 %; Reels: top 13 %; Shorts: top 15 %, bottom 22 %, right 15 %), and its loudness tolerance is ±2 LU where ours is ±1. When the two disagree, judge by the house box; when its shading covers text that the house box allows, look at that frame by eye and say which it is.

## When to run it
- `dung`, after the render and `qa-tu-dong.sh`, when a caption, chip or card sits near an edge, or a new layout is used for the first time.
- `kiem-duyet`, Check 4, when the 3×3 grid leaves a doubt about the right action rail or the bottom caption block.
- Before the first YouTube Shorts cut: the room has no Shorts manual yet (`dang-bai/references/nen-tang/youtube-shorts.md` uses TikTok's box as a working assumption), so the `shorts` shading is the only Shorts-specific view.

## Commands
Run from the workspace; write the PNG into the video's own `qa/` folder (Gọn: `san-pham/<slug>/dung/<platform>/qa/`; KOL: `<RUN>/qa/`), never next to the final file.

```bash
V="${CLAUDE_PLUGIN_ROOT}/scripts/vendor/ffmpeg-check"
# contact sheet, 8 frames, the platform's UI shaded: tiktok | reels (Instagram, Facebook Reels, Threads) | shorts
python -X utf8 "$V/look.py" final/tiktok.mp4 --safe tiktok --tiles 4x2 -o qa/vung-an-toan-tiktok.png
# single frames at the hook and CTA times
python -X utf8 "$V/look.py" final/tiktok.mp4 --safe tiktok --at 0.5 --at 14 -o qa/vung-an-toan
# spec table (exit 1 on a FAIL); the house loudness and peak as limits
python -X utf8 "$V/check.py" final/tiktok.mp4 --platform tiktok --lufs -14 --tp -1
```

- `look.py` refuses to replace an existing PNG: pass `--overwrite` on a re-run, or a new name.
- `check.py` reports "subtitles: none" as WARN: our captions are burned in, so ignore that row. A length over the platform's upload limit is a WARN there; the room's length ranges are in `kiem-tra-video.sh`.
- Read the PNG with the Read tool and say, per frame, whether anything readable sits under a shaded zone.
- Facebook and Threads have no own entry in the script's table: use `reels` for the shading and the house box for the verdict.

Tested on 02/12/2026 on a KOL TikTok final (1080×1920, 16.8 s): `look.py --safe tiktok` made the sheet in a few seconds; `check.py --platform tiktok` gave 13 checks, 0 FAIL, 1 WARN (subtitles).
