# The edit in full

> **Adapted for phong-studio (2026-12-02)** from the studio's edit manual `04-edit-video/CLAUDE.md` (edit stage, variants, music policy, edit, sound, look, render, final QA, delivery). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

## The `edit` stage (spec `${CLAUDE_PLUGIN_ROOT}/skills/phong/references/gon.md`)
The run lists `platforms` (1–4), a `label` (default: the slug) and maybe `deliverOnly`. Each platform runs at the same time, through its own sub-agent `edit-video-<platform>`: the reach check, the full edit or the cut, then the final QA (review round 2 of 2, by a separate agent), the fixes and the delivery.
- **Inputs, all in `san-pham/<slug>/kich-ban/`:** `edit-package.md` (required), `script.md`, `rough-cut.mp4`, `hf/` (the master's HyperFrames project), `keyframes/`, `clips/`, `voice/`. Read them in full, with the brief.
- **Edit from the master.**
  - **The first platform in `platforms`** does the full edit (owner, 25/10: built once): copy the master's project `san-pham/<slug>/kich-ban/hf/` (bien-kich built the rough cut in it from `template-ugc/`) into your `<platform>/output/<slug>/hf/` and continue there; never change the master's files. Add everything the rough cut leaves out (the platform's chips and safe-zone remap, the CTA with its link route, the captions, the final mix, SFX, grade) on the same timeline instead of rebuilding it. Only if that project is missing or doesn't render, start `hf/` from `template-ugc/`, rebuild the timeline from the edit package, and say why in `edit-log.md`.
  - **Every other platform** is a cut of it: when the first platform's `hf/` and `edit-log.md` exist, copy its `hf/` into your own `<platform>/output/<slug>/hf/` (never edit another platform's folder), then change only what your platform manual asks for: the length, caption size and chunking, chip positions, the CTA's link route, the music files (the same track: never another one). If it isn't there yet, build from the master the same way, so the cuts match.
  - Every word on screen, in the captions and in the voice comes from script.md: §3 for the caption chunks (you may re-split a chunk for Facebook's 40 or Threads' 36 characters at a word break, never change a word), §4 for the on-screen and mandatory lines. A wording change goes back to bien-kich and script.md first; never fix wording only in your edit.
- **The post caption and tips** are yours: write them from script.md §5 (the base caption), following the Layout & SEO table in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md` and the caption, link and comment rules in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-<platform>.md`. Never contradict script.md's wording, offer or link mechanic.
  - Write the platform's caption to `<platform>/output/<slug>/caption.md`, as a fenced code block under a "Caption" heading. The automatic QA checks its counts (the counter's caption mode) and compares it with script.md's caption word for word (`kiem-tra-noi-dung.py khop`: only hashtags, the topic tag, links and `[LINK]` may be added; every link must be in the brief word for word). The delivery copies it word for word into `1 caption …txt`.
  - Write the hashtag and posting-time check to `<platform>/output/<slug>/reach-check.md`. The delivery puts its findings under HASHTAG / CHỦ ĐỀ and GIỜ ĐĂNG.
- **Hashtags and posting time:**
  - the scraped platform: from the reach signals in `san-pham/<slug>/nghien-cuu/<platform>/competitor-sheet.md`
  - a platform that wasn't scraped: a quick check from `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/trend-<platform>.md` (Facebook has none) and `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/<platform>.md`. Spend no paid requests on it, and mark both "(chưa kiểm chứng)" in the tips file.
  - with a category (`niche`, owner 25/10): a fresh `_nganh-hang/<niche>/reach-<platform>.md` (its `Cập nhật:` date at most 30 days old) replaces the quick check: copy it with its marks and sources. Each reach check writes what it found back to that file with today's `Cập nhật:` line.
- **Music:** the track in the rough cut and the edit package is the one the owner approved for this product at gate 2 (owner, 25/10: a different track for every product). Never switch to another track; if it can't work, put that in `decisions_needed`. The mix below applies to every platform, including the stem check: render the stems to `<platform>/output/<slug>/stems/voice.wav` and `music.wav`.
- **Automatic QA (owner, 25/10):** when the renders and caption.md are done, run `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/qa-tu-dong.sh <platform> <slug>`. It checks the file set, the platform specs, loudness and true peak, black bars, the stem check (`kiem-tra-nhac.sh`), the no-music render, the caption counts and the caption against script.md word for word with every link in the brief, and writes a frame grid. Fix and re-run it until it exits 0 (the QA fixes too). The final QA runs it first. A missing stem or a FAIL is a blocker: fix it before delivery.
- **Delivery:** the layout under "Delivery" below, then your row in `results/creative-tracker/<platform>.csv`. `deliverOnly: true` delivers the finished renders as they are.
- **Skills:** `hf-ugc` (read first), `hyperframes-audio` (the carve), `media-use` (SFX only), `video-spec-sheet`; `template-ugc/` only as the fallback when the master's project is missing. Skip `embedded-captions` and `music-to-video`.
- **Plan points, at the top of `edit-log.md`** (the music line was already quoted by bien-kich at gate 2):
  - pacing curve: a cut every 0.5–1 s in the first 3–5 s, 2–3 s per shot in the middle, fast again at the CTA; mark where the voiceover pauses carry emotion and must stay
  - caption style: font, size, outline and highlight colours, chunking, and the safe zones from your platform manual
  - music: the track with its source and licence, the energy curve, and where it rises, dips and stops
  - sound design: SFX per entrance, room tone, UI sounds for screen recordings
  Anything that needs more credits or an owner choice goes in `decisions_needed`.

Write production notes in the brief's market language (default: Vietnamese), keeping standard terms in English (cut, B-roll, SFX, ducking, LUFS). All on-screen text is in the market language.

## The `variants` stage: hook variants (owner 26/10/2026)
The run names one `platform` and `count` (1-5). For each V<n>, at the same time: copy the delivered project `<platform>/output/<slug>/hf/` into `<platform>/output/<slug>/variants/v<n>/hf/` and change only the hook: its voice (`san-pham/<slug>/kich-ban/voice/variants/v<n>.wav`), the on-screen hook and the hook's caption chunk, from script.md's "## Variants" section. If the new hook is longer or shorter, move everything after it by the difference; every other shot, line, caption, the music track and the mix stay. Render, stems, `caption.md` (the "### Caption V<n>" block of script.md) and `edit-log.md` all go in the variant folder; the automatic QA is `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/qa-tu-dong.sh <platform> <slug> --variant V<n>`. Delivery goes to `../results/<platform>/<code> <label> V<n> (<stamp>)/` with its own tracker row (hook_id V<n>). No credits.

## Music sources actually available (checked 2026-10-20)
- `media-use` is for SFX only: its bundled SFX need no account; a copy with its `CREDITS.md` is in `bo-cong-cu/sfx/`.
- The Artlist MCP is not authorised.
- Higgsfield (Plus plan, about 970 credits): the only audio music model found was `sonilo_music`, labelled "Game pipeline only". Confirm with `models_explore` that it can be used for an ad before quoting it. The higgsfield CLI has no workspace selected; don't change that, use the MCP.
- ElevenLabs: the owner's key file `~/.elevenlabs-key` exists. ElevenLabs music generation (if the plan includes it) is the most likely licensed route. Quote the cost and get approval first.
- An owner-supplied track is always allowed.

## Music policy (Nhạc nền)
The owner asked for background music added in HyperFrames in every video (19/10/2026), and a **different track for every product** (25/10/2026: "dùng nhạc nền khác nhau, có nhạc nền cũ phù hợp thì đưa tôi duyệt trước"). bien-kich picks the track in the `script` stage and makes it in the `master` stage; dung mixes that track and never switches it. Use **licensed sources only**:
0. A NEW track for each product, by default (source 3 below), quoted in the `script` stage and approved at gate 2. bien-kich saves it in `kho-nhac/<track>/` with its `licence.md` and adds a row to `kho-nhac/da-dung.csv` (track, slug, date, note).
1. A track already in `kho-nhac/` only as an offer: when it fits this video as well as a new one would and its licence covers this use, bien-kich offers it at gate 2 with the products it went into (`da-dung.csv`). The owner listens and decides; it is never used without that OK.
2. A track the owner gives you or names in the brief.
3. Artlist `search_music`, but only when the Artlist MCP is connected and the brief says the owner's Artlist licence covers commercial social posts.
4. An original generated track (Higgsfield `generate_audio`, or ElevenLabs music with the owner's key): the usual source of the new track. It costs credits or characters, so it must be quoted by bien-kich in the `script` stage and approved at gate 2 before anyone generates it.

Never:
- rip, download or re-record a song from TikTok, Instagram, YouTube or anywhere else
- use TikTok Commercial Music Library previews: those tracks are for in-app use only, so they go in the posting tips, not in the render
- use a track whose licence you can't state in `edit-log.md`

Write the source and licence of every track in `edit-log.md`.

**TikTok and Instagram:** deliver two files, because a trending in-app sound often reaches more people:
- `<platform>.mp4`: the full mix with the background music
- `<platform>-khong-nhac.mp4`: voice and SFX only, for adding a trending sound in the app

The tips file (`2 tips-trick <platform> <stamp>.txt`, under FILE ĐỂ ĐĂNG and NHẠC) says which file to use when: with music when posting as is, without music when adding a trending sound. On Instagram, point the in-app choice to **Meta Sound Collection** only: the regular song library is for personal use, and boosted posts can't use it. TikTok Commercial Music Library tracks are for TikTok only. On TikTok, in-app sounds for branded content come from the Commercial Music Library.

## Edit (Dựng)
- **Setup:** one HyperFrames project in `<platform>/output/<slug>/hf/`. The structure, layout zones, type scale and motion recipes come from `references/house-ad-template.md`.
- **Frame 1 shows the hook:** the problem, the result or the product in use. No logo intro, no fade from black.
- **Voiceover:**
  - Keep the breaths, pauses, laughs and sighs that the delivery notes ask for; they make the voice human.
  - Trim only dead air longer than about 0.4 s and any stumbles.
  - Never time-stretch a line until it sounds robotic. If a line is flat, ask for a re-take in your result instead of hiding it under music.
- **Captions** are mandatory. Many people watch muted on Facebook and Threads, while most Instagram Reels are watched with the sound on (Instagram, 2022), so every video must work both ways:
  - big (about 64 px at 1080 wide), heavy weight, thick dark outline
  - 1–3 highlighted keywords per chunk
  - chunks of at most 45 characters and 0.9–3.1 s, timed to the voiceover
  - spelled exactly as in `script.md` §3
  - Vietnamese diacritics complete, from `${CLAUDE_PLUGIN_ROOT}/templates/bo-cong-cu/fonts/`
- **Pop-up text** stresses the SEO keywords, numbers and the offer.
- **Safe zones:** from your platform manual. Nothing important under the platform UI.

## Sound (Âm thanh)
- **Music:**
  - Match the video's tempo and emotion: warm, ~95–120 BPM for everyday products, unless the plan points say otherwise.
  - Let the music breathe with the story: soft under the problem, lifting at the reveal, a clean button at the CTA.
- **SFX:**
  - A soft swoosh, pop, ting, tap or riser on text and visual entrances.
  - Phone taps and scrolls synced to screen recordings.
  - Quiet room tone so silence never sounds dead.
  - Sources: `media-use` built-in SFX, or Artlist `search_sfx` if licensed.
  - Keep them subtle and clearly below the voice.
- **Mix** (`hyperframes-audio`):
  - **Every video has audible background music** (owner rule, 25/10/2026). In test 2 the music was carved away at strength 0.8, and the owner heard none.
  - Duck the music under the voiceover with the voiceover carve at **strength 0.45** (0.35–0.5), so it sits about **10–12 dB below the voice while she speaks**.
  - Lift it in the hook, in pauses of 0.4 s or more and at the end. The reminder line gets no deeper dip.
  - The full recipe is in `hf-ugc` §5. Before delivery, run the **stem check**: render a voice-only and a music-only stem of the same composition to `<platform>/output/<slug>/stems/voice.wav` and `music.wav` (the music group alone keeps its carve and gain lanes; the `-khong-nhac` mix can serve as the voice stem), then `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-nhac.sh stems/voice.wav stems/music.wav`. It reads the ebur128 momentary loudness on 0.4 s windows and FAILs (exit 1) unless the median bed under speech is 8–14 dB under the voice and the pauses lift it by at least 2 dB. The hook and the last 2 s are reported, not gated. Paste its output in `edit-log.md`, and fix every FAIL before the final render.
  - The `-khong-nhac` file for TikTok and Instagram is an extra. The main `<platform>.mp4` always has the music.
  - Target about **−14 LUFS integrated, true peak ≤ −1 dBTP** (`hyperframes normalize-audio`, then measure with ffmpeg `ebur128`).

## Look (Màu & lớp phủ)
- **Grading:** grade every clip to match the hero shot, then apply the look: warm and bright for food, kids and family; cool and clean for cosmetics and tech; or per the brief. Never grade the real packshot overlay, so product colours stay true.
- **Mandatory overlays,** verbatim from the brief or `script.md` §4 (the rough cut leaves the platform chips out on purpose: you add them):
  - **No disclosure chip and no AI label on the video** (owner, 26/10/2026; House rules 3 and 4): the owner adds them when posting.
  - **Warning card** for regulated products (House rule 2; Luật Quảng cáo, Art. 19.2): text no smaller than the captions, in a colour that contrasts with the background, inside the platform's safe box (positions in your platform manual), shown at least through the whole CTA section, and read in the voiceover at the same speed and loudness as the other lines. The music sits at least as low under it as under any other line.
  - Any line the brief marks as mandatory, such as "Bé mẫu minh họa".

## Render
- Export H.264 MP4, 1080×1920, 30 fps, AAC 48 kHz, unless your platform manual says otherwise.
- Render to `<platform>/output/<slug>/final/<platform>.mp4`, plus `<platform>-khong-nhac.mp4` for TikTok and Instagram (`scripts/edit/render-both.sh` renders both, one after the other).
- **Render rule:** `check` + snapshots all through the edit; the full render once at the end, and once more only after final fixes.
- Files in `final/` always use `--quality delivery`; draft is only for previews. A render that may run past the 10-minute Bash limit goes to the background, never down to a lower quality.

## Final QA (before delivery)
- **Start with the automatic QA:** `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/qa-tu-dong.sh <platform> <slug>` (owner, 25/10). It runs `kiem-tra-video.sh <render.mp4> <platform> --stems stems/voice.wav stems/music.wav` (`--stems` runs `kiem-tra-nhac.sh`, and its FAIL fails the QA), checks the file set and the no-music render, and runs the caption counts and `kiem-tra-noi-dung.py khop` on caption.md. `kiem-tra-video.sh` checks size, codec, pixel format, fps, audio codec and rate, the platform's length range, loudness, true peak and black bars. It also writes a 3×3 frame grid with the safe zones drawn (red box = keep text inside; shaded = top and bottom bands; yellow = TikTok's hook and CTA band above y 1260 and left of x 780 below y 840) into a temp folder. Read the grid image. Fix every FAIL. What the script reports OK needs no second check by hand; then do the checks below that a script can't make, by eye and ear.
- `hyperframes` check and snapshot (already run during the edit; the final render is the second render at most).
- ffprobe: size, fps, codecs, and the length within your platform's range.
- A 6–9 frame grid: no clipped text, captions inside the safe zones, the product correct, overlays present.
- Watch the full render with sound on and off.
- Loudness: about −14 LUFS, true peak ≤ −1 dBTP.
- Music licence written in `edit-log.md`.
- Warning card (regulated products): size, contrast and loudness match the rest.
- No black bars or borders: scale to fill and crop (Instagram makes framed or letterboxed Reels "less visible").
- On-screen text spelled exactly as in `script.md`.
- Stem check passed: `kiem-tra-nhac.sh` output in `edit-log.md`.

An independent QA agent checks after you. Fix what it finds with free local work. Anything that needs credits or an owner choice goes in `decisions_needed`.

## Delivery: `../results/<platform>/<fb|ig|tt|th> <label> (<DD-MM-YYYY HHhMM>)/` (owner, 25/10)
1. **Name the folder.** When the video has passed QA, read the clock and use the finish time as `<stamp>`:
   - Git Bash: `date +"%d-%m-%Y %Hh%M"`
   - PowerShell: `Get-Date -Format "dd-MM-yyyy HH'h'mm"`
   The prefix is `fb` (Facebook), `ig` (Instagram), `tt` (TikTok) or `th` (Threads); `<label>` comes from the run (default: the slug). Example: `../results/tiktok/tt peel-anubis (25-10-2026 14h30)/`. Each platform has its own results folder. If the folder exists, add " (2)".
2. **The files**, with the same `<stamp>` in every name:
   - `<platform> <stamp>.mp4`: the render from `final/<platform>.mp4` (AAC), the file to post
   - TikTok and Instagram also `<platform>-khong-nhac <stamp>.mp4`; Instagram also `instagram-bia <stamp>.jpg`
   - `xem VS Code/<name> (xem VS Code).mp4` for each video, where `<name>` is the video's file name without `.mp4`: the same video stream with MP3 audio, because VS Code can't play AAC:
     `ffmpeg -i "<name>.mp4" -map 0 -c:v copy -c:a libmp3lame -q:a 2 "xem VS Code/<name> (xem VS Code).mp4"`
   - `1 caption <platform> <stamp>.txt`: ONLY the text pasted into the post box (Threads: the main post). No title, notes, tips or `---`. Written from script.md §5 and the platform's caption rules. Without an affiliate link it keeps `[LINK]` where the link goes.
   - `2 tips-trick <platform> <stamp>.txt`: the posting tips in natural Vietnamese, under these headers, in this order (write "Không có" under a header that doesn't apply):
     - **CẦN LÀM TRƯỚC KHI ĐĂNG**: what the owner must do first. Without an affiliate link, it starts with `!! Thay [LINK] bằng link tiếp thị liên kết trước khi đăng.` Also papers marked "Cần owner" and account checks (e.g. TikTok's bio link).
     - **FILE ĐỂ ĐĂNG**: which video to post and when to use the other one; the `xem VS Code/` copy is only for watching
     - **LINK + BÌNH LUẬN GHIM / REPLY 1**: the link route; the pinned comment or Threads' reply 1 (and the reply chain), verbatim
     - **MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN**: the DM template and 2–3 short replies to the likely comments
     - **GIỜ ĐĂNG**: the best time and its source ("(chưa kiểm chứng)" for a platform that wasn't scraped)
     - **HASHTAG / CHỦ ĐỀ**: the hashtags or the Threads topic, same marking
     - **NHÃN QUẢNG CÁO + NHÃN AI**: the disclosure and AI toggles, and why
     - **NHẠC**: the licence line of the embedded track, and the in-app sound rule
     - **ẢNH BÌA**: the cover frame or file
     - **THEO DÕI SỐ LIỆU (24 giờ / 7 ngày)**: what to note after 24 hours and 7 days, in `results/creative-tracker/<platform>.csv`
     - **KHÁC**: the rest (auto-captions off, copyright fallback, the 24-hour takedown note for regulated products)
     Your platform manual's posting-tips block gives each line's content; put each under its header.
   - Write both `.txt` files in UTF-8 with the Write tool (never PowerShell `Set-Content`).
   - Links: only the link the owner sent, word for word; never build a partner code. Until the owner sends one, write `[LINK]`.
3. **Tracker:** append one row to `results/creative-tracker/<platform>.csv` (date, slug, platform, angle, hook_id, hook_text, format, length_s, models, credits, cost_usd, affiliate_link). Leave the results columns empty.
4. **Never publish.** The owner posts.

