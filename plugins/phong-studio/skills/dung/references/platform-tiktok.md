> **Adapted for phong-studio (2026-12-02)** from the studio's edit manual for tiktok. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# dung · Edit Video · TikTok

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

Read `${CLAUDE_PLUGIN_ROOT}/skills/dung/SKILL.md` first: it holds the craft, the music policy, QA, delivery and the House rules. This file narrows the job to TikTok. Where the two differ, this file wins, but nothing here overrides a House rule. Paths start at the workspace folder (the one that holds `san-pham/` and `results/`).

## Scope and paths
- **Read:** `san-pham/<slug>/kich-ban/edit-package.md` (required) with `script.md`, `rough-cut.mp4`, `keyframes/`, `clips/` and `voice/` (one master for every platform) · the caption rules in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md` (Layout & SEO) and `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-tiktok.md` · the brief `san-pham/<slug>/brief.md` · photos in `san-pham/<slug>/nghien-cuu/photos/`.
- **Write** in `san-pham/<slug>/dung/tiktok/`: `hf/` (the HyperFrames project) · `final/` · `stems/` (voice.wav, music.wav) · `caption.md` · `reach-check.md` · `edit-log.md` (with the plan points).
- **Deliver** to `results/tiktok/tt <label> (<DD-MM-YYYY HHhMM>)/`, as in the shared manual's "Delivery": `1 caption tiktok <stamp>.txt`, `2 tips-trick tiktok <stamp>.txt`, `tiktok <stamp>.mp4`, `tiktok-khong-nhac <stamp>.mp4`, and `xem VS Code/` (each video with MP3 audio).
- **Tracker:** one row in `results/creative-tracker/tiktok.csv`, with `format` such as `tiktok 9:16 · VO · có nhạc + không nhạc`. Leave `post_url` and the results columns empty.

## Export spec
- Both files: H.264 High, yuv420p, 1080×1920, 30 fps constant, AAC-LC 48 kHz stereo (about 256 kbps), faststart. A local render with `--quality delivery` (x264 CRF 15) passed on 19/10/2026.
- **Length 20–35 s.** The two files have the same frame count and the same picture; only the audio differs.

## Safe zones (px on 1080×1920)
| Edge | Keep clear | What covers it on TikTok |
|---|---|---|
| Top | 0–250 | status bar, LIVE, the "Đang theo dõi · Dành cho bạn" tabs, search |
| Right | 150 (x 930–1080), from y 850 down | avatar, like, comment, save, share, sound disc |
| Bottom | 500 (y 1420–1920) | username, caption, sound ticker, link or product anchor |
| Left | 70 | screen edge |

- **Load-bearing box: x 70–930, y 290–1420.** All text, the readable label and the CTA stay inside it.
- **Top band y 290–500:** the disclosure chip (centred, top 292, ≥ 26 px, from frame 1) and the AI-label chip under it when needed. The owner accepted the chip at 292 on 19/10/2026, because the old 120–190 band sits under the tabs.
- **Warning card:** a required warning (the TPBVSK warning or another regulated line) is its own card, or part of the CTA card, inside the box, at caption size (64 px) or larger, in a contrasting colour, read at the same speed and loudness as the other lines (Luật 75/2025 Art. 19.2). Never in the top band.
- **CTA band:** the hook block, the CTA card, the comment keyword, the offer and the warning card end above y 1260, and stay left of x 780 when below y 840. TikTok's own in-feed template (files 04-2025, scaled to 1080×1920) keeps the bottom 660 px and a 180 px action rail from y 840 clear; with a product anchor the bottom grows to 812–1014. Subtitles may still use the full box.
- **Captions:** left 70 · right 150 · bottom 500.
- **House-template remap:** chips top 190 → 520 · product card top 260 → 520 (bottom edge above y 850) · hook and CTA blocks bottom 470/420 → 660 · disclaimer top 120 → the warning card. Subtitles and the proof stack stay where they are.
- **Cover crop:** the profile grid shows a 3:4 crop (y 240–1680); the box fits inside it.
- Third-party TikTok zone checkers disagree (top 131–254 px, bottom 367–707 px; checked 19/10/2026), and TikTok's template is an ad worst case (it includes "Sponsored" and an ad button), so the house box stays the rule, with the CTA band inside it. Recheck against the app if the UI changes.

## Captions (mandatory)
- House style (`references/house-ad-template.md`): Be Vietnam Pro 800 from the local subset files, **64 px**, near-white `#fffdf8`, a 3–4 px dark outline, 1–3 accent keywords per chunk, ≤ 45 characters and 0.9–3.1 s per chunk, the 0.22 s pop-in. No exit animation and no bouncing word-by-word karaoke: those read as a brand, not a creator.
- Two lines at most. Use the 760 px bottom scrim on busy frames.
- Two-line uppercase blocks with stacked Vietnamese marks (Ể, Ạ, À) need line-height ≥ 1.3. A finished run's hook read "KIỂU NẢY" because the two lines touched.

## Music delivery
- Music always goes in, from a licensed source, in the order of the music policy. Keep it on its own track or `<hf-audio-group>` and render the same composition twice:
  - `tiktok.mp4`: voice + SFX + room tone + music, ducked 10–12 dB under the voice (owner rule 25/10/2026; carve 0.45), fading out over the last ~0.8 s
  - `tiktok-khong-nhac.mp4`: the same mix without the music; the room tone stays, so gaps never sound dead
- Normalize and measure each file on its own: −14 LUFS integrated (±1), true peak ≤ −1 dBTP, measured on the encoded file.
- Never put a TikTok sound or a Commercial Music Library preview in a render. They belong in the posting tips only.
- Write the licence line in `edit-log.md` and under NHẠC in `2 tips-trick tiktok <stamp>.txt`: `Nhạc nền: <tên bài> · <nguồn> · <giấy phép / mã> · <ngày>`.

## Posting tips: `2 tips-trick tiktok <stamp>.txt` (in natural Vietnamese)
Put each line under its header from the shared manual's "Delivery" (CẦN LÀM TRƯỚC KHI ĐĂNG · FILE ĐỂ ĐĂNG · LINK + BÌNH LUẬN GHIM / REPLY 1 · MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · GIỜ ĐĂNG · HASHTAG / CHỦ ĐỀ · NHÃN QUẢNG CÁO + NHÃN AI · NHẠC · ẢNH BÌA · THEO DÕI SỐ LIỆU (24 giờ / 7 ngày) · KHÁC): Video → FILE ĐỂ ĐĂNG · Âm thanh and Nhạc → NHẠC · Hashtag / Chủ đề → HASHTAG / CHỦ ĐỀ · Link, pinned comment and reply chain → LINK + BÌNH LUẬN GHIM / REPLY 1 · DM and reply templates → MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · Giờ đăng → GIỜ ĐĂNG · Ảnh bìa / Ảnh xem trước → ẢNH BÌA · Nhãn quảng cáo, Nhãn AI and Dùng AI ở đâu → NHÃN QUẢNG CÁO + NHÃN AI · anything the owner must check or change first (the `[LINK]`, the bio link) → CẦN LÀM TRƯỚC KHI ĐĂNG · Phụ đề, bản quyền and gỡ bài → KHÁC. The caption alone goes in `1 caption tiktok <stamp>.txt`. When this platform wasn't the one scraped, mark the hashtags and the posting time "(chưa kiểm chứng)" (shared manual, "The `edit` stage").
```
- Video: tiktok <stamp>.mp4 (<độ dài> s, có nhạc nền) · tiktok-khong-nhac <stamp>.mp4 (chỉ giọng đọc + hiệu ứng âm thanh)
- Âm thanh: đăng luôn thì dùng tiktok <stamp>.mp4. Muốn ghép âm thanh đang thịnh hành (<gợi ý từ competitor sheet hoặc bước kiểm tra trend>) thì dùng tiktok-khong-nhac <stamp>.mp4, chọn âm thanh trong app, để Âm thanh gốc 100 % và âm thanh thêm khoảng 10–20 %. Đã bật nội dung thương mại thì chỉ chọn bài trong Commercial Music Library. Nhạc trong tiktok <stamp>.mp4: <tên bài> · <nguồn> · <giấy phép>.
- Hashtag: <3–5 thẻ, đã có ở cuối caption>
- Link: <theo script.md §5: bio · nhắn link khi có người comment "<TỪ KHOÁ>" · bình luận ghim>. Đường chính là tin nhắn và bio, vì link trong bình luận thường không bấm được. Bio chỉ thêm được link khi tài khoản có từ 1.000 người theo dõi hoặc là tài khoản doanh nghiệp: trước khi đăng, kiểm tra trong app; chưa thêm được thì đừng đăng bản có khung kết hay bình luận ghim chỉ vào bio, báo lại để sửa. <bình luận ghim / tin nhắn mẫu, dán nguyên văn>
- Giờ đăng: <theo competitor sheet, hoặc bước kiểm tra trend>
- Ảnh bìa: khung <x> s (chữ hook + nhãn quảng cáo)
- Nhãn quảng cáo: bật "Content disclosure" → "Branded content"; vẫn giữ nhãn chữ ở dòng đầu caption và trên video.
- Nhãn AI: BẬT / KHÔNG "AI-generated content" + lý do (có người, cảnh hay giọng đọc AI giống thật thì bật, kể cả khi chỉ có giọng đọc AI). File đã xuất lại nên TikTok không tự gắn nhãn: phải tự bật khi đăng. Khi BẬT, caption đã có dòng "Nội dung có sử dụng AI" và video có nhãn AI từ khung đầu: giữ cả hai.
- Nhạc: đăng tiktok <stamp>.mp4 khi đã bật nội dung thương mại, TikTok có thể hỏi xác nhận sử dụng nhạc (Music Usage Confirmation): nhạc nền đã có giấy phép ở dòng trên.
- Phụ đề: video đã có phụ đề, đừng bật phụ đề tự động của TikTok.
- Nếu TikTok tắt tiếng hay báo bản quyền bản có nhạc: đăng lại bằng tiktok-khong-nhac <stamp>.mp4 + một bài trong Commercial Music Library.
- (Chỉ với sản phẩm thuộc nhóm quản lý) Nếu cơ quan chức năng yêu cầu, gỡ bài trong vòng 24 giờ.
```

## QA specifics
- Start with the shared QA script on each file: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-video.sh san-pham/<slug>/dung/tiktok/final/tiktok.mp4 tiktok`, then the same for `…/final/tiktok-khong-nhac.mp4` (size, codec, 30 fps, AAC 48 kHz, length 20–35 s, −14 LUFS / ≤ −1 dBTP, black bars, a grid with the safe box and the yellow CTA band). It doesn't check the profile, channels or frame counts: confirm `h264 High`, stereo and equal frame counts (`ffprobe -count_frames`).
- Same picture: `ffmpeg -i final/tiktok.mp4 -i final/tiktok-khong-nhac.mp4 -lavfi "[0:v][1:v]ssim" -f null -` gives All ≥ 0.99.
- No music in the `-khong-nhac` file: the gaps between voice lines drop to room-tone level (`silencedetect=n=-45dB:d=0.4` finds them); in `tiktok.mp4` the music fills them.
- Loudness of each file: `ffmpeg -i <file> -af ebur128=peak=true -f null -`.
- Safe-zone grid, 9 frames with the keep-clear zones tinted red: `ffmpeg -i final/tiktok.mp4 -vf "fps=9/<length>,drawbox=x=0:y=0:w=1080:h=250:color=red@0.35:t=fill,drawbox=x=930:y=850:w=150:h=1070:color=red@0.35:t=fill,drawbox=x=0:y=1420:w=1080:h=500:color=red@0.35:t=fill,drawbox=x=0:y=0:w=70:h=1920:color=red@0.35:t=fill,scale=360:640,tile=3x3" -frames:v 1 qa/safe-grid.png`. Nothing load-bearing under red. On the same frames, the hook block, CTA card, keyword, offer and warning card end above y 1260 and stay left of x 780 below y 840 (the CTA band).
- The warning card, if any, is at caption size or larger, in a contrasting colour, and its voice line is at normal speed and level (Luật 75/2025 Art. 19.2).
- The first 5 s on a phone speaker: the voice is clear from 0.2 s and the music doesn't mask the hook (44% of viewers are still there at 5 s).
- Frame 1 shows the hook; the voice starts by 0.2 s; the keyword is on screen by 3 s; the cover frame is clean.
- Silences over 0.4 s are only the emotional pauses listed in the edit package.
- Run `hyperframes snapshot` with `--describe false`; without it the CLI may call an outside vision API when a key is set.

## Skills
- **Order:** read `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/hf-ugc.md`, copy `${CLAUDE_PLUGIN_ROOT}/templates/template-ugc/`, check + snapshot while editing, render once at the end (and once more only after final fixes). Fail: `systematic-debugging`. Before done: `verification-before-completion`. Internal reports in `caveman` style; captions and owner-facing text in full language.
- Useful here: `video-spec-sheet` (`${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/references/video-spec-sheet.md`; your platform manual's numbers govern) and the dated references in the studio's external-source notes (not shipped), including `ai-music-2026-reality.md` on music rights (read its README first).
- Most useful shared ones: `hf-ugc` (read first: the cheat sheet; start from `template-ugc/`), then only if it doesn't cover the job: `general-video` · `hyperframes-audio` (the two mixes, ducking, voiceover carve) · `media-use` (SFX and room tone only) · `motion-graphics` (comment bubble, numbered list, CTA card) · `hyperframes-keyframes` (punch-ins on stills). Global: `captions-overlay`.

## Viral playbook (TikTok, 2025–2026)
Detail, numbers and sources: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/tiktok.md` §2.4.
1. **The voice leads; the licensed bed stays under it.** TikTok: "videos with background music added have an average of +98.31% more views per video" and music-less videos "often lack emotional appeal" (no method given). Sales data: speech-led videos sold above average, music-only (0.85×) and trending-sound-led (0.76×) below. This backs baking a bed into `tiktok.mp4` and keeping the voice on top. · official, Creator Academy 08-2026; study, MediaLabs 10-2026
2. **Frame 1 carries hands or a face, the product and the hook text;** the cover at about 0.5 s shows the same. · official, Seller University 10-2025; study, MediaLabs 10-2026
3. **Keep the burned-in captions and the opening title.** Captions lifted ad recall by 58% and a title at the start by 48% (TikTok × Kantar coding of about 4,000 ads, 2022). Word-by-word styles dominate viral clip sets but no controlled test exists, so the house static chunks stay. · official-commissioned 11-2022; practitioner, Blitzcut 05-2026
4. **Text never covers the product, and on-screen text matches the voice.** · official, Seller University 06-2025
5. **SFX with restraint:** on roughly 40–60% of cuts, not all (whoosh 0.3–0.5 s on a cut, pop on text, ding on a list item, riser before the reveal). The reveal and the CTA each carry one, so they land without music. · practitioner, AIVidGenie 2023 (no retention data)
6. **AI label by hand, from frame 1:** the re-encode strips C2PA data, so TikTok's auto-label won't fire; the AI Law bans erasing labels (Art. 7.5) and ND 142/2026 wants the label before or at viewing. A realistic AI voice alone needs the chip and the toggle, plus the caption line "Nội dung có sử dụng AI" (House rule 4). · official, Luật 134/2025; ND 142/2026 (summary only)
7. **Disclosure chip from 0.0 s to the end in both files and any variant:** the law asks for notice before and during the ad. · official, Luật 75/2025 Art. 15a
8. **Warning card at caption size or larger** (safe-zone block): Art. 19.2 forbids warning text smaller than the ad's text or read faster (fine 10–20 million VND). · official, Luật 75/2025; ND 87/2026
9. **No near-identical renders:** a second cut changes the hook, the shot order and at least one voice line; never re-post the same render or run one video on several accounts. · official, TikTok Shop VN 08/09-2026
10. **Music rights on commercial posts:** outside music isn't covered for commercial use by TikTok's licences; with the toggle on, the owner confirms the Music Usage Confirmation, and TikTok may mute audio if rights lapse; keep the licence line and the no-music file. · official, TikTok Support (undated)
11. **Check the first 5 s on their own** (QA): 56% of viewers remain at 3 s and 44% at 5 s, and 5-second survival tracks total watch depth (0.83). · study, MuseOn 07-2026

## Done checklist (adds to the shared one)
- [ ] `tiktok.mp4` and `tiktok-khong-nhac.mp4`: same picture and length, each −14 LUFS / ≤ −1 dBTP; no music in the second one.
- [ ] Length 20–35 s; captions and overlays inside x 70–930, y 290–1420; disclosure chip at top 292 from frame 1; hook, CTA, keyword and warning card above y 1260 (left of x 780 below y 840); warning card at caption size.
- [ ] Licence line in `edit-log.md` and the tips file.
- [ ] The tips file says which file to use when, the Commercial Music Library rule, the cover time and both toggles.
