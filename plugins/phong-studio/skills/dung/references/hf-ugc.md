> **Adapted for phong-studio (2026-12-02)** from the studio's team skill `hf-ugc` (HyperFrames UGC cheat sheet). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# hf-ugc: HyperFrames cheat sheet for UGC ad edits

Distilled from the HyperFrames skills, the manuals and the round-1 files. Each section names its source. CLI: `npx --no -- hyperframes@0.8.177 <cmd>` (written `hf <cmd>` below). Start from `${CLAUDE_PLUGIN_ROOT}/templates/template-ugc/` (its README).

## 0. Workflow and render rule
1. Copy `template-ugc/`, fill `vars.json`, `node apply-vars.mjs`.
2. Edit. After each change: `hf check <dir>` (0 findings) and `hf snapshot <dir> --at <times> --describe false -o <tmp>`. Look at the PNGs.
3. Full render **once** at the end, and once more only after final fixes. Never render to "see how it looks".
4. `--quality delivery`, `--workers 2`, output to `final/`. Draft only for previews outside `final/`.
Source: `bo-cong-cu/CLI.md`, `hyperframes-cli/references/lint-validate-inspect.md` (discipline: check and look before render).

## 1. Composition contract (hyperframes-core/SKILL.md, data-attributes.md, minimal-composition.md)
- Standalone `index.html`: root `<div id="root" data-composition-id="main" data-start="0" data-duration="N" data-width="1080" data-height="1920">` directly in `<body>`, NO `<template>` wrapper (lint error `standalone_composition_wrapped_in_template`).
- Root size: `data-width/height` give the canvas (compile time; `--variables` can't change it). CSS `#root` uses `width/height:100%`, never 1920px.
- Root `data-duration` = render length, not the timeline length. Timeline longer: cut off. Shorter: holds the last frame.
- One `gsap.timeline({paused:true})` per composition, `window.__timelines["<id>"] = tl`, key = `data-composition-id`. No `__timelines = ... || {}` needed. Register after any async build.
- Determinism: no `Date.now`, unseeded `Math.random`, network, `tl.play()`, infinite repeats. Don't call `video.play()` or seek media.
- Fonts: local `@font-face` (Be Vietnam Pro in `bo-cong-cu/fonts/`), or lint `font_family_without_font_face`. GSAP local: `assets/vendor/gsap-3.14.2.min.js`.
- Lint traps (guaranteed first-build failures): `gsap_css_transform_conflict` (CSS `transform` plus a GSAP tween on the same property: use `fromTo`, or centre with flex/inset); `gsap_animates_clip_element` (never tween `autoAlpha`/`visibility`/`display` on a `.clip`: tween a child; no scene-exit `visibility:hidden`); `media_missing_id` (every `<audio>`/`<video>` needs an `id` or the render is silent); `media_crossorigin_breaks_preview` (no `crossorigin`); `video_nested_in_timed_element` (timing on the wrapper OR the video); no `<br>` in body text.
- A lint error switches off the layout and contrast audits: `check` then reports 0 samples. Clear lint first.

## 2. Timing, tracks, clips (hyperframes-core/references/tracks-and-clips.md, data-attributes.md)
- Any element with `data-start` is a clip. Add `class="clip"` (lint warns without). `<div>`/sub-comp clips need `data-duration`; `<img>` defaults to 3 s; video/audio default to source length.
- Window is half-open `[start, start+duration)`: land animations just before the end. Back-to-back clips don't overlap.
- `data-track-index` is only a Studio lane, never z-order or timing. Layering = CSS `z-index`. Two overlapping `<audio>` on one track: lint warns `duplicate_audio_track`.
- Root-level clips are auto-positioned absolute at 0,0, 100% size. Untimed backgrounds need their own `position:absolute; inset:0`.
- Relative start: `data-start="intro + 2"` (spaces required). A typo or cycle silently resolves to 0: snapshot to confirm.
- Video: `data-has-audio="true"` (keeps sound) or `muted`. Cut one source into pieces: copy the `<video>`, set `data-media-start` and `data-duration` on each. Constant speed `data-playback-rate` 0.1 to 10. Clip past root duration is cut: raise root `data-duration` (lint `clip_ends_past_root_duration`).
- `hf timeline [--json]` lists tracks and clips: use it instead of reading every file.
- Layout escape hatches (use the narrowest): `data-layout-allow-overflow`, `data-layout-allow-overlap` (on the text itself), `data-layout-allow-occlusion`, `data-layout-ignore`, `data-layout-allow-caption-zone`.

## 3. Sub-compositions and variables (hyperframes-core/references/sub-compositions.md, variables-and-media.md, composition-patterns.md)
- Keep `index.html` thin: host slots + audio + near-empty root timeline. One file per scene in `compositions/`.
- Host: `<div id="hf-hook" data-composition-id="ugc-hook" data-composition-src="compositions/hook.html" data-start data-duration data-track-index data-width data-height data-variable-values='{...}'>`. Host id = inner id = timeline key.
- File shape: `<html data-composition-variables='[...]'><body><template>` with `<style>`, root `<div id="<comp-id>" data-composition-id="<comp-id>" ...>` and `<script>` ALL inside `<template>` (head is discarded). Style the root by `#id`, never by class. Prefix inner ids with the comp id (ids must be unique on the assembled page).
- Host `data-duration` is the visible window: a shorter inner timeline holds its last frame. A sub-comp timeline can only animate its own subtree. Don't `master.add` a child timeline.
- Use `gsap.fromTo`, not `from`, inside sub-comps (seek-safe). No exit tweens needed: the runtime hides the clip.
- Variables: `[{id,type,label,default}]`, types `string|number|color|boolean|enum` (enum needs `options`). Bind with `data-var-text="id"` and `data-var-src="id"` (keep a real fallback `src`); scalars also appear as CSS `--id`. Values: `data-variable-values='{"id":"x"}'` per host, or `render --variables '{...}'` / `--variables-file`; add `--strict-variables` to fail on undeclared keys. Declaration = array, values = object.
- Don't wrap video in a timed wrapper (see lint trap). Media inside a sub-comp works.

## 4. Captions (house style in references/house-ad-template.md; embedded-captions/SKILL.md; hyperframes-studio SKILL (in `_skills-tat/`))
- Plain captions, not `embedded-captions`: that skill is for one presenter's footage only. It refuses clips with burned-in captions, multiple speakers or hard cuts. Rail (verbatim lower third) is default; "embed behind the subject" only on talking-head.
- House caption: Be Vietnam Pro 800, 64 px (Facebook 68, Threads 72), `#fffdf8`, dark outline from stacked `text-shadow`, 1-3 accent words per chunk, chunks at most 45 chars (Facebook 40) and 0.9-3.1 s, digits not words, 0.22 s pop-in, no exit animation, no word-by-word karaoke.
- One chunk = one `.cap.clip` with `data-start`/`data-duration` timed to the voice. All chunks in ONE caption track: a single sub-comp host with `data-track-kind="captions"`.
- Safe box 9:16: x 70-930, y 290-1420; captions `left 70, right 150, bottom 500`. Scenes end above the caption band. No disclosure or AI chip (owner, 26/10/2026): leave the template's disclosure text empty, which hides the chip.
- Uppercase two-line Vietnamese: `line-height` at least 1.3 (round 1 bug). Captions on light scenes need a dark pill or the contrast audit fails.
- Contrast audit: 4.5:1 normal text, 3:1 text of 24 px+ (19 px+ bold); the finding gives `suggestedColor`. `check --caption-zone "x0=0;y0=.82;x1=1;y1=1;severity=error"` flags text inside the caption band.

## 5. Audio, music bed, ducking (hyperframes-audio/SKILL.md, attributes.md; core/creator-editing-recipes.md)
- `<audio id src data-start data-duration data-track-index data-volume>`; `data-volume` 0 to 3.98 is the static gain.
- Fades and ducking: `data-automation='{"version":1,"lanes":[{"target":"volume","points":[{"t":0,"v":0},{"t":1,"v":1}]}]}'`. `t` is clip-local seconds. Lane wins over a GSAP `volume` tween: use one, never both.
- Groups: `data-audio-group="voiceover|music|sfx"` on clips. Music in exactly ONE `<hf-audio-group id="music">` with voice, SFX and room tone outside it (needed by `scripts/edit/render-both.sh`). Keep the voiceover group voices only.
- Voiceover carve (required whenever music plays under a voice): put both tracks in, then `node .claude/skills/hyperframes-audio/scripts/carve.mjs --comp <hf>/index.html --bed music-bed --voice vo-01 --strength 0.45 [--dry-run] --core ${CLAUDE_PLUGIN_ROOT}/templates/bo-cong-cu/hyperframes-core`. Never put a carve on the voice. Strength **0.45** (range 0.35–0.5, never 0.8: at 0.8 the test-2 music vanished, 19 dB of ducking plus cuts in the 250 Hz–2.5 kHz band that phone speakers play). Re-running replaces only the carve parts.
- Music bed level (owner rule 25/10/2026: every video has audible background music):
  - Set the bed's static `data-volume` so the uncarved bed sits 5–6 dB under the voice, e.g. voice stem −18 LUFS and bed about −23/−24. The carve then holds it about 10–12 dB under while she speaks, and releases it in the pauses.
  - Lifts on the music group's gain lane:
    - hook 0–3 s and the last 1.5–2 s: 3–6 dB under the voice, or full level where there is no voice
    - pauses of 0.4 s or more: +3 to +4 dB
    - ramps of 0.15–0.3 s
  - Never dip deeper than the carve. The reminder or warning line keeps the same 10–12 dB as every other line.
  - The bed is audible from frame 1 (fade-in no longer than 0.3 s). Close with a 0.8–1.5 s fade or a clean button.
  - Pick or cut a track whose melody sits in 300 Hz–3 kHz (pluck, piano, guitar, light percussion). Sub-bass pads vanish on phones.
  - Stem check before delivery: render a voice-only and a music-only stem (same composition; the music group alone keeps its carve and lanes), then run `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-nhac.sh <voice-stem.wav> <music-stem.wav>` (ffmpeg `ebur128`, 0.4 s windows). FAIL (exit 1) if the median bed under speech is more than 14 dB or less than 8 dB under the voice, or if the pauses show no lift of at least 2 dB. The hook and the last 2 s are reported, not gated.
- Master ceiling: `data-fx-chain` on the top-level root, `truepeak` last, ceiling 2 dB under the limit. Reverb/delay tails make the rendered track longer: expected.
- Loudness: `hf normalize-audio <dir> --target <id> --lufs -14 --write`; measure the file with ffmpeg `ebur128` (target about -14 LUFS, true peak at most -1 dBTP). `hf audio <files> --only loudness,silence --json`.
- SFX: `bo-cong-cu/sfx/` (whoosh-short, pop, riser, ...). Keep them clearly under the voice. Keep room tone so silence is never dead.

## 6. Motion: punch-ins, Ken Burns, keyframes (hyperframes-keyframes/SKILL.md; core/references/creator-editing-recipes.md)
- Punch-in/zoom/pan: tween `scale` + `x`/`y` on a NON-timed inner wrapper, never on the timed clip. Hard punch = `tl.set`, smooth = `tl.to`.
- Ken Burns on a still: one `fromTo` scale 1 to 1.08 with `ease:"none"` on the image inside its frame.
- Crossfade: overlapping clips with opposite opacity tweens (plus opposite volume lanes if they carry sound).
- Seek-safe only: finite repeats, labels and position params instead of delays, `immediateRender:false` for later `from/fromTo` on the same property. Final state is part of the animation.
- Check motion: `hf keyframes <dir> --json`; one proof shot `hf keyframes <dir> --selector "#x" --shot out.png --samples 6`. Motion intent can be asserted in a `*.motion.json` sidecar (`appearsBy`, `before`, `staysInFrame`, `keepsMoving`), checked by `check`.
- Frame 1 shows the hook: no fade from black, no logo intro.

## 7. CLI commands (hyperframes-cli/references/lint-validate-inspect.md, preview-render.md; verified with `--help` on 0.8.177)
- `hf lint <dir>` quick static pass while iterating. `hf check <dir> [--json] [--samples 9] [--at 1.5,4] [--at-transitions] [--no-contrast] [--strict] [--snapshots] [--range s,e]`: the gate (lint + runtime + layout + motion + contrast in one browser). Don't run `lint` right before `check`. `validate/inspect/layout` are old aliases: use `check`.
- `hf snapshot <dir> --at 0,1.5,3 [-o <tmp>] [--frames 5] [--range s,e] [--composition <id>] [--zoom "#sel" | "x,y,w,h"] [--no-end] [--describe false]`. `--describe false` stops an outside vision call. `--at` adds an end frame unless `--no-end`.
- `hf render <dir> -q delivery -w 2 -o final/<platform>.mp4 [-c file.html] [-f 30] [--variables '{}'] [--strict]`. Qualities: draft, looks (default), delivery. After a render read its summary line (beginframe vs screenshot, GPU mode).
- Both-file render: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/render-both.sh <hf> <platform> delivery <final-dir>` (TikTok, Instagram).
- Then `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-video.sh <render.mp4> <platform>`.
- Preview: `hf preview <dir>` (close it when done). Never call `hyperframes events` (telemetry only).
- Newer skill commands may not exist in 0.8.177: say so and fall back.

## 8. Errors seen in round 1 and fixes
| Seen | Fix |
|---|---|
| Hook "KIỂU NẢY": stacked Vietnamese marks touched (line-height 1.16) | uppercase two-line blocks `line-height` at least 1.3 plus a 40 px gap (tiktok manual, QA 19/10) |
| Chip under the platform tabs (top 120-190) | no chip at all since 26/10/2026 (owner): leave the disclosure text empty |
| Hook/CTA collided with the TikTok action rail | text inside x 70-930, y 290-1420; TikTok CTA band above y 1260, left of x 780 below y 840 |
| CDN GSAP tag in the skeleton | swap for `assets/vendor/gsap-3.14.2.min.js` |
| Silent render | `<audio>` without `id`; add one |
| Music not removable in the no-music file | music not in one `<hf-audio-group id="music">`; `render-both.sh` asserts it |
| `media-use resolve --type bgm` fails | heygen CLI not installed: use the track the owner approved at gate 2 (the new track for this product, or the old `kho-nhac/` track the owner listened to), or an owner track |
| Python prints break on Vietnamese | run `python -X utf8`, pass Windows paths |
| 4 renders at once starve RAM | `--workers 2` |
| New-skill command missing | skills are newer than 0.8.177: fall back, note it in `edit-log.md` |
| Sub-comp renders unstyled or the wait is 45 s per scene | `<style>/<script>` outside `<template>`, or host id differs from inner id |
| `check` says 0 samples | a lint error switched the audits off: clear lint |
| Captions unreadable on light scene (contrast 1.16) | dark pill behind captions, lighter accent |
| Scene text overlapped captions (`content_overlap`) | end the scene box above the caption band |
