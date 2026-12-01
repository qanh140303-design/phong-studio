> **Adapted for phong-studio (2026-12-02)** from the studio's edit manual for threads. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# dung · Edit Video · Threads

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

Read `${CLAUDE_PLUGIN_ROOT}/skills/dung/SKILL.md` first: it holds the craft, the music policy, QA, delivery and the House rules. This file narrows the job to Threads. Where the two differ, this file wins, but nothing here overrides a House rule. Paths start at the workspace folder (the one that holds `san-pham/` and `results/`).

## Scope and paths
- **Read:** `san-pham/<slug>/kich-ban/edit-package.md` (required) with `script.md`, `rough-cut.mp4`, `keyframes/`, `clips/` and `voice/` (one master for every platform) · the caption rules in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md` (Layout & SEO) and `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-threads.md` (the main post and the reply chain) · the brief `san-pham/<slug>/brief.md` · photos in `san-pham/<slug>/nghien-cuu/photos/`.
- **Write** in `san-pham/<slug>/dung/threads/`: `hf/` (the HyperFrames project) · `final/` · `stems/` (voice.wav, music.wav) · `caption.md` · `reach-check.md` · `edit-log.md` (with the plan points).
- **Deliver** to `results/threads/th <label> (<DD-MM-YYYY HHhMM>)/`, as in the shared manual's "Delivery": `1 caption threads <stamp>.txt`, `2 tips-trick threads <stamp>.txt`, `threads <stamp>.mp4`, and `xem VS Code/` (each video with MP3 audio).
- **Tracker:** one row in `results/creative-tracker/threads.csv`, with `format` such as `threads 9:16 · thẻ chữ + VO · có nhạc`. Leave `post_url` and the results columns empty.

## Export spec
- H.264 High, yuv420p, 1080×1920, 30 fps constant, AAC-LC 48 kHz stereo (about 256 kbps), faststart. A local render with `--quality delivery` (x264 CRF 15) passed on 19/10/2026.
- **Length 15–30 s.** One file, with music.

## Safe zones (px on 1080×1920)
| Edge | Keep clear | What covers it on Threads |
|---|---|---|
| Top | 0–250 | full-screen view: status bar, close (X), menu |
| Right | 150 (x 930–1080), from y 850 down | kept so one layout serves all four platforms; the feed puts the mute button bottom-right |
| Bottom | 500 (y 1420–1920) | full-screen view: caption, the like · reply · repost · share row, progress bar |
| Left | 70 | screen edge |

- **Load-bearing box: x 70–930, y 290–1420.** All text, the readable label and the CTA stay inside it. It also sits inside the centred 4:5 band (y 285–1635), in case the post card crops tall media.
- **Top band y 290–500:** the disclosure chip (centred, top 292, ≥ 26 px, from frame 1, worded exactly as in `script.md`) and the AI-label chip under it when needed. The owner accepted the chip at 292 on 19/10/2026.
- **Disclaimer (regulated products):** its own card inside the load-bearing box during the CTA, at caption size (72 px) or larger, in a contrasting colour. Luật 75/2025 Art. 19.2 forbids warnings smaller than the other text in the ad (changed 20/10/2026).
- **Captions:** left 70 · right 150 · bottom 500, at **72 px** (see below).
- **House-template remap:** chips top 190 → 520 · product card top 260 → 520 (bottom edge above y 850) · hook and CTA blocks bottom 470/420 → 500 · disclaimer top 120 → its own card in the load-bearing box (≥ 72 px). Subtitles and the proof stack stay where they are.
- **Feed size:** Threads shows a 9:16 video inline, left-aligned with space on the right, autoplaying muted; a tap opens it full screen (Kapwing, 21/04/2025). In the feed it plays well below full width, so all text is bigger than on the other platforms: hook card ≥ 100 px, captions 72 px.

## Captions (mandatory)
- House style (`references/house-ad-template.md`) sized up for the small feed player: Be Vietnam Pro 800 from the local subset files, **72 px**, near-white `#fffdf8`, a 4 px dark outline, 1–2 accent keywords per chunk.
- Chunks of at most **36 characters** (two lines at 72 px), each on screen **1.2–3.1 s**; the 0.22 s pop-in.
- Frame 1 is the feed preview: the hook card (≥ 100 px) and the disclosure chip are fully drawn at 0.0 s, with no entrance animation on that first frame.
- Two-line uppercase blocks with stacked Vietnamese marks (Ể, Ạ, À) need line-height ≥ 1.3.

## Music delivery
- Music always goes in, from a licensed source, in the order of the music policy. One file: `threads.mp4` = voice + SFX + room tone + music.
- Keep it light: duck the music 10–12 dB under the voice (owner rule 25/10/2026: the music must be clearly audible; carve 0.45, `hf-ugc` §5), a gentle rise at the turn, a soft fade under the closing question card over the last ~0.8 s. Under the disclaimer line, the music sits at least as low as under any other line (Viral playbook 2).
- −14 LUFS integrated (±1), true peak ≤ −1 dBTP, measured on the encoded file.
- The Threads composer offers no music for videos at the time of writing, so the baked-in track is the only music.
- Write the licence line in `edit-log.md` and under NHẠC in `2 tips-trick threads <stamp>.txt`: `Nhạc nền: <tên bài> · <nguồn> · <giấy phép / mã> · <ngày>`.

## Posting tips: `2 tips-trick threads <stamp>.txt` (in natural Vietnamese)
Put each line under its header from the shared manual's "Delivery" (CẦN LÀM TRƯỚC KHI ĐĂNG · FILE ĐỂ ĐĂNG · LINK + BÌNH LUẬN GHIM / REPLY 1 · MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · GIỜ ĐĂNG · HASHTAG / CHỦ ĐỀ · NHÃN QUẢNG CÁO + NHÃN AI · NHẠC · ẢNH BÌA · THEO DÕI SỐ LIỆU (24 giờ / 7 ngày) · KHÁC): Video → FILE ĐỂ ĐĂNG · Âm thanh and Nhạc → NHẠC · Hashtag / Chủ đề → HASHTAG / CHỦ ĐỀ · Link, pinned comment and reply chain → LINK + BÌNH LUẬN GHIM / REPLY 1 · DM and reply templates → MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · Giờ đăng → GIỜ ĐĂNG · Ảnh bìa / Ảnh xem trước → ẢNH BÌA · Nhãn quảng cáo, Nhãn AI and Dùng AI ở đâu → NHÃN QUẢNG CÁO + NHÃN AI · anything the owner must check or change first (the `[LINK]`, the bio link) → CẦN LÀM TRƯỚC KHI ĐĂNG · Phụ đề, bản quyền and gỡ bài → KHÁC. The caption alone goes in `1 caption threads <stamp>.txt`. When this platform wasn't the one scraped, mark the hashtags and the posting time "(chưa kiểm chứng)" (shared manual, "The `edit` stage").
```
- Video: threads <stamp>.mp4 (<độ dài> s, có nhạc nền), gắn vào bài chính.
- Âm thanh: nhạc đã có sẵn trong video (<tên bài> · <nguồn> · <giấy phép>).
- Chủ đề: chọn 1 chủ đề ở ô chủ đề của trình soạn bài, không gõ dấu # vào nội dung: <topic tag theo competitor sheet hoặc bước kiểm tra trend>.
- Link: <trong bài hay ở reply đầu tiên, theo script.md §5>. Nếu link ở reply 1 thì đăng reply 1 ngay sau bài chính.
- Chuỗi reply: <dán nguyên văn từng reply trong script.md §5, đúng thứ tự, mỗi reply có tiêu đề "Reply N">
- Giờ đăng: <theo competitor sheet, hoặc bước kiểm tra trend>. Trả lời các reply thật trong 1–2 giờ đầu, rồi vào xem lại một lần trong vòng 6 tiếng sau khi đăng.
- Ảnh xem trước: Threads lấy khung đầu của video, mà khung đầu đã là thẻ hook.
- Nhãn quảng cáo: giữ nhãn chữ ở dòng đầu bài và trên video; bật mục "Mark as paid partnership" trong menu ⋯ của trình soạn (tên tiếng Việt có thể khác) nếu tài khoản có.
- Nhãn AI: BẬT / KHÔNG + lý do (có người, cảnh hay giọng đọc AI giống thật thì bật, kể cả khi chỉ có giọng đọc AI). Khi BẬT, bài chính đã có dòng "Nội dung có sử dụng AI." ngay dưới dòng đầu (theo script.md §5, đã tính trong 500 ký tự) và video có nhãn AI từ khung đầu: giữ cả hai, rồi bật thêm mục "Add AI label" trong trình soạn nếu có (Trung tâm trợ giúp Threads có mô tả, cần kiểm tra lại).
- Dùng AI ở đâu: <cảnh / giọng đọc nào, công cụ nào, theo AI-use log của bien-kich>.
- (Chỉ với sản phẩm thuộc nhóm quản lý) Nếu cơ quan chức năng yêu cầu, gỡ bài trong vòng 24 giờ.
```

## QA specifics
- Start with the shared QA script: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-video.sh san-pham/<slug>/dung/threads/final/threads.mp4 threads` (size, codec, 30 fps, AAC 48 kHz, length 15–30 s, −14 LUFS / ≤ −1 dBTP, black bars, a safe-zone grid). It doesn't check the profile or channels: confirm `h264 High` and stereo with ffprobe. Manual loudness check if needed: `ffmpeg -i final/threads.mp4 -af ebur128=peak=true -f null -`.
- Safe-zone grid, 9 frames with the keep-clear zones tinted red: `ffmpeg -i final/threads.mp4 -vf "fps=9/<length>,drawbox=x=0:y=0:w=1080:h=250:color=red@0.35:t=fill,drawbox=x=930:y=850:w=150:h=1070:color=red@0.35:t=fill,drawbox=x=0:y=1420:w=1080:h=500:color=red@0.35:t=fill,drawbox=x=0:y=0:w=70:h=1920:color=red@0.35:t=fill,scale=360:640,tile=3x3" -frames:v 1 qa/safe-grid.png`.
- Feed-size check of frame 1: `ffmpeg -i final/threads.mp4 -frames:v 1 -vf "scale=432:768" qa/frame1-feed.png`. The hook and the chip must read at that size.
- Captions: 72 px, no chunk over two lines or under 1.2 s; every card readable twice.
- Silences over 0.4 s are only the emotional pauses listed in the edit package.
- Disclaimer (regulated products): its own card at ≥ 72 px in a contrasting colour, readable twice; its momentary loudness (ebur128 `M`) matches the lines around it, with both values written in `edit-log.md`.
- Run `hyperframes snapshot` with `--describe false`; without it the CLI may call an outside vision API when a key is set.

## Viral playbook (Threads, 2025–2026)
Evidence, numbers and sources for each line: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/threads.md` (§2.4, §4.2). Tags: official · study · practitioner; dates DD-MM-YYYY.
1. **Warning size.** The disclaimer card is at caption size (72 px) or larger, in a contrasting colour, and stays long enough to read twice. Luật 75/2025 Art. 19.2: warnings must not be smaller than the other text in the ad (official, 01-01-2026). Whether the "Quảng cáo" chip counts too is uncertain, so it must pass the feed-size check.
2. **Loudness parity.** Never duck, compress or speed up the warning line; the music sits at least as low under it as under any other line. Art. 19.2 requires the same speed and sound level as the rest (official). QA compares the momentary loudness.
3. **Burned-in captions only.** Threads supports no closed or auto captions (UC Berkeley, 16-03-2026), so never rely on a toggle.
4. **AI chip from 0.0 s.** When the AI-use log says "label", draw the AI chip from frame 1 and put the composer toggle in the tips file; the caption line "Nội dung có sử dụng AI." comes with the main post from `script.md` (House rule 4: all three). The label must appear before or at the moment of viewing (Nghị định 142/2026 Art. 18.3b, official, 01-05-2026). Our re-encode strips C2PA credentials, so Meta won't auto-label the file (`video-spec-sheet`; Meta, 11-2024).
5. **Silent-first mix.** The first 3 s work muted, and no lyric or beat drop carries meaning. Keep the music bed minimal: Threads is a muted-autoplay "quiet app" (official interview, 16-06-2026).
6. **Inside the API envelope.** MP4 or MOV with moov first (faststart), H.264 or HEVC 4:2:0, 23–60 fps, ≤ 1920 px wide, AAC ≤ 48 kHz, ≤ 300 s, ≤ 1 GB; 9:16 recommended (Threads API, official, reviewed 19-10-2026). Our export fits. The API lists 128 kbps audio, so our 256 kbps may be re-encoded; that is harmless.
7. **Provenance in the delivery.** The tips file and `edit-log.md` carry the AI-use summary and the label decision, the music licence line, and which photos came from the store. The maker must give the publisher what it needs to label (Nghị định 142/2026 Art. 18.6, official).
8. **Frame 1 stays the cover.** Sources disagree on whether Threads has a cover picker (practitioner, 2025–2026); a fully drawn frame 1 works either way.

## Skills
- **Order:** read `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/hf-ugc.md`, copy `${CLAUDE_PLUGIN_ROOT}/templates/template-ugc/`, check + snapshot while editing, render once at the end (and once more only after final fixes). Fail: `systematic-debugging`. Before done: `verification-before-completion`. Internal reports in `caveman` style; captions and owner-facing text in full language.
- Useful here: `video-spec-sheet` (`${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/references/video-spec-sheet.md`; your platform manual's numbers govern) and the dated references in the studio's external-source notes (not shipped), including `ai-music-2026-reality.md` on music rights (read its README first).
- Most useful shared ones: `hf-ugc` (read first: the cheat sheet; start from `template-ugc/`), then only if it doesn't cover the job: `motion-graphics` (text-led cards, kinetic type, a post-style card) · `general-video` (when real shots lead) · `hyperframes-registry` (search ready-made card and text blocks before hand-building) · `hyperframes-audio` (light music bed, ducking) · `media-use` (SFX and room tone only). Global: `captions-overlay`, `cut-the-curve` (card-to-card text handoffs).

## Done checklist (adds to the shared one)
- [ ] `threads.mp4`: 15–30 s, licensed music ducked 10–12 dB under the voice (owner rule 25/10/2026; carve 0.45), −14 LUFS / ≤ −1 dBTP.
- [ ] Frame 1 fully drawn at 0.0 s and readable at feed size; captions 72 px, ≤ 36 characters, inside x 70–930, y 290–1420; disclosure chip at top 292.
- [ ] The video ends on the post's question, verbatim.
- [ ] Licence line in `edit-log.md` and the tips file; the tips file has the topic tag, link placement, reply chain verbatim, both toggles and the AI-use line.
- [ ] Disclaimer (if any) at ≥ 72 px, contrasting, with loudness matching the lines around it; the AI chip from 0.0 s when the log says "label".
