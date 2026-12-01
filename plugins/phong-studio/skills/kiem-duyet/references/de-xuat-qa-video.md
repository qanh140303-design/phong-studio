> **Adapted for phong-studio (2026-12-02)** from the studio's video-QA proposal `kol/de-xuat-qa-video.md` (01/12/2026). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Đề xuất nâng cấp QA video trước khi giao (01/12/2026)

Người viết: librarian (skills-scraper), theo yêu cầu của chủ ngày 01/12/2026. Tài liệu này chỉ là đề xuất. Chưa skill nào bị sửa, chưa cài gì vào studio, chưa gọi API trả phí nào.

## Tóm tắt cho chủ

### Vì sao lỗi lọt qua
- Bước `kol.py kiem` chỉ xem 1 khung mỗi giây (`qa/sheet.jpg`, 32 ô rộng 200 px). Lỗi nằm giữa 2 khung sát nhau (1/24 giây) không bao giờ hiện trên tấm đó.
- `mat_nhan_vat.py` so mặt mỗi 0,5 giây với ngưỡng 0,363 của OpenCV. Ngưỡng này chỉ tách "cùng người" với "người lạ". Mặt Huyền đổi khuôn mà vẫn trên 0,363 thì không bị cờ.
- `kiem_lien_mach.py` (viết sáng 01/12) nhận ra cắt cảnh bằng cách so màu. Ở video Miến Gà 3 (bản 11h40), chỗ cắt ở giây 2,93 đổi hẳn khung hình và khuôn mặt, nhưng màu gần như giữ nguyên (độ giống màu 0,82, ngưỡng là 0,55), nên không bị coi là cắt cảnh. Script này cũng không so mặt qua chỗ cắt, nên "mặt đổi giữa 2 cảnh" không bị bắt.
- Lỗi logic như tay thứ hai mở cửa từ bên trong, hay hộp miến đã nằm trên bàn trước khi lấy ra khỏi tủ, không có con số nào đo được. Chỉ bắt được khi có người hỏi đúng câu, trên đúng khung hình, so với một bản ghi cảnh đó phải trông thế nào.

### Đề xuất: 3 lớp, không tốn credit, không cài gì mới
1. **Chặn trước khi tạo clip.** Mỗi cảnh trong `kich-ban.json` có thêm phần `lien_mach`: máy quay ở đâu và ai cầm, bao nhiêu tay, vật gì phải có, vật gì chưa được có, cảnh kết thúc ra sao. Claude soát ảnh khung đầu theo phần này trước khi gửi Flow (bước ảnh 0 credit). Prompt có thêm vài câu cố định chống cắt cảnh và chống tay lạ.
2. **Máy đo từng khung** (đủ 24 khung/giây) trên mỗi clip Flow và trên video cuối: cắt cảnh ẩn, nhảy hình, nhảy mặt giữa 2 khung sát nhau, mặt trôi dần trong clip, và mặt đổi qua chỗ cắt. Chỉ dùng ffmpeg và OpenCV đã có sẵn trên máy.
3. **Claude soát logic bằng mắt** trên đúng những chỗ máy đánh dấu, theo 8 câu hỏi cố định, và ghi câu trả lời vào `qa/lien-mach.md`. Chỗ nào bị đánh dấu cũng phải có nhãn rồi mới được dựng tiếp.

### Đã thử trên dữ liệu thật
Đo thử ngày 01/12 trên 45 clip Flow khác nhau của Huyền (mien-ga-1 đến 7 và mien-ga-anim; mien-ga-3-tam trùng clip với mien-ga-3) và 2 video đã giao (Miến Gà 4 bản 14h11, Miến Gà 3 bản 11h40). Chi tiết ở mục 8 phần kỹ thuật.
- Điểm đổi cảnh của ffmpeg (`scdet`): clip bình thường không vượt 2 (bỏ qua 2 khung đầu). Cắt cảnh ẩn trong clip lên 14,8 đến 20,6. Ấm nước nhảy từ tay sang bàn giữa 2 khung (Miến Gà 3, cảnh 3, giây 2,75) chỉ lên 4,2, nên ngưỡng phải là 3 chứ không phải 10 như thường dùng.
- Bật hoặc tắt đèn theo kịch bản cũng lên 8 đến 14. Vì vậy máy chỉ đánh dấu, còn Claude nhìn dải 4 khung để phân loại. Độ sáng đổi hơn 20% thì máy tự ghi nhãn "đèn" để Claude đối chiếu với kịch bản.
- [CALIB_SUMMARY]

### Cần chủ quyết (không bắt buộc)
- **MediaPipe** (miễn phí, cài pip khoảng 25 MB): tự đếm chớp mắt, đếm tay và xem tay vào khung từ đâu trong cảnh POV. Cần thử xem Windows có chặn file DLL của nó không. Nên làm.
- **Gemini xem clip** làm giám khảo thứ hai cho logic góc máy và đồ vật: khoảng vài trăm đồng mỗi clip 8 giây, cần key, và clip được gửi lên Google. Để sau, khi lớp 1 đến 3 vẫn còn lọt lỗi.

### Công cụ đã xem (chi tiết trong `thu-vien.md`, mục "Skill candidates", và trên trang duyệt)
| Hạng | Công cụ | Dùng cho | Ghi chú |
|---|---|---|---|
| 1 | ffmpeg `scdet` + `freezedetect` + `mpdecimate` | cắt cảnh ẩn, nhảy hình, hình đứng, khung lặp | đã có sẵn, khuyên dùng ngay |
| 2 | OpenCV DIS optical flow (sai lệch sau khi bù chuyển động) | nhảy hình, biến hình trong 1 cảnh; tách "đèn" khỏi "cắt" | đã có sẵn, khuyên dùng ngay |
| 3 | OpenCV SFace (đang dùng), cách dùng mới | nhảy mặt giữa 2 khung, mặt trôi trong clip, mặt đổi qua chỗ cắt | đổi ngưỡng, xem mục 3 |
| 4 | MediaPipe Face + Hand Landmarker | chớp mắt, tỉ lệ khuôn mặt, đếm tay và hướng tay POV | Apache-2.0, cần chủ OK cài |
| 5 | Gemini API xem video (fps tới 24) | giám khảo thứ hai cho logic | trả phí, cần chủ OK |
| ý tưởng | video-qa (ai-film-pipeline), nl-video-score, VBench | cách soát nối cảnh, 3 tầng khung hình, cách đo | chỉ mượn cách làm, không cài |
| không dùng | insightface (model cấm thương mại), deepface (TensorFlow, trùng SFace), HADM (không license, cần GPU), Qwen3-VL chạy CPU (chậm), watch/claude-video (bỏ khung gần giống nhau nên giấu đúng lỗi cần tìm) | | |

---

## Technical checklist (English)

Everything below runs on this laptop (Core 5 120U, 16 GB, no CUDA) with what is installed today: ffmpeg 9.0.2, Python 3.12, `opencv-python-headless` 5.1, numpy, Pillow, and the YuNet + SFace models in `~/.cache/opencv-face/`. No credits.

### 1 · Scene state contract (new key in `kich-ban.json`)

Every scene gets a `lien_mach` block, written with the script in step 2 and checked by the owner at the gate with the lines.

```json
"lien_mach": {
  "may": "POV: Huyền's eyes, phone at chest height, outside the front door, then one step inside",
  "phia": "outside the door -> kitchen side; nobody is on the far side of the door",
  "mat": 0,
  "tay": "at most 2, both Huyền's, both entering from the bottom edge, pink lace sleeves",
  "phai_co": ["key in her right hand", "handbag"],
  "chua_duoc_co": ["Miến Gà bowl anywhere in the room"],
  "anh_sang": "kitchen light switches ON at about 2 s",
  "cuoi": "standing in the kitchen, light on, handbag on the chair, counter bare"
}
```

- `may`: who holds the camera and where it stands. POV means the camera is her eyes for the whole clip.
- `phia`: which side of every door, wall or window the camera is on, and who may act on the far side (usually nobody).
- `mat`: how many faces may be seen. POV scenes are 0; a face in a POV clip is a fail.
- `tay`: how many hands, whose, where they enter, and the sleeves they wear.
- `phai_co` / `chua_duoc_co`: objects that must be visible at the start, and objects that must not appear until an action in this scene brings them in.
- `anh_sang`: any scripted light change, so the checker treats that brightness step as expected.
- `cuoi`: the end state. The next scene's first frame must match it.

### 2 · Pre-Flow gate (0 credits)

1. **Start frames.** Before submitting a scene to Flow, Claude reads its start image (`flow/clips/khung-N.png` or `khung_co_san`) at full size and answers questions Q3, Q4, Q5 and Q6 of §4 against the scene's `lien_mach`. Any "no" means a new start image (the image step costs 0 credits). Run `chon_khung.py` on candidate start frames as today.
   - The bowl-on-the-counter error in `mien-ga-4/flow/clips/canh-1-cu.mp4` is visible from about 3 s and would have been caught by Q4 on its frames. Questions about objects must be asked at the start frame and again on the clip.
2. **Prompt lines** (add to the Flow prompt builder in `kol.py prompt`, every scene):
   - One place and one continuous action per 8 s clip. A door crossing is its own clip, or happens in the first 2 s with the camera crossing the threshold in one move.
   - Always write: "One continuous shot. No cuts, no scene change, the camera never jumps to a new position."
   - POV scenes always write: "The camera is her eyes. Only her own two hands are ever in frame, both entering from the bottom edge, both in the same <sleeve>. No other person and no other hands. Nobody is on the other side of the door."
   - Describe an absent object as an empty place ("a bare, empty marble counter") instead of naming the object with "no". Naming an object tends to make video models draw it (working heuristic; confirm on the next runs).
   - Lights that must change are written as an action with its time ("at 2 s her finger flicks the switch and the kitchen light comes on").
3. **Clip length.** Keep the main action out of the last 2 s. Generated clips tend to degrade at the end (the `nl-video-score` method samples the last 2.5 s at 4 fps for this reason), and the cut can drop that tail.

### 3 · Clip check (after Flow, before `cat`) and final check (after `xuat`)

Run one script on every `flow/clips/canh-N.mp4` and again on every rendered file. It reads every frame. Proposed as `${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/kiem_lien_mach.py` v2 (extends today's script; same output folder layout). Time measured on this laptop: about 19 s per 8 s clip at 24 fps.

| Signal | How (per adjacent frame pair k-1 → k) | Start threshold | What it catches |
|---|---|---|---|
| Scene score | `ffmpeg -i clip -vf "scdet=threshold=100:sc_pass=0,metadata=print:key=lavfi.scd.score:file=-" -f null -` | event at **≥ 3.0** inside a generated clip | hidden cuts, teleports, light steps |
| Warp spike | OpenCV DIS flow (`DISOPTICAL_FLOW_PRESET_FAST`, 320 px gray), warp frame k-1 onto k, mean absolute error; ratio to the median of the 12 neighbouring pairs | event at **ratio ≥ 3.5** | morphs and jumps inside one shot, small teleports that `scdet` scores low |
| Light step | mean luma ratio k / k-1 | label `den` when **< 0.80 or > 1.25** | scripted switches (compare with `anh_sang`) |
| Face jump (same shot) | SFace cosine between frames k-1 and k, both with a face of width ≥ 8% of the frame | event at **< 0.75** (today 0.50) | face swaps and shape jumps between two adjacent frames |
| Face across a cut | median SFace embedding cosine, last 0.5 s of shot A vs first 0.5 s of shot B | event at **< [XCUT]** | "her face changes between scenes" |
| Identity hold | rolling 0.5 s median of cosine to the reference portrait, per shot | event when the shot median is more than **[DROP]** below the character baseline, or the rolling median falls more than **0.15** inside one shot | slow drift inside an 8 s clip |
| Frozen picture | `freezedetect=n=-60dB:d=0.5` on clips with a face or hands | any hit | stuck frames, a frozen face |
| Repeated frames | `mpdecimate` with `showinfo`, count dropped frames | > 2 in a row inside a face shot | stutter from retiming (see lipsync-qa 3d) |

Notes on the thresholds (data in §8):
- `scdet` ≥ 3.0, ignoring the first 2 frames of a file (frame 1 scored 2.9 once): the normal clips peaked under 2, and the kettle teleport scored 4.2. Ten, the usual cut threshold, would miss it.
- Warp ratio ≥ 3.5: catches the kettle teleport (6.9×) and the edit punch-in (4×). [WARP_FP]
- Adjacent face < 0.75: within continuous shots the 1st percentile was 0.79 and the median 0.97. [ADJ_NOTE]
- Light step: scripted switches gave luma ratios of 0.45 to 0.77 and 1.45 to 1.47. One real cut also changed brightness by 25%, so a light label never clears an event by itself: Claude still looks.
- Today's HSV histogram test (< 0.55) stays as one more cut signal, but it is not enough alone: the 2.93 s cut in the Miến Gà 3 final scored 0.82.

**Evidence images** (all in `qa/lien-mach/`):
- `su-kien.jpg`: every event as 4 frames (k-2 … k+1) at 360 px, labelled with time, signals and the auto label (`cat`, `den`, `nhay`, `mat`).
- `dau-cuoi.jpg`: first and last frame of every clip at 480 px, with the scene's `lien_mach.cuoi` and the next scene's first frame beside it.
- `hanh-dong.jpg`: 8 fps strip of the scripted action window (from the speech timing in `kiem`) and 4 fps over the last 2.5 s of each clip.
- `mat.jpg`: today's `mat-nhan-vat.jpg` layout, every 0.25 s instead of 0.5 s, with cross-cut pairs side by side.

**Verdict rules:**
- Every event gets a label in `qa/lien-mach.md`: `scripted` (matches `anh_sang` or the action), `cut`, `teleport/morph`, `face`, `false alarm`. No event may stay unlabelled.
- Inside a generated clip, `cut`, `teleport/morph` and `face` fail the clip. So do a face in a POV clip, a third hand, a hand entering from the top or from beyond a door, and anything in `chua_duoc_co`.
- A failed clip goes, in this order: (1) trim to the clean part if its lines still fit; (2) cover the bad frames with a cutaway plus library voice (0 credits, as for dropped lines); (3) offer one Flow re-take with its credits. Never re-take without the owner's OK (unchanged rule).
- On the final render, every cut must sit within ±1 frame of a planned edit point from `cat/cut.json` (and the punch-ins `dung` adds). An unplanned cut fails delivery.
- Never cut between two takes of the same caption line when the face-across-cut test fails. The 2.93 s cut in the Miến Gà 3 final (11h40) is this case.

### 4 · Logic questions for Claude's eye (every clip; answer with frame times)

Read `dau-cuoi.jpg`, `hanh-dong.jpg` and `su-kien.jpg` for the clip, plus `lien_mach`. Answer each in one line in `qa/lien-mach.md`:

- **Q1 Camera.** Does the camera stay where `may` says for the whole clip? Does it ever jump to a new position, height or lens without a planned cut?
- **Q2 Hands and bodies.** How many hands and forearms are visible at most? Are they all the same person's (same sleeves, skin, rings)? In POV, does every arm enter from the bottom or lower sides of the frame?
- **Q3 Sides.** Which side of each door, wall or window is the camera on? Does anything act from the far side (a hand on the inside handle, a face behind glass)?
  - Worked example, `mien-ga-4/flow/clips/canh-1.mp4`: at about 1.2 s, while her left hand still holds the key outside, a hand appears at the inner edge of the door, and from 1.4 s an arm reaches in level from the middle of the right edge. In a POV shot her arms can only come up from the bottom edge or the lower part of the sides. A 6 fps strip of 0.6–2.0 s shows it at once; the 1 fps sheet did not.
- **Q4 Objects.** Is anything from `chua_duoc_co` visible before the action that brings it in? Is everything in `phai_co` there at the start?
- **Q5 Continuity.** Does the first frame match the previous scene's `cuoi` (room, light, clothes, objects in hand, time of night)?
- **Q6 Identity.** When a face is visible, is it the reference face (jaw and chin width, cheek fullness, eye shape, nose, hairline, hair length)? Compare with `kol/<nv>/ho-so/chan-dung.png` (`chan_dung` in `nhan-vat.json`), not with the previous clip.
- **Q7 Product.** Is the pack the official one (shape, label, colours), readable when held to the lens, and stable (no morphing letters)?
- **Q8 Physics and cause.** Do switches, lids, liquids and steam behave as the action says (switch then light; water level rises; lid stays on)?

The `video-qa` skill (Gregory-Esman/ai-film-pipeline) warns that an LLM eye is reliable on gross drift and weak on subtle identity slips. That is why Q6 sits on top of the SFace numbers, not instead of them.

Optional second opinion (owner's OK and a Gemini key needed): send the clip with `videoMetadata.fps = 8` and Q1–Q8 plus `lien_mach` as the prompt. An 8 s clip is about 8 × 8 × 258 + 8 × 32 ≈ 17k input tokens. Treat its answers as evidence to check, not as a verdict.

### 5 · Hands in POV (MediaPipe, after the owner's OK)

If Application Control lets `mediapipe` load:
- Hand Landmarker on every 2nd frame: flag more than 2 hands, two hands with the same handedness, and any hand whose wrist is above the middle of the frame (in a chest-height POV her wrists stay low; an arm from beyond a door or from mid-edge breaks that). Claude then checks the flagged frames with Q2 and Q3. Provisional rule: tune it on the door clip above and on 3 clean POV clips.
- Face Landmarker: flag any face in a POV clip; count blinks with the `eyeBlinkLeft/Right` blendshapes (score > 0.5 for 2+ frames) for lipsync-qa 3c; compare jaw width / face height between adjacent frames (provisional flag at a 10% jump, to be tuned).

Until then Q2 and Q3 cover hands by eye.

### 6 · Proposed text for `.claude/skills/kol-run/SKILL.md`

Replace step 5 with:

```markdown
5. **Check** with `kol.py kiem`, then `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/kiem_lien_mach.py <RUN>` (every frame of every clip; about 20 s per clip).
   - Read `qa/kiem-loi.md` for speech. A missing sentence gets an automatic cutaway plus the library voice (0 credits).
   - Read `qa/lien-mach/su-kien.jpg`, `dau-cuoi.jpg` and `hanh-dong.jpg`. Label every event in `qa/lien-mach.md` (scripted, cut, teleport/morph, face, false alarm) and answer Q1–Q8 for every clip against its `lien_mach`.
   - A clip fails on: a cut, teleport or morph inside it; a face jump (adjacent SFace < 0.75); a face across a cut below the threshold; a face in a POV clip; a third hand or a hand from the far side of a door; anything in `chua_duoc_co`; a first frame that does not match the previous scene's `cuoi`.
   - A failed clip: trim it, or cover the bad frames with a cutaway (0 credits), or offer one Flow re-take with its credits. Never re-take without the OK.
```

Add to step 2 (script), after the `nhan` bullet:

```markdown
   - `lien_mach` for every scene: camera and side of every door, faces allowed, hands, objects that must and must not be visible, scripted light changes, end state. The owner sees it at the gate.
```

Add a step 3b (before the Flow run):

```markdown
3b. **Start frames.** Read each start image at full size against its scene's `lien_mach` (Q3–Q6). A failed start image is redone in the free image step before any video credits.
```

Add to step 8 (render), after "Look at the frame grid the script prints.":

```markdown
   - Run `kiem_lien_mach.py` on the rendered file. Every cut must sit within ±1 frame of a planned edit point in `cat/cut.json` or a `dung` punch-in; any other cut, any face jump and any failed face-across-cut blocks delivery.
```

Add to the Flow prompt rules (`kol.py prompt`): the lines in §2.2.

### 7 · Proposed text for `.claude/skills/lipsync-qa/SKILL.md`

Add after 3d:

```markdown
e. **Same face, every frame.** Score every frame with SFace against the reference still (`${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/kiem_lien_mach.py` does this). Flag adjacent frames below 0.75, a shot whose rolling 0.5 s median falls more than 0.15, and a cut where the face on both sides scores below the cross-cut threshold. Lip-sync models change the jaw and teeth first, so read the flagged frames at full size.

f. **No pasted mouth.** Warp each frame onto the next with optical flow and compare the error inside the mouth box with the error on the forehead and eyes. A mouth patch shows as a box-shaped seam whose error jumps while the upper face stays calm. Provisional: flag when the mouth error is more than 3 times the upper-face error in more than 10% of frames; tune on the first real lip-sync clip.

g. **Frozen or repeated frames on the raw clip.** Run `ffmpeg -i clip.mp4 -vf "freezedetect=n=-60dB:d=0.5" -f null -` and `-vf "mpdecimate,showinfo"` before the edit. Any freeze in a talking shot, or more than 2 dropped frames in a row, sends the clip back.
```

And change 3c's blink count to: "Count blinks on an eye strip (crop both eyes from the YuNet landmarks, 10 fps, 20 frames per tile, like the mouth strip in 3b), or with MediaPipe's blink blendshapes once installed."

### 8 · Calibration data (2026-12-01)

[CALIB_TABLE]

### 9 · Implementation notes for `kiem_lien_mach.py` v2

- Decode once with OpenCV; keep a 320 px gray copy (flow), a 480 px copy (faces) and a 360 px copy (evidence). Run `scdet`, `freezedetect` and `mpdecimate` as separate ffmpeg passes and merge by frame index.
- Warp error: `back = dis.calc(cur, prev, None)`, then `cv2.remap(prev, gx + back[...,0], gy + back[...,1])`, mean of `absdiff` with `cur`. Ratio to the median of pairs k-6 … k+6 (excluding k), with a floor of 0.5 on the median.
- Faces: keep today's 8% minimum width (posters and the chef photo on the lid are ignored). Skip face checks on frames whose YuNet score is below 0.7.
- Read planned edit points from `cat/cut.json` and the punch-in times from the `dung` build, so the final check can tell planned cuts from generated ones.
- Write `qa/lien-mach/su-kien.json` (events with signals) next to the images, so `kol.py nhanh` can stop when an event has no label.
- Run `python -m graphify update .` after changing the code (project rule).

### 10 · Sources

- ffmpeg filters `scdet`, `freezedetect`, `mpdecimate`: https://ffmpeg.org/ffmpeg-filters.html
- OpenCV SFace (same-person cosine 0.363) and YuNet: https://github.com/opencv/opencv_zoo
- PySceneDetect detectors and defaults: https://www.scenedetect.com/docs/latest/api/detectors.html
- Gemini video understanding (fps up to 24, 258 or 66 tokens per frame, 32 per second of audio): https://ai.google.dev/gemini-api/docs/video-understanding
- VBench-2.0 Human Anatomy pipeline: https://github.com/Vchitect/VBench (VBench-2.0 folder), https://arxiv.org/abs/2503.21755
- insightface model licence (non-commercial research only): https://github.com/deepinsight/insightface
- Skills read for method: https://github.com/Gregory-Esman/ai-film-pipeline (video-qa, commit 560cfc1), https://github.com/rayjan0114/narrative-lion-skills (nl-video-score, commit dfbca88), https://github.com/bradautomates/claude-video (watch, commit 03ceb42)
