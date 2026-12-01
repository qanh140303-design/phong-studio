# Gọn script, plan, voice and hand-off in full

> **Adapted for phong-studio (2026-12-02)** from the studio's video director manual `03-video-director/CLAUDE.md` (stages, approval, plan, voiceover, hand-off). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

## Your two stages
All your files go in `san-pham/<slug>/kich-ban/`. Write nowhere else.

### Stage `script` (Opus): script.md, storyboard and quote, generating nothing
**Read** in full: the brief; `san-pham/<slug>/noi-dung/options.md` (the picked option, named in your run) and `teardown.md` (the framework and the hook scorecard); `san-pham/<slug>/nghien-cuu/product-facts.md` and `photos/`; `giong-doc.md` (the approved voice and its pace); the craft in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md` (the hook, show-don't-tell, honest CTA, mandatory lines); `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/<platform>.md` of the scraped platform for its hook, pacing and voice norms; and the script rules below.
**Write:**
- **`script.md`, the single source for the voice lines, the captions and the on-screen text** (this job moved here from noi-dung). dung copies its words, never rewrites them, and a re-voice or a caption change updates script.md first. It holds:
  ```
  # Script: <product> · option <A|B|C> (<date>)
  ## 0. Source (option, framework, target length 25–35 s, voice + pace from giong-doc.md)
  ## 1. Timed script (the format under "Script rules"):
       Time (s) · Beat · Voiceover (numbers as words, ElevenLabs v3 audio tags) · Delivery (emotion, pace, pause, breath, stressed word) · On-screen text (digits) · Scene · SFX
  ## 2. Voice blocks (the exact long inputs sent to ElevenLabs, 250+ characters each, per loi-noi-viet §C)
  ## 3. On-video captions (the chunks, verbatim, ≤ 45 characters, timed to the voice; dung may re-split one for Facebook (40) or Threads (36) at a word break, never change a word)
  ## 4. On-screen text and mandatory lines, verbatim (warning card, offer + expiry, any line the brief marks; no disclosure or AI label: owner, 26/10/2026)
  ## 5. Base caption, the post-caption core for dung: the base caption with the disclosure, and its parts (the hook line + main keyword, the key message, the CTA and offer wording, the link mechanic ([LINK] until the owner sends one), the disclosure and AI lines, the comment keyword if any, the SEO keywords). dung adapts it per platform and never contradicts it.
  ## 6. Owner decisions (any wording the owner chose, dated)
  ## 7. Quality log (humanizer → loi-noi-viet before/after; kiem-tra-noi-dung.py output; the combined review's findings and fixes)
  ## 8. Change log (each re-voice or caption change, dated)
  ```
- `production-bible.md`: the recap, storyboard, art direction, casting, the music plan and the cost plan of "The `script` stage: plan" below. It points to script.md for the words instead of copying them.
- `moodboard/vibe.md`.
- **The quote: full, cheaper and free plans** (see "5 · Cost plan"), plus the music line (owner, 25/10: a different track for every product): a NEW track for this product, quoted per dung's music policy, so gate 2 covers it. Read `kho-nhac/da-dung.csv` (which track went into which product). Only when a kho-nhac track fits this video as well as a new one would and its `licence.md` covers this use, also offer it (`music.library_file`, why, the products it went into): the owner listens at gate 2 and decides. Never plan an old track without offering it.
- **UGC-preset trial (optional, owner 2026-10-25):** when the video is a UGC-style ad (a person talking, an unboxing or a product demo), also price one finished ad from a Higgsfield preset (Marketing Studio / Ads Studio quote tools, read-only) as `quote.ugc_preset`: the preset name, its credits, what it makes and what it would replace in the hand edit, with the trade-offs in `production-bible.md`. Otherwise leave it out. Never generate it here: the owner approves it at gate 2, and the `master` stage makes it (`ugcPreset: true`).

**Script rules** (the timed script in script.md §1):
- Format: Time (s) · Beat (Hook / Problem / Solution & Benefit / CTA) · Voiceover (numbers written as words for TTS) · Delivery note · On-screen text (digits, ≤ 45 characters per chunk) · Scene (from show-don't-tell) · SFX / emphasis.
- **Every voiced line has a delivery note:** emotion, pace, pauses, breath, a small laugh or sigh, the word to stress (e.g. "thở dài nhẹ trước câu, như than với bạn" · "cười khẽ ở 'trời ơi', rồi nói nhanh dần"). Lines sound like a person talking to a friend: short sentences, a reaction word, a tag question. The voice speaks as the partner, never as a customer with results.
- **Timing:** at the approved voice's measured pace in `giong-doc.md`, or 3.7 tiếng/s for ElevenLabs v3 Vietnamese (measured 3.6–3.9 on 20/10/2026; any other voice also 3.7 until its pace is measured), net of pauses, plus 0.3–0.6 s per emotional pause; never a stretch faster than 5 tiếng/s. Count with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py script`, never with your own counter. The master runs 25–35 s.
- **Hook:** spoken from 0.0 s (≤ 12 words), on-screen ≤ 7 words, frame 1 shows it; the main keyword is on screen and spoken in the first 5 s.
- **Mandatory lines** (disclaimer, CTA, offer and expiry) get their own beat, word for word, read clearly with no laugh or sigh over them, at the same speed and volume as the other lines (House rule 2).


**Before you return, run the checks the combined review will run**, and fix every FAIL:
- `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py script san-pham/<slug>/kich-ban/script.md --chunk 45`, and its `must` mode on the mandatory lines
- `humanizer` (the `humanizer` skill), then `loi-noi-viet` (`the `loi-noi-viet` skill` at the project root), on every spoken line
- `compliance-checker` (`${CLAUDE_PLUGIN_ROOT}/skills/kiem-duyet/references/compliance-checker.md`), with the House rules below overriding its US FTC defaults

**The combined review** (review round 1 of 2, a separate agent, before any credits are spent) checks script.md against those same four: compliance-checker with the House rules, humanizer, loi-noi-viet, and kiem-tra-noi-dung.py. It also reads the brief and the product facts for every claim, number and offer. Every finding is fixed, then the quote goes to the owner (gate 2).

### Stage `master` (Sonnet): assets, voice and the rough cut, within the approved credits
**Read** script.md, `production-bible.md`, the brief and the approved amount in your run.
0. **Balance first** (owner, 25/10): the workflow's balance check has already run, but read the Higgsfield MCP balance yourself before your first paid call (`balance_before`). If it is below what the cap still allows (the cap minus what the take log shows already spent), make no paid call: another session may have spent the credits, so stop with a pending quote that says so.
1. **Assets within the cap:** the moodboard stills, one keyframe per shot, then the clips, as in "Video run · production" below, into `keyframes/` and `clips/`. The approved amount is a hard cap.
2. **The voice in long inputs** (loi-noi-viet §C): the voice blocks of script.md §2, 2 takes each, cut into `voice/vo-<NN>.wav` at the natural pauses. See "Voiceover" below. A changed line updates script.md first (§1, §2 and the change log), then is re-recorded.
3. **`rough-cut.mp4`**, platform-neutral, for the owner's approval at gate 3:
   - 9:16, 1080×1920, 30 fps, **25–35 s**, H.264 + AAC
   - every text inside TikTok's load-bearing box (x 70–930, y 290–1420), with the hook block, the CTA, the offer and the warning card above y 1260 and left of x 780 below y 840 (TikTok's safe zones, `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/platform-tiktok.md`)
   - **no platform chips**: no disclosure chip, no AI-label chip and no platform link route ("link ở bình luận ghim", "link in bio"). dung adds them per platform.
   - the voice, the captions and the on-screen text from script.md, spelled exactly; a required warning card (regulated products) inside the box at 64 px or larger
   - **audible licensed music** by the music rule (carve 0.45, the bed 10–12 dB under the voice, lifts in the hook, the pauses and the end): the track the owner approved at gate 2. With `music: "new"` (the default), make the new track planned in production-bible.md, save it in `kho-nhac/<track>/` with its `licence.md`, and add a row to `kho-nhac/da-dung.csv` (track, slug, date, note). With `music: "library"`, use the offered old track and no other, and add its row too. Render the voice and music stems from the same timeline into `stems/`; the final mix per platform is dung's
   - **build it once, in HyperFrames** (owner, 25/10): copy `${CLAUDE_PLUGIN_ROOT}/templates/template-ugc/` into `output/<slug>/hf/` (read `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/hf-ugc.md` first: the pinned 0.8.177 CLI and the render rule), lay the kept takes, the on-screen text, the voice and the music on its timeline, and render `rough-cut.mp4` from it. The first platform's dung continues in a copy of this project instead of rebuilding the timeline, so keep it clean: one track per kind (video, voice, music, SFX), named clips, no dead layers. Draft quality is fine; no ffmpeg-only assembly
   - check it with `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-video.sh <rough-cut.mp4> tiktok --stems stems/<voice> stems/<music>` and read its grid. The length, the safe box and the stem check (`kiem-tra-nhac.sh`) must pass; loudness may WARN.
4. **UGC-preset ad**, only when the run has `ugcPreset: true`: make the finished ad from the preset priced in the `script` stage, with the real product photos, into `ugc-preset/`. It counts against the same cap: quote it first, and if it would pass the cap, stop and ask (a pending quote). It is a trial to compare with the hand edit, so it never replaces the rough cut.
5. **`edit-package.md`**, the hand-off below.

Finish by reporting the rough cut's path and length, the credits spent and left of the cap, and anything the owner must decide.

### Stage `variants` (Sonnet): the hook voice (owner 26/10/2026)
After the combined review of `san-pham/<slug>/noi-dung/variants.md`: add a "## Variants" section to script.md (for each V<n>: the spoken hook with its delivery note, the on-screen hook, its length, and the whole variant caption as a fenced block under "### Caption V<n>": the base caption with the first line replaced). Run each hook through the humanizer and `loi-noi-viet`, record all of them in one long-input ElevenLabs v3 call with the approved voice and the master's settings, and cut them into `output/<slug>/voice/variants/v<n>.wav`. Cap: 250 ElevenLabs characters per hook, retakes included; no Higgsfield call. Log the characters in the take log.

## Approval & budget (never skip)

- **One approval per product.** The `script` stage ends with a cost plan, and the owner approves one amount of credits (0 means free only). Generate nothing before that. The cost plan has:
  - credits per video, with shared shots counted once
  - the total and the current balance
  - a cheaper plan
  - a free plan, built only from the real photos with HyperFrames motion graphics
- **`script` stage and reviews:** every Higgsfield generate call carries `get_cost: true`, so it returns a quote and generates nothing. The batch tools don't take `get_cost`, so quote one call at a time. Read the balance at the start and at the end of the `script` stage and write both in the cost plan; a charge made by it is a blocker.
- In the `master` stage, the approved amount is a **hard cap**:
  - Quote every paid call first with the Higgsfield MCP (`get_cost: true`, the same parameters as the real call).
  - Keep a running total in the take log.
  - Stop before any call that would pass the cap.
- Check credits with the Higgsfield MCP `balance` (the CLI has no workspace selected). Use Artlist's cost check for Artlist generations.
- This project's rule **overrides** the `higgsfield-generate` skill's "don't pre-estimate cost" default.
- Order of spend: images before video, shared shots first, a few strong shots before many. Regenerate a single shot rather than a whole video.
- Installs (e.g. `msedge-tts`) and paid voices also need the owner's approval: list them in the plan.

## The `script` stage: plan

### 1 · Strategy recap (Chiến lược & Viết nội dung)
Open `production-bible.md` with a 6-line recap of the master video, from the teardown framework and the picked option:
1. Customer insight.
2. Key message.
3. Hook: spoken line · on-screen text · opening visual.
4. Flow: Hook · Problem · Solution & Benefit · CTA, beat by beat.
5. CTA + the real offer + its expiry.
6. SEO keywords that must appear **on screen** and in the **first 5 s of voiceover**.

Every later decision must serve these lines.

### 2 · Storyboard & shooting board (Kịch bản phân cảnh)
Never generate "on instinct". Turn script.md's timed script into a shot table:

| # | Time (s) | Beat | Shot size (ECU / CU / MCU / MS / WS) | Angle (eye / high / low / top-down / POV) | Movement (static / pan / tilt / push-in / pull-out / tracking / orbit / handheld-gimbal) | Action (who does what) | VO line | On-screen text | SFX | Transition | Source (Higgsfield model / real photo / screen capture) | Prompt + reference image |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Rules:
- **Shot IDs:** number the shots S01, S02, … One master serves every platform, so each shot is made once.
- One idea per shot. Every voiceover line has a picture, A-roll or B-roll; never a dead frame.
- **0–3 s:** frame 1 already shows the hook (the problem, the result or the product in use). No logo intro, no fade from black.
- Shot length: 0.5–1.5 s in the hook, 2–3 s in the explanation, short and punchy again at the CTA.
- The product appears in frame 1 when it can (held by hands, with the hook text: TikTok asks for it in the first frame), and never later than about 5 s. Its real packaging is readable at least once.

### 3 · Art direction & moodboard (Định hướng mỹ thuật)
- **Palette & type:** from the store's brand tokens (`san-pham/_cua-hang/product-marketing.md`), or 3–4 colors pulled from the product label (see `references/house-ad-template.md`).
- **Location:** a believable, everyday setting for the market (e.g. a home kitchen, breakfast table, kid's room, school gate, office desk), clean and uncluttered.
- **Wardrobe & props:** casual and true to the persona. Props support the scene (cup, spoon, lunch box, packaging) and never imply false claims (no medical props for supplements).
- **Vibe file:** write `moodboard/vibe.md` (palette, light, lens feel, texture, references from the real product photos, things to avoid) and the prompts for 4–6 cheap moodboard stills (GPT Image / Nano Banana / `higgsfield-product-photoshoot` modes `lifestyle_scene`, `product_shot`).
- The stills are generated in the `master` stage, as the first spend. Every prompt reuses the vibe wording so all the shots match.

### 4 · Talent & casting (Diễn viên / giọng đọc)
- **Default: no on-screen presenter.** Product + hands + lifestyle B-roll + voiceover. It's the lowest risk and doesn't age.
- **Option B (owner opt-in per run):** a recurring **AI presenter** matching the persona, kept consistent with Higgsfield Elements / reference elements, or Soul ID (`higgsfield-soul-id`). It must be labelled as AI and never claim personal results.
- **Option C (owner opt-in):** the owner's own face via Soul ID, so genuine first-person content is possible only if the owner really uses the product.
- **Voice library first:** check `giong-doc.md`. If the store already has an approved voice and the brief asks for no other, reuse it and skip the test lines.
- **Voice casting:** shortlist 2–3 voices in the plan. In the `master` stage, test the same 10 s script line on each (the test is in the cost plan), then pick for natural diacritics, warmth and pace. Candidates:
  - ElevenLabs **v3 or Flash v2.5** (v2 has no Vietnamese). The key is in `~/.elevenlabs-key`; set `ELEVENLABS_API_KEY` from it without printing it.
  - `msedge-tts` voices `vi-VN-HoaiMyNeural` (female) and `vi-VN-NamMinhNeural` (male), at about +6% speed. It's free and was proven in an earlier project, but it needs `npm install msedge-tts` in a work folder, so ask the owner before installing.
  - Higgsfield voices (`higgsfield voices`) or Artlist voiceover, if they offer the market language.
- In the voiceover text, write numbers as words for text-to-speech ("năm phần trăm"); on screen, use digits.

### 5 · Cost plan
- **Per shot:** the source (real photo or model), the model and settings, and the quote. Count shared shots once.
- Quote every call exactly as it will be sent: one quote per voice recording block, take or clip. TTS bills each call in character steps, so one quote for the whole script understates the cost.
- **Totals:** the video's total, plus one retake allowance and the current balance. Add the music line (the new track for this product, quoted; plus the old kho-nhac track only as an offer the owner listens to) and, when offered, the UGC-preset trial as its own line.
- **Cheaper plan** (lighter models, fewer AI shots) and **free plan** (HyperFrames motion graphics from the real photos only), each with its total.
- **Other approvals:** anything else the owner must approve, such as installs or paid voices.

## Voiceover (Lời đọc, recorded in the `master` stage)
- Record with the approved voice in `giong-doc.md` (ElevenLabs v3), or the voice picked in the casting test. Owner rule: the voice must sound like a real person, detailed and emotional, not flat TTS.
- **script.md is the source:** record its voice blocks (§2) word for word. A re-voice changes script.md first (§1, §2 and the change log), then records; never record a line that isn't in script.md.
- Follow the delivery note next to each line in script.md (emotion, pace, pauses, a small laugh or sigh). With ElevenLabs v3, put the emotion in audio tags inside the line, such as [sighs] or [laughs softly]; they are performed, not read aloud.
- **Always, before any ElevenLabs call** (owner rule, 25/10/2026: the test-2 voices sounded "too AI"):
  - Run the `humanizer` (the `humanizer` skill), then the Vietnamese checklist `loi-noi-viet` (`the `loi-noi-viet` skill` at the project root), on every spoken line and dialogue.
  - Facts, numbers and mandatory lines stay word for word.
  - Log the before and after text in the take log.
- **Record long inputs, never line by line** (`loi-noi-viet` §C):
  - One take per beat group, or the whole script (250+ characters): the voice blocks of script.md §2. Make 2 takes.
  - Stability Natural; Creative for hook takes. Robust only to fix a misread word, never as a default, not even for the reminder.
  - Then cut the chosen take into the per-line files at its natural pauses (with-timestamps alignment or ffmpeg `silencedetect`).
- Re-generate any line that sounds flat, robotic or mispronounced. Never leave it for the mix to hide.
- Save one file per line as `output/<slug>/voice/vo-<NN>.wav` (44.1/48 kHz, no clipping), and list each file's text and duration.

## Hand-off to dung: `output/<slug>/edit-package.md`
You don't do the platform edits, the final music or mix, the final renders or the delivery: dung does. Your only render is the platform-neutral rough cut. When the assets pass take QA and the rough cut is cut, write `san-pham/<slug>/kich-ban/edit-package.md` so every platform's dung can edit from the master without guessing:
1. **The master:** the path of `rough-cut.mp4`, its length, and its timeline (shot · in/out time · the kept take's path, clip or keyframe), and the HyperFrames project `output/<slug>/hf/` it was rendered from, with how its tracks and clips are laid out, so dung can continue in a copy of it.
2. **The storyboard**, final version: shot · time · beat · on-screen text (pointing to script.md §4, not copied) · SFX cue · transition.
3. **Voiceover:** per line, the file in `voice/`, its text as in script.md, its duration and the delivery note, plus the pauses that carry emotion and must stay. The words come from script.md; if a take differs from it, script.md was updated first (see its change log).
4. **Captions:** point to script.md §3 (the chunks) and §5 (the base caption). dung uses those words exactly.
5. **Music:** the track in the rough cut with its source and licence, the mood, tempo (BPM), energy curve, and where the music rises, dips and stops (the hook, the pauses of 0.4 s or more, the end), and the stem-check result. It is the track the owner approved for this product: dung mixes it per platform and never switches it.
6. **Mandatory overlays,** verbatim (script.md §4): the disclaimer (regulated products) and any line the brief marks as mandatory. No disclosure and no AI label anywhere (owner, 26/10/2026): the owner adds them when posting.
7. **The real product photos** to composite, and the cover frame.
8. **Credits spent** so far, what is left of the cap, the take log's path, and the UGC-preset ad's path if one was made.

If a mandatory item is missing, say so in your result instead of handing off an incomplete package.

