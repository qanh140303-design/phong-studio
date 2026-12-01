> **Adapted for phong-studio (2026-12-02)** from the studio's edit manual for facebook. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# dung · Edit Video · Facebook

> **Owner decision (26/10/2026): no ad disclosure and no AI label in anything delivered for posting** (no chip or text on the video; nothing in the caption, pinned comment, replies or message templates). Where this manual says to add the "Quảng cáo" chip, an AI chip, "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI", skip it. The tips file only reminds the owner to switch on the platform's branded-content and AI settings. House rules 3 and 4 in the main manual say the same.

Read `${CLAUDE_PLUGIN_ROOT}/skills/dung/SKILL.md` first: it holds the craft, the music policy, QA, delivery and the House rules. This file narrows the job to Facebook Reels. Where the two differ, this file wins, but nothing here overrides a House rule. Paths start at the workspace folder (the one that holds `san-pham/` and `results/`).

## Scope and paths
- **Read:** `san-pham/<slug>/kich-ban/edit-package.md` (required) with `script.md`, `rough-cut.mp4`, `keyframes/`, `clips/` and `voice/` (one master for every platform) · the caption rules in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/SKILL.md` (Layout & SEO) and `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-facebook.md` · the brief `san-pham/<slug>/brief.md` · photos in `san-pham/<slug>/nghien-cuu/photos/`.
- **Write** in `san-pham/<slug>/dung/facebook/`: `hf/` (the HyperFrames project) · `final/` · `stems/` (voice.wav, music.wav) · `caption.md` · `reach-check.md` · `edit-log.md` (with the plan points).
- **Deliver** to `results/facebook/fb <label> (<DD-MM-YYYY HHhMM>)/`, as in the shared manual's "Delivery": `1 caption facebook <stamp>.txt`, `2 tips-trick facebook <stamp>.txt`, `facebook <stamp>.mp4`, and `xem VS Code/` (each video with MP3 audio).
- **Tracker:** one row in `results/creative-tracker/facebook.csv`, with `format` such as `reel 9:16 · VO · có nhạc`. Leave `post_url` and the results columns empty.

## Export spec
- H.264 High, yuv420p, 1080×1920, 30 fps constant, AAC-LC 48 kHz stereo (about 256 kbps), faststart. A local render with `--quality delivery` (x264 CRF 15) passed on 19/10/2026.
- **Length 20–40 s.** One file, with music.

## Safe zones (px on 1080×1920)
| Edge | Keep clear | What covers it on Facebook |
|---|---|---|
| Top | 0–250 | status bar, back arrow, the "Reels" header, search and camera icons |
| Right | 150 (x 930–1080), from y 850 down | like, comment, share, more |
| Bottom | 500 (y 1420–1920) | Page name + Follow, caption (grows with "Xem thêm"), audio row, link button when present |
| Left | 70 | screen edge |

- **Load-bearing box: x 70–930, y 290–1420.** All text, the readable label and the CTA stay inside it.
- **Top band y 290–500:** the disclosure chip (centred, top 292, ≥ 26 px, from frame 1) and the AI-label chip under it when needed. The owner accepted the chip at 292 on 19/10/2026. A required disclaimer (e.g. the TPBVSK warning) no longer sits in this band: it goes inside the load-bearing box, on its own card or the CTA card, no smaller than the captions (Luật 75/2025/QH15 Art. 19.2; changed 20/10/2026).
- **Captions:** left 70 · right 150 · bottom 500.
- **House-template remap:** chips top 190 → 520 · product card top 260 → 520 (bottom edge above y 850) · hook and CTA blocks bottom 470/420 → 500 · disclaimer top 120 → its own card inside the box. Subtitles and the proof stack stay where they are.
- **Cover crop:** a Reel shown in the News Feed can be cropped towards 4:5 (y 285–1635); the box fits inside it.
- Meta's Reels **ad** margins (top 14 % ≈ 270, bottom 35 % ≈ 670, sides 6 % ≈ 65 px, as repeated by third-party guides, checked 19/10/2026) apply only if the owner boosts the Reel; dung then makes a separate ad render.

## Captions (mandatory)
- House style (`references/house-ad-template.md`) with a Facebook size-up for a broader, older audience: Be Vietnam Pro 800 from the local subset files, **68 px**, near-white `#fffdf8`, a 4 px dark outline, 1–3 accent keywords per chunk.
- Chunks of at most **40 characters**, each on screen **1.2–3.1 s**, timed to the voice; the 0.22 s pop-in. Two lines at most.
- Two-line uppercase blocks with stacked Vietnamese marks (Ể, Ạ, À) need line-height ≥ 1.3.
- The CTA card says where the link is, verbatim from `script.md` (the pinned comment, e.g. "Link ở bình luận ghim", or the product banner), with a small arrow pointing down.
- A required disclaimer follows the safe-zone block and Viral playbook 1 (own card or CTA card, ≥ 68 px, contrasting, same loudness).

## Music delivery
- Music always goes in, from a licensed source, in the order of the music policy. One file: `facebook.mp4` = voice + SFX + room tone + music.
- Voice clarity comes first here: duck the music 10–12 dB under the voice (owner rule 25/10/2026: the music must be clearly audible; carve 0.45, `hf-ugc` §5), let it rise between lines and at the turn, and fade it out over the last ~0.8 s.
- −14 LUFS integrated (±1), true peak ≤ −1 dBTP, measured on the encoded file.
- Never rip a song, and never add Facebook's in-app library music to the render.
- Write the licence line in `edit-log.md` and under NHẠC in `2 tips-trick facebook <stamp>.txt`: `Nhạc nền: <tên bài> · <nguồn> · <giấy phép / mã> · <ngày>`.

## Posting tips: `2 tips-trick facebook <stamp>.txt` (in natural Vietnamese)
Put each line under its header from the shared manual's "Delivery" (CẦN LÀM TRƯỚC KHI ĐĂNG · FILE ĐỂ ĐĂNG · LINK + BÌNH LUẬN GHIM / REPLY 1 · MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · GIỜ ĐĂNG · HASHTAG / CHỦ ĐỀ · NHÃN QUẢNG CÁO + NHÃN AI · NHẠC · ẢNH BÌA · THEO DÕI SỐ LIỆU (24 giờ / 7 ngày) · KHÁC): Video → FILE ĐỂ ĐĂNG · Âm thanh and Nhạc → NHẠC · Hashtag / Chủ đề → HASHTAG / CHỦ ĐỀ · Link, pinned comment and reply chain → LINK + BÌNH LUẬN GHIM / REPLY 1 · DM and reply templates → MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN · Giờ đăng → GIỜ ĐĂNG · Ảnh bìa / Ảnh xem trước → ẢNH BÌA · Nhãn quảng cáo, Nhãn AI and Dùng AI ở đâu → NHÃN QUẢNG CÁO + NHÃN AI · anything the owner must check or change first (the `[LINK]`, the bio link) → CẦN LÀM TRƯỚC KHI ĐĂNG · Phụ đề, bản quyền and gỡ bài → KHÁC. The caption alone goes in `1 caption facebook <stamp>.txt`. When this platform wasn't the one scraped, mark the hashtags and the posting time "(chưa kiểm chứng)" (shared manual, "The `edit` stage").
```
- Video: facebook <stamp>.mp4 (<độ dài> s, có nhạc nền). Đăng dạng Reel.
- Âm thanh: nhạc đã có sẵn trong video (<tên bài> · <nguồn> · <giấy phép>). Đừng thêm nhạc thư viện của Facebook nữa, kẻo hai bài chồng lên nhau. Nếu Facebook báo bản quyền, dòng giấy phép này là bằng chứng.
- Hashtag: <2–4 thẻ, đã có ở cuối caption>
- Link (theo script.md §5, chọn một):
  · Thẻ sản phẩm: gắn đúng một sản phẩm khi đăng; đăng Reel thẳng trên Facebook, đừng chia sẻ từ Instagram (thẻ sẽ không hiện).
  · Bình luận ghim: dán vào bình luận đầu tiên rồi ghim ngay khi bài vừa lên; không dán link vào caption. <bình luận ghim, dán nguyên văn từ script.md §5>. Nếu Trang bị giới hạn link, ưu tiên link cho bài này theo script.md §5.
- Giờ đăng: <theo competitor sheet, hoặc bước kiểm tra trend>
- Ảnh bìa: khung <x> s (chữ hook + nhãn quảng cáo)
- Nhãn quảng cáo: bật "Nội dung có thương hiệu" và gắn Trang của nhãn hàng nếu đủ điều kiện; vẫn giữ nhãn chữ ở dòng đầu caption và trên video.
- Nhãn AI: BẬT / KHÔNG "Gắn nhãn AI" (Facebook hiện "Thông tin AI") + lý do (có người, cảnh hay giọng đọc AI giống thật thì bật, kể cả khi chỉ có giọng đọc AI). Khi BẬT, caption đã có dòng "Nội dung có sử dụng AI" và video có nhãn AI từ khung đầu: giữ cả hai.
- (Chỉ với sản phẩm thuộc nhóm quản lý) Nếu cơ quan chức năng yêu cầu, gỡ bài trong vòng 24 giờ.
```

## Viral playbook (Facebook, 2025–2026)
What the edit must protect so the Reel spreads and stays compliant. Detail, sources and myths: `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/facebook.md` (§2D, §4, §5). Tag = evidence strength, date = source date.
1. **Disclaimer to Art. 19.2:** a required warning is no smaller than the captions (68 px), in contrasting colours, on its own card or the CTA card inside the box; its voice line sits at the same loudness as the other lines, never ducked or sped up. *(official, Luật 75/2025/QH15, 01-01-2026)*
2. **Chip legibility:** keep the chip at top 292 from frame 1 and check it reads at a glance on a phone; the law asks for a "clear" ad sign and sets no pixel size. *(official, Art. 23.2a; the size check is our judgement)*
3. **Speech + music + captions, every spoken claim also written.** Meta + Toluna (12-2025): speech + music 2.0–2.1×, message in audio and visuals 1.8× more likely top-20%; Meta's 2023 Reels guide: music + voice-over scored 15 points higher on positive response. *(study commissioned by Meta; official-reported, 2023)*
4. **Build for sound on and sound off:** Meta says over 80% of Instagram Reels plays are sound-on; there is no Facebook-specific figure, so captions stay mandatory and the hook must read without sound. *(official, Instagram data, 2023 and 05-2026)*
5. **Product beats and brand time:** the product shows in at least two distinct beats and brand cards stay under about a quarter of the runtime (2.7× and 4.8× in direct-response ads). *(study, 12-2025)*
6. **Native emoji, inside the box:** when the edit package marks emoji elements, render them sticker-like, within x 70–930, y 290–1420 (2.5× in direct-response ads). *(study, 12-2025)*
7. **Manual AI label after re-encoding:** our encode drops C2PA credentials, so Meta's auto-label won't fire; the tips file's AI toggle is on for any realistic AI person, scene or voice, TTS included. *(official, Meta AI-labelling policy 2024–2025; Luật 134/2025/QH15 from 01-03-2026)*
8. **Clean native file:** no other app's watermark or end card; when the link route is the product banner, the Reel must be posted natively on Facebook (not cross-posted from Instagram), run longer than 10 s and show the product clearly. *(practitioner reports of Meta's rules, 02–05-2026)*
9. **Originality holds in the edit:** don't build the video from a store's or rival's clip with only captions, borders or a speed change added; Meta classes those as low-value edits and deprioritizes them. *(official, 13-03-2026)*
10. **Length stays 20–40 s** (team decision). A longer test cut is rendered only when the owner set it in the brief; QA then checks the owner's length. *(team decision; evidence in the research file, §2C V5)*
11. **Music source note:** Meta Sound Collection (over 14,000 tracks and effects cleared for commercial use on Meta's apps) is not a render source in our music policy yet (the shared policy names it only for Instagram's in-app choice); don't bake it into `facebook.mp4` unless the shared policy adds it, and never reuse such a track outside Facebook. Facebook gets one file with the music in it, so the in-app music picker stays banned. *(practitioner, 2025)*

## QA specifics
- Start with the shared QA script: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/kiem-tra-video.sh san-pham/<slug>/dung/facebook/final/facebook.mp4 facebook` (size, codec, 30 fps, AAC 48 kHz, length 20–40 s, −14 LUFS / ≤ −1 dBTP, black bars, a safe-zone grid). It doesn't check the profile or channels: confirm `h264 High` and stereo with ffprobe. Manual loudness check if needed: `ffmpeg -i final/facebook.mp4 -af ebur128=peak=true -f null -`.
- Safe-zone grid, 9 frames with the keep-clear zones tinted red: `ffmpeg -i final/facebook.mp4 -vf "fps=9/<length>,drawbox=x=0:y=0:w=1080:h=250:color=red@0.35:t=fill,drawbox=x=930:y=850:w=150:h=1070:color=red@0.35:t=fill,drawbox=x=0:y=1420:w=1080:h=500:color=red@0.35:t=fill,drawbox=x=0:y=0:w=70:h=1920:color=red@0.35:t=fill,scale=360:640,tile=3x3" -frames:v 1 qa/safe-grid.png`.
- Captions: 68 px, no chunk over two lines or under 1.2 s; every voice line has a caption.
- Voice over music: in the voiced parts, the voice is clearly on top (listen check plus the ducking values in `edit-log.md`).
- Silences over 0.4 s are only the emotional pauses listed in the edit package.
- Disclaimer (if required): text height ≥ the captions, contrasting colours, its voice line at the same loudness as the other lines (not ducked, not sped up).
- Frame grid: the product shows in at least two distinct beats, brand cards stay under about a quarter of the runtime, and the chip reads at phone size.
- Run `hyperframes snapshot` with `--describe false`; without it the CLI may call an outside vision API when a key is set.

## Skills
- **Order:** read `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/hf-ugc.md`, copy `${CLAUDE_PLUGIN_ROOT}/templates/template-ugc/`, check + snapshot while editing, render once at the end (and once more only after final fixes). Fail: `systematic-debugging`. Before done: `verification-before-completion`. Internal reports in `caveman` style; captions and owner-facing text in full language.
- Useful here: `video-spec-sheet` (`${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/references/video-spec-sheet.md`; your platform manual's numbers govern) and the dated references in the studio's external-source notes (not shipped), including `ai-music-2026-reality.md` on music rights (read its README first).
- Most useful shared ones: `hf-ugc` (read first: the cheat sheet; start from `template-ugc/`), then only if it doesn't cover the job: `general-video` · `hyperframes-audio` (deeper ducking, voice EQ and compressor) · `media-use` (SFX and room tone only) · `motion-graphics` (benefit chips, CTA card with arrow) · `hyperframes-keyframes` (Ken Burns on the real photos). Global: `captions-overlay`.

## Done checklist (adds to the shared one)
- [ ] `facebook.mp4`: 20–40 s, licensed music ducked 10–12 dB under the voice (owner rule 25/10/2026; carve 0.45), −14 LUFS / ≤ −1 dBTP.
- [ ] Captions 68 px, ≤ 40 characters, 1.2–3.1 s, inside x 70–930, y 290–1420; disclosure chip at top 292 from frame 1.
- [ ] The CTA card names the link route (pinned comment or product banner), verbatim from `script.md`; a required disclaimer meets Art. 19.2 (size, contrast, same loudness).
- [ ] Licence line in `edit-log.md` and the tips file; the tips file has the link route (pinned comment verbatim, if used) and both toggles; AI toggle on for any realistic AI voice, person or scene.
