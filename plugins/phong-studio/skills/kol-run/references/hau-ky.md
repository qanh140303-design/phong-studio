> **Adapted for phong-studio (2026-12-02)** from the studio's `workflow/kol/HAU-KY.md`. Scripts are now in `${CLAUDE_PLUGIN_ROOT}/scripts/kol/` (`hau-ky/`, `qa/`); run them in the workspace. The miến gà values are the example product: a product's own cutaways, states and SFX come from `san-pham/<slug>/san-pham.json` and `kho-xen/`. In the room, `dung` runs the chain and the fixes, `kiem-duyet` judges (steps 1 and 6) and writes the one fix list, `dang-bai` finishes the delivery (step 7: caption check, phone page, Cổng 4).

# Hậu kỳ clip KOL (Flow → video giao) · quy trình từ ngày 01/12/2026

## Tóm tắt cho chủ

Rút ra từ 7 video Huyền × Miến Gà làm ngày 01/12/2026. Những lỗi chủ bắt được trong ngày: giọng quá nhanh, đổi cảnh quá nhiều, mọi video dùng chung một bát miến, mặt Huyền đổi giữa các cảnh, cảnh mở cửa sai logic (tay thứ hai từ bên trong), hộp miến có sẵn trên bàn trước khi lấy ra, tay tắt đèn giơ quá lâu, chữ bị lặp ("có bát miến, có bát miến", "trên, trên caption").

Từ nay hậu kỳ đi theo 7 bước. Bước nào báo lỗi thì dừng, sửa rồi mới đi tiếp:
1. **Soát clip thô:** chấm mặt từng 0,5 giây và xem 4 khung mỗi giây để kiểm tra logic, trước khi dựng.
2. **Bản thô:** tăng tốc 1,2 lần (cả hình và giọng), xoá watermark Flow, gửi chủ nghe trước.
3. **Dựng kiểu food reviewer:** màu ấm, tối đa 2 cảnh xen món thật, cảnh xen riêng cho từng video, tiếng động đặt đúng chữ.
4. **Đồ hoạ:** đồng hồ vlog hoặc đồng hồ bấm giờ nếu kịch bản có.
5. **Phụ đề, nhạc, xuất file** (`kol.py nhanh`), kèm sửa đỉnh âm tự động.
6. **Cổng kiểm tra cuối:** nghe lại lời, quét liền mạch từng khung, giám khảo Gemini chấm cùng lúc, rồi Claude xem ảnh trước và sau từng chỗ cắt và đối chiếu từng lỗi giám khảo nêu. Có cờ đã xác nhận là không giao.
7. **Giao:** thư mục kết quả có caption, bản điện thoại dưới 30 MiB. Gửi điện thoại, mở trên máy tính, cập nhật trang điện thoại, xoá bản cũ đã bị thay.

Một lệnh chạy bước 2 đến 6: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/lam.sh <run> <vlog|bamgio|none> <cảnh xen>`. Khi đã có bản thô thì chạy từ bước 3: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/xong.sh <run> <...> <...>`.

---

## 1 · Raw clips gate (before any edit)

Run as soon as Flow delivers `flow/clips/canh-N.mp4`:

- `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/mat_nhan_vat.py <RUN>` → `qa/mat-nhan-vat.jpg`, face scored every 0.5 s against the reference portrait (SFace cosine, same-person threshold 0.363).
  - If the first frame of a clip is already low, the **start image** drifted: remake the image, matched to the best-scoring frame of the batch with the face lit from the front, and score the candidates with `${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/chon_khung.py` before spending on the clip. 01/12: the office start frames scored 0.37/0.41 and every remake from them drifted; new frames made from the 0.69 frame scored 0.60–0.61 and held.
  - A drift that cannot be remade in time is covered with real-food cutaways (`BROLL=c3full`), never delivered.
- Look at every clip at 4 frames per second, using a contact sheet with timestamps, and check story logic:
  - **POV:** one body and one side of a door. No hand entering from impossible places.
  - **Objects:** they appear only when the story allows. No bowl on the desk before it comes out of the drawer.
  - **Flow cuts:** no hidden cut or morph inside the clip.
  - **Ends:** in the first and last second the character does not look away with closed or rolled eyes; these get trimmed.
- Fix by trimming (`mo_dau`, `bo_doan`, `cat_bot` in `kich-ban.json`), by a clean still of the same clip (`xen` with `"anh"`, held until the clip is clean), or by remaking the clip. A remake whose prompt names the product can make the product appear: drop the product sentence and say what must NOT be in frame.

## 2 · Raw cut and speed

`HE_SO=1.2 python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/tho.py <RUN>`
- Fixed ×1.2 speed (owner 01/12: ×1.3 was "nhanh quá"), picture and voice together (`setpts` + `atempo`), Flow watermark removed by `xoa_wm.py` (below).
- Writes `flow/scene.mp4` (edit source) and `out/<label> - tho.mp4` (send to the owner first for Huyền runs), plus per-clip Scribe transcripts in `qa/tho/stt-N.json`.

### Flow watermark (`xoa_wm.py`, 02/12)
- `tho.py`, `dung_food.py` (cutaway clips) and `ghep_trend.py` clean every Flow clip at its own size before any scaling or speed change. Clean copies go to `flow/sach/` (cached); `flow/sach/xoa-wm.json` says what was done to each clip.
- Default `auto`: Flow's sparkle is a flat white overlay at 29 % opacity on the same pixels in every clip, so the blend is inverted with the map in `scripts/kol/hau-ky/wm/` and the real pixels come back, with no blur. The old `delogo` box smeared the whole corner.
- Veo often copies the Gemini sparkle that a Nano Banana start image carries, about 5 px under Flow's (49 of 76 studio clips). `auto` tracks that copy, inverts it per frame and inpaints its 2-px rim. A faint soft patch can stay where the copy was strong. The grey "AI" pill (only from start images that carry it) is inpainted: OpenCV by default, or LaMa if the optional engine is installed (`setup.ps1 -Lama`). LaMa is much cleaner but takes about 1–2 min per pill clip.
- If a step fails, the tool falls back to `inpaint` (exact shape) and then to the old `delogo` boxes, so a run never stops. Force a method with `XOA_WM=auto|unblend|inpaint|delogo|tat`, or per product with `kho_xen.delogo` in `san-pham.json`: a method name, or an ffmpeg filter string to get the old in-graph filter.
- To run it by hand: `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/xoa_wm.py <clip> [out.mp4]`.
- Clean start images give the cleanest clips. A start image that still shows Gemini's sparkle or a pill puts a copy into the clip, and the tool can only approximate the pixels under that copy.

## 3 · Food-reviewer pass

`BROLL=<list> python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/dung_food.py <RUN> 1.2`
- Warm appetising grade on everything: eq contrast 1.07 / saturation 1.16, slight warm colour balance, unsharp.
- **Cutaways (owner 01/12): at most 2 per video, and each video gets its own.** Do not reuse the same bowl shot in every video.
  - Built-in cutaways, anchored on words: `kho` (dry block still), `rot` (real pour, on "nước"), `cho` (steaming bowl, on "chờ"), `nong` (chicken lift, on "nóng"), `c3full` (cover all of scene 3).
  - Use `BROLL=none` when the run brings its own.
  - Per-run cutaways go in kb `xen`, each `{file|anh, canh, tu, tai, dai|den_tu+den_tai, src}`. Example: office top-down lid peel and the real photo of the bowl next to the laptop, animated in Flow. Use `"anh"` for a still image, `kho_xen` for a product's own library.
- **SFX:** ASMR food sounds come with each cutaway. Action sounds go in kb `sfx_them`, anchored on a word with `tu` or placed at a time with `tai`; files are in `kol/<nv>/sfx-them/` (key, switch, cupboard, zipper, beep, ticking).
  - Every Epidemic Sound id is logged in that folder's `LICENCE.md`.
  - Keep SFX gains at 0.3–0.5, under the voice.

## 4 · Overlays

`python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/dong_ho.py <RUN> <vlog|bamgio> 1.2`
- `vlog`: a small HH:MM:SS clock ticking each second, lower right, kept inside the TikTok rail. The time jumps per scene, from kb `dong_ho`.
- `bamgio`: a large mm:ss stopwatch at the top.
  - It holds 00:00 until "bấm", then runs in real time.
  - It fast-forwards after "nắp" and stops on "xong" at about 05:30: 4–5 min of steeping per the label, plus opening and pouring.
- This ffmpeg build wants `-/filter_complex <file>` (not `-filter_complex_script`).

## 5 · Captions, music, render (`kol.py nhanh`)

- `kol.py nhanh <RUN> tiktok` runs check → cut → captions → music → render → deliver.
- **Music stem check:** when "lift in pauses" FAILs because a pause lands on a quiet bar of the track, set kb `"nang_nghi": 1.6–2.0` and rebuild from `dung`.
- **True peak:** `xong.sh` re-limits any file over −1 dBTP: loudnorm I −14.3 / TP −2.5 → alimiter 0.74 at 192 kHz. Then `kiem-tra-video.sh` must PASS.
- `kol.py cat` keeps only real words since 01/12/2026. Scribe sound events such as "[tiếng kéo khóa]" (4 s) used to glue silent stretches into the speech, and the trip video grew from 20 to 24 s. When a video comes out longer than expected, compare the SEG lines in `nhanh-log.txt`.
- The "laugh after a line stays" rule now keeps only a real laugh ("cười") or a sound event under 1.2 s. A 4 s zipper sound had been kept as a laugh.
- `cat_bot` trims only a span's tail. To remove a wordless stretch between two lines, use `bo_doan` with the word times.
- **Breath between lines:** kb `"duoi": 0.55` keeps 0.55 s after each line instead of 0.24. Without it a tight cut can run the lines together.
  - The video then sounds rushed.
  - The music stem check FAILs with "no pause found in the body".
- **Cutaways back to back must overlap** by a few frames (`c3full` overlaps 0.06 s). A one-frame gap flashed the drifted face that the cutaways were hiding.
- Length under 20 s is reported as FAIL by `kiem-tra-video.sh`. It is not a blocker when the owner chose a short format; say it in the hand-off.

## 6 · Final gate (blocker)

- **Listen:** Scribe on the no-music file.
  - Every repeated word or filler gets cut with kb `bo_doan`, using times from `qa/stt.json`, then rebuild from `cat`. 01/12 examples: "có bát miến, có bát miến", "em, em", "trên, trên".
  - After a speed change, multiply the old `bo_doan` times by old/new factor.
- **Continuity:** `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/kiem_lien_mach.py <final.mp4> <RUN>/qa/lien-mach [--no-face for POV]`. Checks:
  - cuts: histogram, plus ffmpeg `scdet` ≥ 10;
  - in-shot jolts: `scdet` 3–10;
  - adjacent-frame face jumps;
  - each shot's identity;
  - the face across each cut.
- **Claude reads `cat-canh.jpg` and `day-4fps.jpg` by eye** and answers for every cut and jolt:
  - Is the camera position possible?
  - Is the setting the same place?
  - Do the props match the story so far?
  - Is the light change scripted?
- Handheld POV and caption changes produce harmless jolts at scdet 3–7. Check them; do not deliver blindly, do not panic either.
- **Second judge (owner approved 01/12/2026):**
  - Command: `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/giam_khao.py <final.mp4> <RUN> <RUN>/qa/giam-khao [--pov] --model gemini-3-flash-preview`.
  - What it does: Gemini watches the video at 8 fps with the reference portrait and the scene lines, answers Q1–Q10 (camera, hands, sides, objects, continuity, identity, product, physics, speech, AI look), and writes `giam-khao.md` with times, severity and a fix.
  - How the call is made: the clip is uploaded to Google, then deleted after the call. The key is `GEMINI_API_KEY`. It is on the free tier: Pro models have 0 quota and `gemini-2.5-flash` is closed, so use `gemini-3-flash-preview`, which takes about 13k tokens for a 20 s video.
  - Run it in parallel with `kiem_lien_mach.py`, then check each finding by eye and record it as confirmed or false alarm.
  - How it scored on 01/12:
    - Real catches: steam rising from a dry bowl before the water was poured.
    - False alarms: a "frozen face"; a "deformed hand" that was fine.
    - Missed: the lid peeled in a cutaway, then the closed bowl again after it. Claude caught that on `cat-canh.jpg`.
  - Neither check replaces the other.
- **One review, one fix list, one fix pass (owner rule, 01/12/2026):**
  - Run the judge ONCE per video, together with the machine checks. It must give a detailed fix for every finding, as structured fields:
    - `cach_sua`: `cat`, `che`, `anh_tinh`, `am_thanh`, `lam_lai_anh_khung` or `lam_lai_clip`;
    - exact times;
    - `ton_credit`;
    - `prompt_sua`: the sentences to add to the Flow prompt when a remake is needed.
  - `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/tong_hop_sua.py <RUN>` merges everything into `qa/sua.md`:
    - A: free fixes, all applied in one rebuild;
    - B: remakes, with ONE consolidated Flow prompt per scene (original prompt + every judge addition + the face/logic lock) and the credit total for the owner's OK.
  - After the fix pass, re-run only the free machine checks. Never re-judge unless the owner asks.
  - `xong.sh` runs the judge only with `GK=1`.
- **Never cut back to an earlier story state after a cutaway.** If a cutaway shows the next step (lid peeled), let it run to the end of the scene (kb `xen` with `"den_canh": true`) so the next shot is the following scene.

## 7 · Delivery

- Folder: `results/tiktok/tt <label> (<stamp>)/` with the video, the no-music video, `1 caption tiktok <stamp>.txt` (from `caption-tiktok.txt`, `[LINK]` until the owner's link), the cover, and `xem VS Code/` (MP3 copies + `(gui dt)` copy at about 9 Mbps, under 30 MiB).
- One tracker row per delivery. A superseded delivery is deleted together with its tracker row.
- Send the `(gui dt)` copy and the caption with SendUserFile, open the video on the PC (`Start-Process`), and update the phone page:
  - upload the viewing copy (`${CLAUDE_PLUGIN_ROOT}/scripts/phone/trang-dien-thoai.py --missing`, then Artifact `asset: true`, then `--add`);
  - read the live page first: other sessions edit it too;
  - republish.
- Remind the owner to switch on the platform AI label.

## Timing measured on 01/12/2026

| Step | Time |
|---|---|
| Raw-clip face sheet | about 20 s per run |
| Raw cut + Scribe (4–5 clips) | about 1 min |
| Food pass + clock | about 1 min |
| `kol.py nhanh` (render 2 files) | about 4–6 min |
| Final gate (Scribe + continuity) | 1–2 min; up to 5 min when the PC is busy |
| Delivery and phone | about 2 min |

A clean video takes about 10 minutes from Flow clips to delivery. Every remake on Flow adds 10–15 minutes. Most of today's delay came from fixing errors after the edit instead of catching them in step 1.

**Since 02/12/2026 (batch mode, `kol-run` skill):**
- Errors are caught before the edit:
  - every start frame goes through `qa/soat_khung.py` before any clip credit is spent;
  - every raw clip goes through `qa/soat_clip.py` the moment it lands, and a FAIL is remade once inside the same Flow session;
  - `lo.py theo-doi --dung` starts this chain by itself as soon as a video's clips have all passed.
- The render uses 4 workers instead of 2. It took about 20 s less per render, with identical frames.
