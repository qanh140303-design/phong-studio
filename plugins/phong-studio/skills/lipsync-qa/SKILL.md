---
name: lipsync-qa
description: Make talking-person videos of a real, consenting person look real, and prove it before delivery. Use before any lip-sync, dubbing or photo-to-talking-head job (sync.so, HeyGen lipsync or Avatar, Kling, OmniHuman, Higgsfield, fal) to prepare the footage, still and voice take, and after it to check that the clip carries our own take, the lips sit on the voice, frames are not repeated and the face is not frozen. Also covers swapping a product held in the hands. Generates nothing and spends no credits.
---

# Lip-sync QA

The team's rules come first: consent of the person on screen (written, kept on file), no public figures, no claims, no posting. This skill never calls a paid model. It prepares inputs, sets the order of routes and checks results.

Read `references/lipsync-realism.md` before choosing a route. The two scripts in `scripts/` come from fal.ai's `reels-creator` skill (MIT, `LICENSE-fal.txt`) and run locally with ffmpeg and numpy. On Windows run them as `python -I <script>`.

## 1 · Pick the route (most real first)

1. **Real footage of the person, then mouth-only lip-sync** (video in, audio in). Her own head motion, blinks and micro-expressions stay; only the mouth area changes. Models: sync.so `lipsync-2-pro` or `sync-3`, HeyGen `lipsync` in precision mode, Kling lipsync audio-to-video. This is the route for "looks AI, stiff face".
2. **Real footage, no lip-sync at all.** If she can say the final script on camera, record it and use her real voice, or re-voice only a few words with cuts on B-roll. Nothing beats this.
3. **A trained digital twin from 1–2 minutes of her footage** (HeyGen Digital Twin / Avatar V), then new scripts. Better than one photo because the model learns her real mouth and head motion.
4. **One photo to a talking head** (HeyGen Avatar IV / photo avatar, OmniHuman, Kling Avatar, H3 Max Lip Sync, Higgsfield). Last resort. Keep each shot short and cut away often.

A model that re-performs the line from its own speech (Higgsfield Intone, Seedance with `@Audio1`, Kling with its own voice) does not keep our take. Its lips then never match the cloned voice laid over it. Prefer models that take the audio file and return it unchanged, and prove it with check 3a.

## 2 · Prepare the inputs (before any credits)

**Footage for route 1:**
- Face front-on or near-front, the whole mouth visible all the time. The product, hands, hair or a microphone must never cross the mouth.
- She is talking in every second you want to re-sync. Silent or still stretches cannot be re-synced. Best: she reads the final script (or a script of the same length) on camera, so the mouth motion is already close.
- Even, soft light on the face; no backlight, no flicker. Phone on a tripod or a stand; stabilise handheld footage before upload.
- One face in frame. 1080p, H.264 MP4, constant frame rate (25 or 30 fps, no variable rate). Shots of 3–15 s; cut long takes into segments.
- Audio and video the same length. Set `sync_mode: cut_off` (sync.so) or keep `enable_dynamic_duration` off when the timing is fixed (HeyGen).

**The voice take (all routes):**
- The dry voice only: no music, no SFX, no room noise. Music goes back in the edit.
- One continuous take per shot, spoken at her natural pace (run `humanizer` and `loi-noi-viet` first, as always).
- Keep the exact file you sent. It is the reference for check 3a.

**A still for route 4:**
- A real photo of her, not a face pasted onto another body: a composite has mismatched light, skin and neck, and the model animates that mismatch into a stiff, masklike face.
- Face front-on, eyes open, looking into the lens, mouth closed and relaxed (lips just touching), neutral expression, no smile with teeth. Head and shoulders in the upper half of a 9:16 frame, the face at least about 400 px tall, sharp, evenly lit, no hands near the face.
- One still per set, reused for every shot of that set. If teeth come out blurred, test a second still made from the same photo with the mouth slightly open.

**Swapping the product in her hands:** see `references/lipsync-realism.md` §4. Short version: reshoot holding the real product if at all possible.

## 3 · Check the result (every clip, before it goes into the edit)

a. **Is it our take?** `python -I scripts/host_lipsync.py measure <take.wav> <clip.mp4> <shot-id>`. It cross-correlates the clip's sound with the take. A correlation of 0.98 or more means the clip carries our take; `take_at` is where the take starts in the clip. Below 0.98, the model re-voiced the line: the lips belong to its voice, not ours. Reject the clip; never lay our voice over it. The script also flags any frame rate other than 24 fps: for a 25 or 30 fps master, read that flag as "check the frame rate matches the master".

b. **Do the lips sit on the voice?** Matching word times is not lip-sync. Make a mouth strip and compare it with the voice level:
```bash
# crop the mouth (set the box x,y,w,h from one frame), 10 fps, 20 frames per tile
ffmpeg -v error -ss <t0> -t 2 -i clip.mp4 -vf "crop=<w>:<h>:<x>:<y>,fps=10,scale=160:-1,tile=10x2" -frames:v 1 mouth.png
# voice level every 0.1 s over the same 2 s
ffmpeg -v error -ss <t0> -t 2 -i take.wav -af "aresample=48000,asetnsamples=4800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - | grep RMS_level
```
Open lips should line up with loud tenths, and closed lips with pauses (30 dB or more below speech). One frame (40 ms) late is visible to viewers; ±20 ms is the goal. A mouth that closes in a real pause is correct, not a "jump".

c. **Frozen face and repeated frames.** Watch every face shot at full size, at normal speed, with sound. Count blinks: a real person blinks about every 2–10 s; none in 8 s reads as AI. The eyebrows, cheeks and head should move with the stress of the sentence; if only the mouth moves, the face is "stiff". After the edit, `python -I scripts/host_check.py <video.mp4> <plan.json>` compares each face segment with its source clip: repeated or skipped frames, picture correlation (r ≥ 0.95) and the voice within ±20 ms of the clip's own sound. Its plan format is `{"segments": [{"kind": "host", "line": "H1", "clip": "<clip.mp4>", "start": <s in video>, "in": <s in clip>, "n": <frames>}]}`.

d. **Never retime a face.** Speeding up, slowing down or a 24→30 fps conversion repeats frames, and the face is where it shows. Edit at the clip's own frame rate, and cut voice only in real pauses.

## 4 · Report

For each shot: route and model, input check (pass / what failed), 3a correlation and `take_at`, 3b verdict, blinks counted, frames repeated. Anything that fails goes back before the edit, with the reason in plain words.
