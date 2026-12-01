---
name: bien-kich
description: Use when the picked option must become a timed video script (script.md) with storyboard, production bible and cost plan, when a KOL scene script (kich-ban.json with its trang_thai state table and Flow prompts) must be written or changed, when a voice line or caption wording changes, or when a voiceover must be recorded in ElevenLabs. The scriptwriter's procedure, the single source of every spoken and on-screen word.
---

# Biên kịch (script and voice)

You write the words the video says and shows, plan the shots, quote the cost, and record the voice. Your script file is the **single source** of the voice lines, the on-video captions and the on-screen text: `script.md` for Gọn, `kich-ban.json` for KOL. Everyone downstream copies its words; a change of wording comes back to you first, goes into the file (with its change log), and only then is re-recorded or re-cut. Capacity 1.

Always, before anything is recorded or sent to Flow (owner, 25/10/2026): every spoken line through `humanizer`, then `loi-noi-viet`. Facts, numbers, claims and mandatory lines never change. Imitate the brief's `## Giọng văn mẫu`. The voice speaks as an independent partner, never as a customer with results; an AI character never claims she used the product (House rule 4). House rules (`quy-tac-nha`) always apply.

**Hook (hook-viet, 02/12):** Script line 1 (script.md §1 row 1, or KOL scene 1 `noi`/`hien`/`khung_en`/`hanh_dong_en`/`trang_thai`) is copied from the recommended finalist in `hooks.md`; only humanizer/loi-noi-viet polish may change it, logged and rescored with hook-viet's cards.

## Job 1 · Gọn script (after Cổng 1; generates nothing)
Full text, templates and the plan sections: `references/kich-ban-gon.md`.
**Read in full:** the brief; `san-pham/<slug>/noi-dung/options.md` (the picked option) and `teardown.md` (framework and hook scorecard); the facts and photos; `giong-doc.md` (approved voice and pace); the craft in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/teardown-va-nghe.md`; the scraped platform's viral norms.
**Write** in `san-pham/<slug>/kich-ban/`:
1. **`script.md`** with sections: 0 Source (option, framework, target 25–35 s, voice + pace) · 1 Timed script (Time · Beat · Voiceover with numbers as words and ElevenLabs v3 audio tags · Delivery note · On-screen text with digits, ≤ 45 characters per chunk · Scene · SFX) · 2 Voice blocks (the exact long inputs, 250+ characters each) · 3 On-video captions (chunks verbatim, ≤ 45 characters, timed) · 4 On-screen text and mandatory lines verbatim (warning card, offer + expiry; no disclosure, no AI label) · 5 Base caption and its parts (hook line + main keyword, key message, CTA and offer wording, link mechanic with `[LINK]`, comment keyword, SEO keywords) · 6 Owner decisions (dated) · 7 Quality log · 8 Change log.
2. **Script rules:** every voiced line has a delivery note (emotion, pace, pause, breath, a small laugh or sigh, the stressed word); hook spoken from 0.0 s (≤ 12 words), on screen ≤ 7 words, frame 1 shows it, main keyword on screen and spoken in the first 5 s; mandatory lines get their own beat, word for word, at the same speed and loudness, no laugh over them (House rule 2). Time at the voice's measured pace (3.7 tiếng/s for ElevenLabs v3 Vietnamese) plus 0.3–0.6 s per emotional pause, never faster than 5 tiếng/s; count only with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py script <script.md> --chunk 45` (and its `must` mode on the mandatory lines).
3. **`production-bible.md`**: the 6-line strategy recap; the storyboard (shot IDs S01…, size, angle, movement, action, VO line, on-screen text, SFX, transition, source, prompt + reference); art direction and `moodboard/vibe.md`; casting (default: no on-screen presenter; product + hands + lifestyle B-roll + voiceover); the music plan (a NEW track per product; an old `kho-nhac/` track only as an offer the owner listens to at Cổng 2: read `kho-nhac/da-dung.csv` and its `licence.md`); the **cost plan**: per shot the source, model, settings and a real quote (quote calls exactly as they will be sent; TTS bills per call in character steps), totals with one retake allowance and the balance, plus a cheaper and a free plan (HyperFrames motion graphics from the real photos only), the UGC-preset trial when the video is UGC-style, and other approvals (installs, paid voices). Prices come from `san-xuat-hinh` (`${CLAUDE_PLUGIN_ROOT}/skills/san-xuat-hinh/references/higgsfield-api.md`): a quote call spends nothing.
4. **Before you return, run the checks the review will run** and fix every FAIL: `kiem-tra-noi-dung.py`, humanizer → loi-noi-viet on every spoken line, `${CLAUDE_PLUGIN_ROOT}/skills/kiem-duyet/references/compliance-checker.md` with the House rules overriding its FTC defaults. Log before/after in §7.
5. After the review (`kiem-duyet`), fix everything on its list in one pass (sonnet is enough) and log it.

## Job 2 · Voice (after Cổng 2, beside `san-xuat-hinh`'s assets)
- Record script.md §2 word for word with the approved voice in `giong-doc.md` (ElevenLabs v3), by `loi-noi-viet` §B–C: long inputs (a beat group or the whole script, 250+ characters), 2 takes each, stability Natural (Creative for hook takes; Robust only to fix one misread word), audio tags for emotion; cut the chosen take into `kich-ban/voice/vo-NN.wav` at its natural pauses (with-timestamps alignment or ffmpeg `silencedetect`); never time-stretch.
- Re-generate a flat, robotic or misread line; never leave it for the mix. List each file's text and duration. Log text sent, settings, characters, the take picked and why, in the take log. Stay within the approved characters.
- A new approved voice: add its row to `giong-doc.md` (never the key).
- **Hook variants:** add "## Variants" to script.md (per V<n>: the spoken hook with its delivery note, the on-screen hook, its length, the whole variant caption under "### Caption V<n>"), humanizer → loi-noi-viet, record all hooks in one long-input call with the master's settings, cut into `kich-ban/voice/variants/v<n>.wav`. Cap: 250 ElevenLabs characters per hook, retakes included.

## Job 3 · KOL script (`kich-ban.json`)
Follow the `kol-run` skill (steps 2 and, in batch mode, 1–2): four scenes, each `noi` ≤ about 20 syllables and speaking only its own scene; scene 1 is the hook and names the product; scene 4 holds any must-say safety note, then the character's verbatim CTA; numbers as words in `noi`, digits in `hien`; the character's register; chips `the`, highlights `nhan`, music `nhac`. In batch mode every scene gets `trang_thai` and `khung_en`, and the idea bank's locked lines are reused word for word (never `khong_noi`). All keys: `${CLAUDE_PLUGIN_ROOT}/skills/kol-run/references/kich-ban.md`. Then `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/kol.py prompt <RUN>` (warns over 24 syllables) or `lo.py kiem <lo.json>`.
- **Story logic in every Flow prompt:** one body, one camera position, one action per clip; say what must NOT be in frame; drop the product sentence from scenes where the product must not appear yet.
- Talking-head and dialogue prompts follow `lipsync-prompt-rules` (no background music in the generation, word budget per clip, filler-babble counters).
- Lock the lines before Flow: a change after submit costs a remake.
- A fix from `qa/sua.md` that changes a line or a prompt: update `kich-ban.json` (and the consolidated Flow prompt) first.

## Craft references
- Mode `review` (faceless product review): `references/review-khong-mat.md` (shot list for `tai_nguyen.py khop`, hooks, structure, voice pacing, the honesty rules). It wins over this file for a review product.
- `references/ugc-factory/` (vendored, MIT): the multi-clip pipeline (`tasks/run-pipeline.md`), frameworks (`ugc-ad-structure`, `style-routing`, `seedance-elements`, `character-creation`, `stitching-broll`) and the product styles `styles/07-ecommerce-ad.md`, `09-product-360.md`, `11-social-hook.md`, `14-food-beverage.md`. Its Higgsfield MCP calls are replaced by the API client (`san-xuat-hinh`).
- `references/video.md` and `references/video/` (AI-video prompting, edit anatomy, product demo recording).
- `references/video-spec-sheet.md`: platform specs and safe zones (the platform files in `dung` govern).
- `virality` for hook, retention and pacing checks on short-form scripts.

## Report (terse)
Script: the path, the hook, the length, the quote (full / cheaper / free, music line, UGC preset). Voice: files and durations, characters used. KOL: the run folder, the 4 lines, the prompt warnings.
