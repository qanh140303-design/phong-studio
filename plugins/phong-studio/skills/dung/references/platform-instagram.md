> **Adapted for phong-studio (2026-12-02)** from the studio's edit manual for instagram. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# dung · Edit Video · Instagram

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

Read `${CLAUDE_PLUGIN_ROOT}/skills/dung/SKILL.md` first: it holds the craft, the music policy, QA, delivery and the House rules. This file narrows the job to Instagram Reels. Where the two differ, this file wins, but nothing here overrides a House rule. Paths start at the workspace folder (the one that holds `san-pham/` and `results/`).

## Scope and paths
- **Read:** `san-pham/<slug>/kich-ban/edit-package.md` (required) with `script.md`, `rough-cut.mp4`, `keyframes/`, `clips/` and `voice/` (one master for every platform) · the caption rules in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md` (Layout & SEO) and `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-instagram.md` · the brief `san-pham/<slug>/brief.md` · photos in `san-pham/<slug>/nghien-cuu/photos/`.
- **Write** in `san-pham/<slug>/dung/instagram/`: `hf/` (the HyperFrames project) · `final/` · `stems/` (voice.wav, music.wav) · `caption.md` · `reach-check.md` · `edit-log.md` (with the plan points).
- **Deliver** to `results/instagram/ig <label> (<DD-MM-YYYY HHhMM>)/`, as in the shared manual's "Delivery": `1 caption instagram <stamp>.txt`, `2 tips-trick instagram <stamp>.txt`, `instagram <stamp>.mp4`, `instagram-khong-nhac <stamp>.mp4`, `instagram-bia <stamp>.jpg` (the cover frame as a 1080×1920 still), and `xem VS Code/` (each video with MP3 audio).
- **Tracker:** one row in `results/creative-tracker/instagram.csv`, with `format` such as `reel 9:16 · VO · có nhạc + không nhạc`. Leave `post_url` and the results columns empty.

## Export spec
- Both videos: H.264 High, yuv420p, 1080×1920, 30 fps constant, AAC-LC 48 kHz stereo (about 256 kbps), faststart. A local render with `--quality delivery` (x264 CRF 15) passed on 19/10/2026.
- **Length 15–30 s.** The two files have the same frame count and the same picture; only the audio differs.
- `instagram-bia.jpg`: the cover frame from the edit package, full quality, no extra text.

## Safe zones (px on 1080×1920)
| Edge | Keep clear | What covers it on Instagram |
|---|---|---|
| Top | 0–250 | status bar, the "Reels" header, camera icon |
| Right | 150 (x 930–1080), from y 850 down | like, comment, repost, share, more, audio thumbnail |
| Bottom | 500 (y 1420–1920) | username + Follow, caption, audio and collab row, the app bar on tall phones |
| Left | 70 | screen edge |

- **Load-bearing box: x 70–930, y 290–1420.** All text, the readable label and the CTA stay inside it.
- **Top band y 290–500:** the disclosure chip (centred, top 292, ≥ 26 px, from frame 1) and the AI-label chip under it when needed. The owner accepted the chip at 292 on 19/10/2026; it also stays inside the 4:5 feed crop.
- **Required-warning card** (regulated products: the TPBVSK warning, the infant-food lines): its own card or part of the CTA card, inside the load-bearing box, at caption size (64 px) or larger, in a contrasting colour, read at the same speed and loudness as the other lines (Luật Quảng cáo Điều 19 khoản 2, as amended by Luật 75/2025). Never small text in the top band. Changed 20/10/2026 to match the other platforms.
- **Captions:** left 70 · right 150 · bottom 500.
- **House-template remap:** chips top 190 → 520 · product card top 260 → 520 (bottom edge above y 850) · hook and CTA blocks bottom 470/420 → 500 · disclaimer top 120 → the required-warning card inside the box. Subtitles and the proof stack stay where they are.
- **Cover crops:** the main feed shows a 4:5 crop (y 285–1635) and the profile grid a 3:4 crop (y 240–1680, since January 2025). The box fits inside both.
- Meta's Reels **ad** margins (top 14 % ≈ 270, bottom 35 % ≈ 670, sides 6 % ≈ 65 px, as repeated by third-party guides, checked 19/10/2026) apply only if the owner boosts the Reel; dung then makes a separate ad render.

## Captions (mandatory)
- House style (`references/house-ad-template.md`): Be Vietnam Pro 800 from the local subset files, **64 px**, near-white `#fffdf8`, a 3–4 px dark outline, 1–3 accent keywords per chunk in a colour from the label palette, ≤ 45 characters and 0.9–3.1 s per chunk, the 0.22 s pop-in.
- Two lines at most; clean frames need only a light scrim. Keep the save-worthy beat's numbered steps on screen long enough to read twice. Text-only frames only for the CTA card and the required-warning card: Instagram shows "majority text" Reels less.
- Two-line uppercase blocks with stacked Vietnamese marks (Ể, Ạ, À) need line-height ≥ 1.3.

## Music delivery
- Music always goes in, from a licensed source, in the order of the music policy. Keep it on its own track or `<hf-audio-group>` and render the same composition twice:
  - `instagram.mp4`: voice + SFX + room tone + music, ducked 10–12 dB under the voice (owner rule 25/10/2026; carve 0.45), fading out over the last ~0.8 s
  - `instagram-khong-nhac.mp4`: the same mix without the music; the room tone stays
- Normalize and measure each file on its own: −14 LUFS integrated (±1), true peak ≤ −1 dBTP, measured on the encoded file.
- Never put an Instagram or TikTok sound in a render. In-app audio goes in the posting tips only.
- Write the licence line in `edit-log.md` and under NHẠC in `2 tips-trick instagram <stamp>.txt`: `Nhạc nền: <tên bài> · <nguồn> · <giấy phép / mã> · <ngày>`.

## Posting tips: `2 tips-trick instagram <stamp>.txt` (in natural Vietnamese)
Put each line under its header from the shared manual's "Delivery" (CẦN LÀM TRƯỚC KHI ĐĂNG · FILE ĐỂ ĐĂNG · LINK + BÌNH LUẬN GHIM / REPLY 1 · MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · GIỜ ĐĂNG · HASHTAG / CHỦ ĐỀ · NHÃN QUẢNG CÁO + NHÃN AI · NHẠC · ẢNH BÌA · THEO DÕI SỐ LIỆU (24 giờ / 7 ngày) · KHÁC): Video → FILE ĐỂ ĐĂNG · Âm thanh and Nhạc → NHẠC · Hashtag / Chủ đề → HASHTAG / CHỦ ĐỀ · Link, pinned comment and reply chain → LINK + BÌNH LUẬN GHIM / REPLY 1 · DM and reply templates → MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · Giờ đăng → GIỜ ĐĂNG · Ảnh bìa / Ảnh xem trước → ẢNH BÌA · Nhãn quảng cáo, Nhãn AI and Dùng AI ở đâu → NHÃN QUẢNG CÁO + NHÃN AI · anything the owner must check or change first (the `[LINK]`, the bio link) → CẦN LÀM TRƯỚC KHI ĐĂNG · Phụ đề, bản quyền and gỡ bài → KHÁC. The caption alone goes in `1 caption instagram <stamp>.txt`. When this platform wasn't the one scraped, mark the hashtags and the posting time "(chưa kiểm chứng)" (shared manual, "The `edit` stage").
```
- Video: instagram <stamp>.mp4 (<độ dài> s, có nhạc nền) · instagram-khong-nhac <stamp>.mp4 (chỉ giọng đọc + hiệu ứng âm thanh) · instagram-bia <stamp>.jpg (ảnh bìa)
- Âm thanh: đăng luôn thì dùng instagram <stamp>.mp4. Muốn ghép âm thanh trong app thì dùng instagram-khong-nhac <stamp>.mp4 và chỉ chọn bài trong kho Sound Collection của Meta (<gợi ý từ competitor sheet hoặc bước kiểm tra trend>; miễn phí bản quyền, dùng được cho bài thương mại), để âm thanh gốc 100 % và nhạc khoảng 10–20 %. Đừng lấy bài hit trong kho nhạc thường của Instagram: giấy phép đó chỉ cho dùng cá nhân, Reels chạy quảng cáo (boost) cũng không dùng được. Bài trong Commercial Music Library của TikTok chỉ dùng cho TikTok. Nhạc trong instagram <stamp>.mp4: <tên bài> · <nguồn> · <giấy phép>.
- Hashtag: <3–5 thẻ, đã có ở cuối caption>
- Link: <theo script.md §5: thẻ sản phẩm Shopee nếu tài khoản đã liên kết Shopee Affiliate · bio · sticker link ở story · comment "<TỪ KHOÁ>" rồi nhắn link>. Link dán trong caption không bấm được (link bấm được trong bài và Reels giờ thuộc gói trả phí Meta One). <tin nhắn mẫu, dán nguyên văn>
- Giờ đăng: <theo competitor sheet, hoặc bước kiểm tra trend>
- Ảnh bìa: tải instagram-bia <stamp>.jpg lên làm ảnh bìa (hoặc chọn khung <x> s), rồi chỉnh khung lưới hồ sơ 3:4 cho chữ nằm giữa.
- Nhãn quảng cáo: bật "Nhãn quan hệ đối tác trả phí" nếu tài khoản đủ điều kiện; vẫn giữ nhãn chữ ở dòng đầu caption và trên video.
- Nhãn AI: BẬT / KHÔNG "Gắn nhãn AI" (Meta hiện "Thông tin AI") + lý do (có người, cảnh hay giọng đọc AI giống thật thì bật, kể cả khi chỉ có giọng đọc AI); video đã có nhãn chữ từ khung đầu và caption đã có dòng "Nội dung có sử dụng AI": giữ cả hai.
- Phụ đề: video đã có phụ đề, đừng bật phụ đề tự động.
- (Chỉ với sản phẩm thuộc nhóm quản lý) Nếu cơ quan chức năng yêu cầu, gỡ bài trong vòng 24 giờ.
```

## QA specifics
- Start with the shared QA script on each video: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-video.sh san-pham/<slug>/dung/instagram/final/instagram.mp4 instagram`, then the same for `…/final/instagram-khong-nhac.mp4` (size, codec, 30 fps, AAC 48 kHz, length 15–30 s, −14 LUFS / ≤ −1 dBTP, black bars, a safe-zone grid). It doesn't check the profile, channels or frame counts: confirm `h264 High`, stereo and equal frame counts (`ffprobe -count_frames`).
- Same picture: `ffmpeg -i final/instagram.mp4 -i final/instagram-khong-nhac.mp4 -lavfi "[0:v][1:v]ssim" -f null -` gives All ≥ 0.99.
- No music in the `-khong-nhac` file: the gaps between voice lines drop to room-tone level (`silencedetect=n=-45dB:d=0.4` finds them); in `instagram.mp4` the music fills them.
- Loudness of each file: `ffmpeg -i <file> -af ebur128=peak=true -f null -`.
- Safe-zone grid, 9 frames with the keep-clear zones tinted red: `ffmpeg -i final/instagram.mp4 -vf "fps=9/<length>,drawbox=x=0:y=0:w=1080:h=250:color=red@0.35:t=fill,drawbox=x=930:y=850:w=150:h=1070:color=red@0.35:t=fill,drawbox=x=0:y=1420:w=1080:h=500:color=red@0.35:t=fill,drawbox=x=0:y=0:w=70:h=1920:color=red@0.35:t=fill,scale=360:640,tile=3x3" -frames:v 1 qa/safe-grid.png`.
- Cover crops: `ffmpeg -i final/instagram-bia.jpg -vf "crop=1080:1350:0:285" qa/cover-4x5.png` and `crop=1080:1440:0:240` for the grid. The hook and the chip read whole in both.
- Silences over 0.4 s are only the emotional pauses listed in the edit package.
- No bars: `ffmpeg -i final/instagram.mp4 -vf cropdetect=24:16:0 -f null -` reports `crop=1080:1920` throughout. Never use the `video-spec-sheet` `pad=…:color=black` preset for Instagram; scale to fill and crop instead (Instagram shows Reels with borders less).
- Required-warning card (if any): text ≥ 64 px in a contrasting colour, inside the box, and its VO at the same loudness as the other lines (check the ebur128 momentary readings over that beat).
- Run `hyperframes snapshot` with `--describe false`; without it the CLI may call an outside vision API when a key is set.

## Viral playbook (Instagram, 2025–2026)
What the edit must get right for Instagram to keep showing the Reel. Detail, sources and caveats: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/instagram.md` (§2.4, §4).
1. **Fill the frame:** Instagram makes Reels with borders, low resolution, watermarks, muted audio or majority text less visible. No bars, upscale 720p AI clips before the final encode, no app or generator watermark. *official (Instagram ranking explainer) 31-05-2023*
2. **Never a silent file:** the no-music version keeps voice, SFX and room tone (already the rule); a muted Reel is shown less. *official 31-05-2023*
3. **Text is punctuation, not wallpaper** (Captions): 80% of Reels are watched with sound on, so the voice carries the meaning and text marks the beats. *official (Instagram internal) 08-2022*
4. **Required-warning card** (safe zones): caption size or larger, contrasting, read at normal loudness. Incomplete or unreadable warnings carry fines of 10–20 million VND (Nghị định 87/2026 Điều 53, per a full-text reading). *official 01-01-2026 · 15-05-2026*
5. **Chip from frame 1 to the end** meets Luật 75's "ngay trước và trong khi" and the clear-sign rule for online ads (Điều 15a, 23). *official 01-01-2026*
6. **AI label on the picture, not only in metadata:** re-encoding strips C2PA data, so Meta's auto-label won't fire. When realistic AI images or a realistic TTS voice are used, the visible label goes on frame 1 (top band) and in the caption (Nghị định 142/2026 Điều 18: before or as the viewer meets it, not hidden). Log the AI tools in `edit-log.md`. *official 06-02-2024 · 01-05-2026*
7. **Music rights:** the baked-in licensed track is the safe default; for in-app audio the tips file points to Meta Sound Collection (royalty-free, commercial use allowed). Instagram's licensed song library is for personal use and boosted Reels can't use it. *official, via secondary summary, 10-2026*
8. **Loop:** the last frame flows into the first; replays count in total watch time. *official (Meta) 2023*
9. **Carousel stills** (when you export slides): 1080×1350, ≤ 10 slides if a scheduler publishes them (API cap). A carousel with music can show in the Reels tab, so add a Sound Collection suggestion to the tips file. *official 17-10-2024 · developer docs 10-2026*
10. **No Edits pass-through:** Mosseri said Edits gives a small, temporary reach boost but warned "do not just use Edits to try to pass through content… we can check for that". Publishing our file from Edits is fine; re-exporting it there for a boost is not a tactic. *official 10-08-2025*

## Skills
- **Order:** read `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/hf-ugc.md`, copy `${CLAUDE_PLUGIN_ROOT}/templates/template-ugc/`, check + snapshot while editing, render once at the end (and once more only after final fixes). Fail: `systematic-debugging`. Before done: `verification-before-completion`. Internal reports in `caveman` style; captions and owner-facing text in full language.
- Useful here: `video-spec-sheet` (`${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/references/video-spec-sheet.md`; your platform manual's numbers govern) and the dated references in the studio's external-source notes (not shipped), including `ai-music-2026-reality.md` on music rights (read its README first).
- Most useful shared ones: `hf-ugc` (read first: the cheat sheet; start from `template-ugc/`), then only if it doesn't cover the job: `general-video` · `hyperframes-audio` (the two mixes, ducking) · `media-use` (SFX and room tone only) · `hyperframes-keyframes` (Ken Burns and slow push-ins on stills) · `motion-graphics` (carousel slides into video, numbered steps) · `hyperframes-creative` (palette and type from the label). Global: `captions-overlay`.

## Done checklist (adds to the shared one)
- [ ] `instagram.mp4` and `instagram-khong-nhac.mp4`: same picture and length, each −14 LUFS / ≤ −1 dBTP; no music in the second one.
- [ ] Length 15–30 s; captions and overlays inside x 70–930, y 290–1420; disclosure chip at top 292 from frame 1.
- [ ] `instagram-bia.jpg` delivered; its text reads whole in the 4:5 and 3:4 crops.
- [ ] Licence line in `edit-log.md` and the tips file; the tips file says which file to use when, Sound Collection only for in-app audio, plus both toggles.
- [ ] `cropdetect` shows no bars; no text-only frames except the CTA and required-warning cards; the warning card (if any) ≥ 64 px and read at normal loudness; the AI label visible on frame 1 when realistic AI images or voice are used.
