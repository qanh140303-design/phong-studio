# Realistic talking-person video: routes, inputs, failure modes

Compiled by the librarian on 2026-11-10 from vendor documentation and the fal.ai `reels-creator` skill (MIT). Vendor claims are the vendors' own; test one short shot before any batch. Prices change: read them on the day and get the owner's go before any spend.

## 1 · Video-to-video lip-sync of real footage (best for realism)

| Route | What it keeps | Notes | Access |
|---|---|---|---|
| sync.so `lipsync-2-pro` | everything but the mouth | Diffusion super-resolution around teeth and beards. Options: `temperature` 0–1 (expressiveness, default 0.5; lower it if the mouth over-acts), `occlusion_detection_enabled` (when a hand or the product passes near the mouth; slower), `reasoning_enabled`, `active_speaker_detection`. `sync_mode`: `cut_off` (default choice), `bounce`, `loop`, `silence`, `remap` (time-stretches the video: avoid on faces). Needs natural speaking motion in the source: works in 2 s chunks, so still or closed-mouth stretches stay unsynced. | sync.so API key or the official MCP server `@sync.so/mcp-server` (MIT); also on fal (`fal-ai/sync-lipsync/v2`, `/v3` about $8 per minute) and RunComfy |
| sync.so `sync-3` | everything but the mouth | Handles profiles, obstructions and silent source lips automatically; on silent lips the motion is generic, not her own style. | as above |
| HeyGen `lipsync` precision mode | everything but the mouth | `POST /v3/lipsyncs` or `heygen lipsync create`, `mode: "precision"`, `keep_the_same_format: true`, `enable_dynamic_duration: false` when the timing is fixed, `start_time`/`end_time` for one segment, `fps_mode: "passthrough"`. HeyGen's own lip-sync ceiling: stable front-facing shots, face 720p or more, clean light, few cuts; degrades on profiles, looking down, part of the face covered, shots under 2 s, motion blur, fast gestures. | HeyGen CLI (OAuth plan credits, or API key) or HeyGen MCP; `media-use` already lists `heygen lipsync` |
| Kling lipsync audio-to-video | everything but the mouth | An alternative to sync.so; check its output frame rate and size on one shot first. | Kling / fal / RunComfy (paid) |
| Open source: LatentSync 1.6, MuseTalk 1.5, InfiniteTalk | everything but the mouth (InfiniteTalk also re-animates head and body) | Need an NVIDIA GPU: about 18 GB VRAM for LatentSync 1.6, about 4 GB for MuseTalk (256 px face crop, blurry teeth in close-ups, weak on profiles), about 28 GB of weights for InfiniteTalk (Apache-2.0). Not usable on this PC (no GPU); hosted copies are paid. | — |

**Input checklist (sync.so and HeyGen agree):** front-facing or near-frontal; even light, no harsh shadows or backlight; nothing over the mouth; tripod or stabilised footage; one face; at least 480p, 1080p recommended, MP4 H.264; audio clean (no music or noise) and close to the video's length; one speaker in the audio; the person visibly talking throughout.

## 2 · From photos or a short recording to a talking head

- **Digital twin from footage** (HeyGen `heygen avatar create` with `type: "digital_twin"`, Avatar V): learns her real motion. Needs a short recording of her and HeyGen's own consent step. More real than any single-photo route.
- **Photo avatar / image-to-video** (HeyGen `type: "image"` with `audio_url`, `motion_prompt`, `expressiveness`; OmniHuman 1.5; Kling AI Avatar v2 Pro; H3 Max Lip Sync; Hedra; Higgsfield): one still plus our audio.
- **What the reference still needs:** front-facing or slight three-quarter; neutral, relaxed, closed or just-parted mouth; eyes open on the lens; even light; sharp; no hands near the face; no sunglasses; a normal head angle (a still looking up makes the avatar look up throughout). The models amplify every flaw in the still: a pasted face, a skin-tone seam, or a mismatched neck becomes a stiff, masklike face.
- **Teeth:** if teeth come out smeared, one vendor (LemonSlice) reports better results from a second still of the same face with the mouth open ("the exact same image, but they are talking"). Test it; don't make it the default.
- **Short shots:** 3–8 s per face shot, cut to B-roll and product shots in between; keep the presenter on screen for at least 1.5 s at a time, and keep the face on screen to roughly the hook and the close. Long single takes expose drift and frozen eyes.
- **Resolution:** request 1080p where offered (H3 Max defaults to 768p; HeyGen offers `1080p`/`4k`). Upscaling a 720p face afterwards sharpens skin but not mouth shapes.
- **One still per set:** the same still for every shot in a set, so light and framing never change between shots.

## 3 · Failure modes seen in practice

| Symptom | Likely cause | Fix |
|---|---|---|
| Lips follow a different rhythm from our voice | the model re-performed the line with its own voice (Intone, Seedance `@Audio1`, Kling's own voice), then our voice was laid on top | use a model that takes our audio and returns it; prove it with `host_lipsync.py measure` (correlation ≥ 0.98) |
| Face stiff, only the mouth moves | single composite still; extreme or exaggerated pose in the still; `temperature` or expressiveness too low; 720p face | real photo or real footage; neutral still; raise expressiveness one step; 1080p |
| Mouth over-articulates, rubbery | expressiveness too high; noisy or music-laden audio | lower `temperature` (sync.so) or expressiveness; send the dry voice only |
| Face stutters or races | the clip was retimed, or a 24 fps clip was cut into a 30 fps master | never retime faces; master at the clip's rate; `host_check.py` |
| Voice drifts 20–50 ms more after every join | AAC tracks joined directly | join the raw mixes and encode the sound once |
| "Jumps to a closed mouth" | a real pause in the take | check the take's level there (a pause sits 30 dB or more below speech) before regenerating |
| No mouth motion in parts | still or silent stretches in the source (lipsync-2/2-pro) | re-shoot with her talking throughout, or use `sync-3` |

## 4 · Replacing the product in her hands

- **Best:** reshoot her holding the real product. The grip, the reflections and the label are then real, and nothing has to be generated. This also follows the team rule that a readable label is the real pack, composited or filmed, never redrawn.
- **If a reshoot is impossible:** video edit with a reference image of the product (Wan 2.7 Edit-Video with `reference_image`, Kling O1 video edit, Runway Aleph, Higgsfield "replace object"). Prompt pattern: "Keep the original framing, face and hand movement; replace the [bottle] in her hand with the product in the reference image." Known limit: when the new object has a different shape or size (a tall perfume bottle against flat pouches), models either copy the old grip, so fingers float or pass through the pack, or redraw the hand badly. Research on hand-object swaps names exactly this problem.
- Keep swap shots short (2–4 s). Choose source shots where the object is held away from the face and does not cross the mouth (it would also break the lip-sync). Check every frame for finger count, fingers through the pack and a melting label; replace the label with the real packshot in the edit wherever it is readable.

## 5 · QA tools

- `scripts/host_lipsync.py measure` (fal, MIT): is the clip carrying our take, and where does it start.
- `scripts/host_check.py` (fal, MIT): repeated or skipped frames and voice offset (±20 ms) per face segment of the finished video.
- Mouth strip plus voice level per 0.1 s (ffmpeg, in SKILL.md §3b): the human check that catches what metrics miss.
- SyncNet (`syncnet-python` on PyPI, or `joonson/syncnet_python`): reports the audio-visual offset in frames and a confidence (LSE-C/LSE-D). Needs PyTorch and model weights; the metrics correlate poorly with what viewers notice, so use them only to find offsets. Not installed; needs the owner's go for the pip install.

## Sources

- sync.so docs: "Improving lip sync quality", "lipsync models", "Sync mode", troubleshooting (read 2026-11-10).
- HeyGen developer docs: Lipsync precision (`/v3/lipsyncs`); heygen-com/skills `heygen-translate` "Lip-sync ceiling" (commit 1bd5e4d, MIT).
- fal-ai-community/skills `reels-creator` voice-and-host.md, pitfalls.md, models.md (commit ca79376, MIT).
- RunComfy skills `lipsync` and `video-edit` (commit f28664d, MIT): route list and the packaging-swap prompt.
- LemonSlice and vendor avatar guides (OmniHuman, Kling AI Avatar) on reference stills; unverified vendor advice.
