> **Adapted for phong-studio (2026-12-02)** from the studio's team excerpt `outlier-post-finder/references/video-frames.md` (sources credited inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Reading a video ad or a top-3 post from frames

A model cannot watch a video. It reads still frames as images and the speech as text, so the frames and the transcript are the review. This file adds two optional frame sets to the required ones, for video ads from the Meta pass and for the top-3 posts.

Method from advertising-ops by charlesdove977 (`skill/frameworks/video-ad-analysis.md`, commit 980cd60, MIT, notice at the end), adapted to our folders and to ffmpeg 9 (`-fps_mode vfr` replaces the old `-vsync vfr`).

## 0 · Still required (unchanged)
The manual's frames stay as they are: the first 3 s at 2 fps into `top3/<ID>/frames/f01.png …` (${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md, "Your job in the `research` stage"). The pipeline checks those. The sets below go into subfolders and never replace them.

Download first, into `data/` only (never `results/`):
`yt-dlp -f "bv*[height<=1080]+ba/b" -o "data/<ID>.%(ext)s" "<url>"`. For a Meta ad, the video URL is in `snapshot.videos[0]` (`video_hd_url`, else `video_sd_url`; for a carousel, in `snapshot.cards[]`); download it with `curl -L -o "data/<ID>.mp4" "<url>"`.

## 1 · The hook burst (first 2 s at 4 fps)
The hook decides the ad. A dense read of the first 2 seconds shows the first cut, the first text and the first motion that 2 fps can miss.
```bash
mkdir -p "top3/<ID>/frames/hook"
ffmpeg -hide_banner -loglevel error -i "data/<ID>.mp4" -t 2 -vf fps=4 "top3/<ID>/frames/hook/h%02d.png"
```
That gives 8 frames. Use them for the "Hook" line of the post: the opening visual, the on-screen text and when it lands, and the first movement.

## 2 · Scene changes (the structure)
To see the beats (problem, demo, proof, CTA card) without reading every second, keep only the frames where the picture changes a lot:
```bash
mkdir -p "top3/<ID>/frames/scenes"
ffmpeg -hide_banner -loglevel error -i "data/<ID>.mp4" -vf "select='gt(scene,0.4)'" -fps_mode vfr -frames:v 20 "top3/<ID>/frames/scenes/s%03d.png"
```
- 0.4 is the scene-change threshold (0 to 1). A one-take UGC video may give only 1–2 frames; then lower it to 0.25, or fall back to an even read with `-vf fps=1`.
- `-frames:v 20` caps the set so a fast-cut ad doesn't flood the folder.
- For each scene frame, note its time (run once more with `,showinfo` added after the select filter and read `pts_time`) so the beat map in `post.md` has timings.

## 3 · The speech
Prefer the API transcript (`/v1/facebook/adLibrary/ad/transcript`, the platform transcript endpoints). Only when there is none, pull the audio for a local transcript:
```bash
ffmpeg -hide_banner -loglevel error -i "data/<ID>.mp4" -vn -c:a libmp3lame -q:a 4 "data/<ID>.mp3"
```
Write the speech word for word in `transcript.txt`, or the reason there is none (no speech, music only).

## 4 · What to write from it
For each video, in `post.md`: the hook (first 3 s: visual, text, spoken line, sound), the beats with timings from the scene frames, the on-screen text, the spoken script in short, and the CTA (what it asks, when it lands). noi-dung's teardown reads these folders directly.

Don't review a video from its caption alone, from one frame, or without its speech.

## 5 · When to run the extra sets
- Always for the top 3 (cheap, local, no credits).
- For Meta pass ads, only for the shortlist ranked by `ad-library-teardown/references/ad-ranking.md`, and only when a video's hook or structure is unclear from its text.

---
Adapted from advertising-ops (charlesdove977/advertising-ops), Copyright (c) 2026 Charles J Dove, MIT License (https://github.com/charlesdove977/advertising-ops/blob/main/LICENSE). Rewritten in our own words; only the ffmpeg options are taken as they are.
