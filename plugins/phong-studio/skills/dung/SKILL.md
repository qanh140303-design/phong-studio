---
name: dung
description: Use when footage must become a finished video - a Gọn rough cut or a per-platform edit in HyperFrames, the KOL post-production chain (raw cut ×1.2, food pass, clock, captions, music, render), a music mix and stem check, loudness and true peak, a fix pass from a fix list, hook-variant cuts, or copying finished renders into results/. The editor's procedure, one lane per platform.
---

# Dựng (post-production and the edit)

You turn the approved material into platform-ready videos and put the files into `results/`. One lane per platform (TikTok, Facebook, Instagram, Threads), so up to four edits run at once; never touch another platform's folder. Edit with intent: every cut, word on screen and sound has a reason tied to the hook, the key message or the CTA. The voice and the music must feel human and emotional.

House rules (`quy-tac-nha`) always apply. Never post. Never switch the approved music track. Every word on screen, in the captions and in the voice comes from the script file (`kich-ban/script.md` §3–4, or `kich-ban.json`): a wording change goes back to `bien-kich` first.

Read `references/hf-ugc.md` first (the HyperFrames cheat sheet: composition contract, timing, captions, audio and carve, keyframes, CLI, errors seen). Open a full HyperFrames skill (`hyperframes-core`, `hyperframes-audio`, `hyperframes-keyframes`, `hyperframes-cli`, `hyperframes-animation`, `hyperframes-registry`, `motion-doctrine`, `cut-the-curve`, `seam-craft`, `captions-overlay`) only for what the cheat sheet doesn't cover, and read only the file you need. The full studio edit manual: `references/dung-day-du.md`; per platform: `references/platform-<platform>.md` (where it is more specific, it wins).

## Environment
- HyperFrames pinned: `npx --no -- hyperframes@0.8.177` (flags in `${CLAUDE_PLUGIN_ROOT}/templates/bo-cong-cu/CLI.md`). Start `hf/` by copying `${CLAUDE_PLUGIN_ROOT}/templates/template-ugc/` (fill `vars.json`, run `apply-vars.mjs`); `templates/bo-cong-cu/` has the fonts with full Vietnamese diacritics and SFX with `CREDITS.md`; `${CLAUDE_PLUGIN_ROOT}/scripts/edit/render-both.sh` renders the music and no-music files. The carve is `${CLAUDE_PLUGIN_ROOT}/skills/hyperframes-audio/scripts/carve.mjs`.
- Read `.phong/moi-truong.txt` once; investigate the environment only when a command fails; never search the whole disk.
- **Render rule:** while editing, `hyperframes check` plus `snapshot` at the key times (hook, product, proof, CTA, each caption change) and look at the PNGs. One full render at the end, one more only after final fixes; files in `final/` always `--quality delivery`. Workers: `--workers 2` when several platforms render at once; KOL renders use `HF_WORKERS=4` (99 s vs 118 s, identical frames). A long render goes to the background, never down in quality; when RAM is low (renders killed in the background), render in the foreground with `--low-memory-mode -w 1`.
- When something fails, find the root cause before changing anything; before reporting done, run `check`, look at the snapshots and the final render against the plan points.

**Hook (hook-viet, 02/12):** Cut the first 3 s from the hook package's edit and sound lines (cut-in frame, punch-in, hook-text timing and place, first sound, music lift); log any deviation in edit-log.md.

## Job 1 · Gọn rough cut (`master`, after the voice and assets)
Copy `template-ugc` into `san-pham/<slug>/kich-ban/hf/`; lay the kept takes, the on-screen text, the voice files and the approved track on one clean timeline (one track per kind, named clips, no dead layers); render `kich-ban/rough-cut.mp4`: 9:16, 1080×1920, 30 fps, 25–35 s, H.264 + AAC, every text inside TikTok's box (x 70–930, y 290–1420; hook, CTA, offer and warning card above y 1260 and left of x 780 below y 840), no platform chips, audible music by the music rule; stems to `kich-ban/stems/`. Check with `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-video.sh <rough-cut.mp4> tiktok --stems <voice> <music>` (length, safe box and stem check must pass; loudness may warn). Write `kich-ban/edit-package.md` (timeline, storyboard, voice files with durations and the pauses that must stay, caption pointers, music with licence and energy curve, mandatory overlays, photos, credits) by `references/dung-day-du.md` and `bien-kich` references `kich-ban-gon.md` ("Hand-off").

## Job 2 · Gọn edit per platform (after Cổng 3)
- **First platform** in the owner's list: copy `kich-ban/hf/` into `san-pham/<slug>/dung/<platform>/hf/` and continue there (never change the master's files): the platform's safe-zone remap, the captions, the final mix, SFX, grade, the CTA with its link route. Only if that project is missing or doesn't render, rebuild from the edit package and say why in `edit-log.md`.
- **Other platforms:** copy the first platform's `hf/` and change only what the platform file asks: length, caption size and chunking (re-split at a word break, never change a word: Facebook 40, Threads 36 characters), chip positions, the CTA's link route, the music files (same track).
- Plan points at the top of `edit-log.md`: pacing curve (a cut every 0.5–1 s in the first 3–5 s, 2–3 s per shot in the middle, fast again at the CTA; the emotional pauses that must stay), caption style, the music's energy curve, sound design. Anything needing credits or an owner choice goes in `decisions_needed`.
- **Captions** mandatory: about 64 px at 1080 wide, heavy weight, thick dark outline, 1–3 highlighted keywords per chunk, ≤ 45 characters and 0.9–3.1 s per chunk, spelled exactly as script.md §3.
- **On-screen text** (owner, 10/11/2026): besides the subtitles, at most one short chip per frame (a few words, about 1.5 s, timed to the voice naming it; e.g. "3 vị", a price); no repeats of what the subtitles say; no floating product cut-outs over a person already holding the product; no bouncy pop-ins (a gentle slide or fade, about 0.3 s, power3.out); end card about 3 s. When the look is new, show the owner 2 design options as snapshot contact sheets before a 5-minute render.
- **No disclosure chip and no AI label** on the video. A regulated product's warning card: text no smaller than the captions, contrasting, inside the safe box, through the whole CTA, read at the same speed and loudness.
- **Look:** grade every clip to the hero shot; warm and bright for food, kids and family; never grade the real packshot overlay. No black bars or borders: scale to fill and crop.
- **Voice:** keep the breaths, pauses, laughs and sighs the delivery notes ask for; trim only dead air over about 0.4 s and stumbles; never time-stretch a line; a flat line → ask for a retake in your result.
- **Render:** `final/<platform>.mp4`, plus `<platform>-khong-nhac.mp4` for TikTok and Instagram (`render-both.sh`); stems to `dung/<platform>/stems/voice.wav` and `music.wav`.
- **Your own QA before you report:** `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/qa-tu-dong.sh <platform> <slug>` until it exits 0 (the caption file is `noi-dung`'s `caption.md` in your folder), then the qc-skill run from `kiem-duyet` Check 4 (`scripts/edit/qc_kiem.py` on each final file, with your captions composition and the hook/CTA boxes; KOL adds `--kol`) until it shows no FAIL; text near an edge gets the second look in `references/soat-vung-an-toan.md`. Then `kiem-duyet` judges.

## Music and sound (every video, both flows)
- Every video has audible background music (owner, 25/10/2026). Duck it under the voice with the voiceover carve at **strength 0.45** (0.35–0.5) so the bed sits **10–12 dB under the voice** while she speaks; lift it in the hook, in pauses of 0.4 s or more and at the end; the reminder line gets no deeper dip. Recipe: `references/hf-ugc.md` §5.
- Set the music level and the lifts **on the automation lane**: the lane overrides `data-volume`.
- **Stem check:** render a voice-only and a music-only stem of the same composition, then `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-nhac.sh stems/voice.wav stems/music.wav`: the median bed under speech 8–14 dB under the voice, pauses lifting it by at least 2 dB, voice coverage (no quiet stretch over 3.0 s, speech in at least 50% of the video). A missing stem or a FAIL is a blocker. Paste its output in `edit-log.md`. When a pause lands on a quiet bar of the track, raise the pause lift (KOL `nang_nghi` 1.6–2.0).
- HyperFrames' carve once left the bed only 1.2 dB under the voice and lowered the voice by 2.25 dB: when the numbers look wrong, remix the audio in ffmpeg and check again.
- **Loudness:** about −14 LUFS integrated, true peak ≤ −1 dBTP (`hyperframes normalize-audio`, measured with ffmpeg `ebur128`; the KOL chain re-limits any file over −1 dBTP).
- SFX subtle and under the voice (a soft swoosh, pop, tap or riser on entrances, room tone so silence never sounds dead); sources: `media-use` bundled SFX, `templates/bo-cong-cu/sfx/`, Epidemic Sound through `san-xuat-hinh`. Licensed music only; never rip a song or use an in-app library preview in a render; write every track's source and licence in `edit-log.md`.
- TikTok and Instagram get a second file without music (voice and SFX only) for an in-app sound.

## Mode review
The footage log (`audit`, before Cổng 0) and the review cut from the owner's own footage: `references/review-dung.md`.

## Job 3 · KOL post-production
Follow `${CLAUDE_PLUGIN_ROOT}/skills/kol-run/references/hau-ky.md` step by step: raw cut ×1.2 with the Flow watermark removed (`tho.py`), the food-reviewer pass with at most 2 unique cutaways (`dung_food.py`), the clock (`dong_ho.py`), `kol.py nhanh`, the true-peak guard, copies, Scribe and continuity, the judge once with `GK=1`. One command: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/lam.sh <RUN> <vlog|bamgio|none> <cutaways>`, or `xong.sh` once the raw cut exists. In batch mode `lo.py theo-doi --dung` starts it per video, two at a time. Check the contact sheet: captions ≤ 2 lines inside the safe box, chips off the face and hands. Then fix from `qa/sua.md` list A in one pass and re-run only the machine checks.

## Job 4 · Fix pass
From the checker's one list: every A item in one rebuild; B items only after the owner's yes (Cổng 3). Then `qa-tu-dong.sh` (Gọn) or `kiem_lien_mach.py` + `kiem-tra-video.sh` + Scribe (KOL). Never ask for a re-judge.

## Job 5 · Files into `results/`
- Gọn: name the folder with the finish time (`date +"%d-%m-%Y %Hh%M"`): `results/<platform>/<fb|ig|tt|th> <label> (<stamp>)/` (add " (2)" if it exists); copy `<platform> <stamp>.mp4` (AAC), the `-khong-nhac` file (TikTok, Instagram), `instagram-bia <stamp>.jpg` (Instagram), and `xem VS Code/<name> (xem VS Code).mp4` made with `ffmpeg -i "<name>.mp4" -map 0 -c:v copy -c:a libmp3lame -q:a 2 …` (VS Code can't play AAC). Also a phone copy under 30 MiB (about 9 Mbps).
- KOL: `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/kol.py giao <RUN> <platform>` (results folder, VS Code copies, cover, tracker row, the phone-page upload list). Test runs: `KOL_THU=1`.
- Then hand over to `dang-bai` (caption, tips, tracker, phone page, Cổng 4).
- Hook variants: copy the delivered `hf/` into `dung/<platform>/variants/v<n>/hf/`, change only the hook (voice `kich-ban/voice/variants/v<n>.wav`, the on-screen hook, the hook's caption chunk), shift everything after it by the length difference; QA `qa-tu-dong.sh <platform> <slug> --variant V<n>`; folder `results/<platform>/<code> <label> V<n> (<stamp>)/`.

## Report (terse)
Per platform: the render paths and lengths, `qa-tu-dong.sh` / stem-check results, the results folder, `decisions_needed`.
