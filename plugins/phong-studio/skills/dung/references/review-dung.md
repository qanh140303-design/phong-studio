# Editing a faceless review (mode `review`): footage log, review cut, platform edits

The picture is the owner's own phone footage; generated shots only sit in the gaps he approved. Design: `${CLAUDE_PLUGIN_ROOT}/skills/phong/references/review.md`. Your usual rules hold (`dung/SKILL.md`: HyperFrames, captions, music and stem check, loudness, render rule, files into `results/`); this file adds what is special to reviews. Tool: `python -X utf8 "${CLAUDE_PLUGIN_ROOT}/scripts/tai_nguyen.py"`.

Never move, rename, re-encode in place or delete the owner's files in `tai-nguyen/`: work on copies inside `kich-ban/hf/` (or `dung/<platform>/hf/`).

## 1 · Stage `audit` (the footage log, before Cổng 0)
1. `tai_nguyen.py kiem <slug>` (inventory: duration, resolution, orientation, audio; warnings), then `tai_nguyen.py contact <slug>` (one 4×3 contact sheet per video in `tai-nguyen/_contact/`, with the time of each tile in `thoi_diem`). Without ffmpeg, open the videos directly and say so.
2. Look at every sheet and every photo. For each usable stretch (steady, in focus, lit, product clear) run
   `tai_nguyen.py tag <slug> <file> <type…> --doan <from>-<to> --tot <1-3> [--loi co-mat,hang-khac,rung,toi,mo] [--cat-duoc] [--ghi-chu "…"]`
   - Types: `hook`, `mo-hop`, `can-chat-lieu`, `dang-dung`, `ket-qua-that`, `bao-bi`, `gia-cta`, `b-roll`. A stretch may carry two (`mo-hop hook`); `--them` adds a type to a stretch already tagged.
   - Tag only the usable seconds: skip the hand reaching for the phone, the first and last wobble, refocusing.
   - `--tot`: 3 = hook-worthy, 2 = fine, 1 = only if nothing else.
   - **Flags:** a face anywhere (mirror, screen, glass, another person) → `--loi co-mat`; another brand's logo or pack → `hang-khac`; add `--cat-duoc` only when a 9:16 crop or a cover removes it for the whole stretch. `rung`, `toi`, `mo` are notes for the cut.
   - `ket-qua-that` only for his real result (the cooked dish, the finish on his hand, the clean floor), never for a listing photo.
   - Listing photos in `anh-san/`: `bao-bi`, `gia-cta` (a price screenshot), sometimes `hook`.
3. A re-audit after "Tôi quay thêm": tag only the new files (`kiem --json` marks them `"moi": true`).
4. Report (terse): videos and photos counted; usable seconds per type; files with faces or other brands and whether a crop fixes them; horizontal, short or dark files; anything the owner should re-film.

## 2 · Stage `master` (the review cut, before Cổng 3)
Build it as Job 1 of `dung/SKILL.md` (copy `template-ugc` into `kich-ban/hf/`, one clean timeline, `rough-cut.mp4` 9:16 1080×1920 30 fps, 25–35 s, H.264 + AAC, the safe boxes, no platform chips, `kiem-tra-video.sh … tiktok --stems …` must pass), with these review rules.

**The timeline comes from the match.** `tai-nguyen.json` → `khop` gives, per shot of `kich-ban/shot-list.json`, the file, its segment and its source. Lay the shots in that order with the voice from `kich-ban/voice/`. A shot marked "đoạn chỉ dài…" is slowed to at most ×0.8 or joined with a second stretch of the same type; "ảnh tĩnh" gets photo motion; "dựng trong bản dựng" (price) is your price card.

**His footage:**
- **Conform:** auto-rotation applied; horizontal files cropped to 9:16 around the action (scale to fill, never black bars or a blurred-background letterbox).
- **Stabilised feel:** phone footage shakes. Stabilise the shaky stretches before import with ffmpeg two-pass `vidstabdetect` / `vidstabtransform` (or `deshake` when vidstab is missing), then a 1.05–1.08 scale to hide the moving edges; or, for small shake, only a slow 1.00→1.04 push-in. Keep a little handheld life: no "jelly" warping, no locked-off look that reads as fake.
- **Cuts:** cut on the hand's movement; a cut every 0.5–1 s in the first 3–5 s, 2–3 s per shot in the middle, punchy again at the price; trim dead air and repeated motions; J- and L-cuts so the voice leads the picture. Long processes (pouring, stirring) may run ×1.1–1.25; hands in close-up stay real time.
- **Real sound:** keep his clean real sound (tearing, sizzling, pouring, clicks) on its own track, about 18–24 dB under the voice while she speaks, lifted in the pauses and the close-up "air" beats the script asks for. Mute any stretch with speech, TV or music in it.
- **Grade** every clip to his best-lit shot (white balance, exposure); warm and bright for food, kids and family. Never grade the real packshot overlay.
- **Faces and brands** tagged `--cat-duoc`: crop them out or cover them with the packshot chip (blur only as a last resort). One that can't be removed: drop the stretch and say so.

**Photos (photo motion):** Ken Burns as in `hf-ugc.md` §6 (one `fromTo` scale 1.00→1.08, `ease: "none"`), panning toward the detail the voice names, 2–3 s per photo. Listing photos are never shown as they are: crop, motion, and the price card over them.

**Generated shots** (source `flow` or `higgsfield` in the match): only in their own gaps, only their usable seconds, graded to his footage. Flow watermark removed by `scripts/kol/hau-ky/xoa_wm.py`. Where the label shows and isn't perfect, cover it with the real packshot chip. Never put a generated shot under a result line or a first-person line: if the script's timing pushes one there, re-time the picture, and if that fails, ask `bien-kich` for the line (never change words yourself).

**On screen:**
- Captions: mandatory, by `dung/SKILL.md` (about 64 px, heavy, outlined, 1–3 highlighted keywords, ≤ 45 characters per chunk), spelled exactly as script.md §3.
- **Price tag:** one chip on the price line: the price, the voucher and its expiry exactly as script.md §4 and the brief, about 1.5–3 s, a gentle slide or fade (about 0.3 s, power3.out), inside the safe box; over his price screenshot or the real packshot.
- **CTA:** the end card about 3 s; the platform's link route ("link ở bình luận ghim", "giỏ hàng") is added in the platform edit, as in Gọn.
- At most one short chip per frame besides the captions; no ad chip, no AI chip, no label text on the video (owner, 26/10 and 02/12).

**Voice:** the ElevenLabs files as in `dung/SKILL.md`; or his own recording: light noise reduction (`afftdn`, gently), loudness-matched, breaths kept, never time-stretched.

**Music and loudness:** exactly the `dung/SKILL.md` rules (carve 0.45, bed 10–12 dB under the voice, lifts, stem check `kiem-tra-nhac.sh` PASS, −14 LUFS, true peak ≤ −1 dBTP), with the real-sound track counted as SFX.

**`edit-package.md`:** as in Gọn, plus a per-shot table: shot id, type, source (owner / san / photo motion / flow / higgsfield / edit), file and seconds used, and what was cropped or covered. `kiem-duyet` reads it for its final check.

## 3 · Platform edits, fix pass, delivery
Jobs 2, 4 and 5 of `dung/SKILL.md`, unchanged: the first platform continues a copy of `kich-ban/hf/`, the others cut from it; `qa-tu-dong.sh <platform> <slug>` until exit 0; one fix pass from `kiem-duyet`'s list; files into `results/`. New footage from the owner after delivery replaces generated shots first (no credits).
