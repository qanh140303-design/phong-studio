---
name: kol-run
description: Use when making short product videos with a ready-made AI influencer (KOL) character such as Linh or Huyền - "/kol", "làm video KOL", "cho Linh bán …", a batch of product links for a character, a hook test, a new character, a character bible, a remake of a KOL scene, or the post-production (hậu kỳ) of Flow clips. The KOL procedures - bible, per-product steps, fast mode, batch mode, post-production, final gate - and the rules that stay.
---

# KOL AI hàng loạt

`/kol <nhân vật> <link sản phẩm> [link 2 …] [link tiếp thị] [tiktok|facebook] [nhãn]`

The conductor (`phong`) takes the intake, queues the job, runs the gates and moves the board; this skill is the procedure every room agent follows for a KOL video. What the owner does: one approval per batch (Cổng 1 + Cổng 2 together: lines, real start frames, Flow credits, music, platforms), Cổng 3 when a remake needs credits, Cổng 4 before posting, and listening to each video. Everything else is the room's job. Every file and text the owner posts is in full Vietnamese.

Tool: `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/kol.py <step> <RUN> [platform]` with steps `prompt · flow · kiem · cat · dung · am · xuat · giao · nhanh`; batches with `${CLAUDE_PLUGIN_ROOT}/scripts/kol/lo.py`; QA in `scripts/kol/qa/`; post-production in `scripts/kol/hau-ky/`. Run them in the workspace (or set `PHONG_HOME`). Reference run: `kol/linh/test-lotte/` (27/11/2026, with its `kich-ban.json`).

## Rules that stay (owner; verbatim, never relaxed)
- one clip speaks only its own scene;
- always an official-pack chip or cutaway;
- Flow won't extend past 15 s;
- speech checks use ElevenLabs Scribe (local Whisper blocked);
- Chrome only from a session started with Chrome;
- music level in the automation lane;
- story logic in every prompt (one body, one camera, name what must not be in frame);
- face drift → remake the start image (SFace floor 0.363);
- speed ×1.2;
- at most 2 unique cutaways, never back-to-back, never back to an earlier story state;
- judge once, one fix list, one fix pass;
- no ad/AI label;
- never two Chrome automations at once.

What each one means in practice:
- **One clip, one scene.** Each scene's `noi` has at most about 20 syllables; a two-scene clip dropped words on 27/11 ("là lê với rễ cát cánh").
- **Official pack.** AI always garbles the text on packs: every video has a chip (`the`) or a cutaway with the official packshot. AI never redraws a label.
- **15 s cap.** Flow refuses to edit or extend a clip over 15 s: split it into a Scene at the seam first (`flow-browser`, flow-ui §8).
- **Scribe.** `kol.py kiem` and the final listen use ElevenLabs Scribe (a few seconds per video).
- **Chrome.** A Chrome session that did not start with Chrome cannot drive Flow; the automation browser is blocked by Google sign-in.
- **Music lane.** The HyperFrames automation lane overrides `data-volume`: set the music level and the pause lifts on the lane itself.
- **Story logic** (01/12, after a POV clip had her outside the door with a key while a second hand opened it from inside): one body and one camera position per clip (POV starts either inside or outside a door, never both), props only where the story allows (say what must NOT be in frame, e.g. "the counter is empty"), one action per clip.
- **Face drift.** Faces are scored with OpenCV YuNet + SFace (models in `~/.cache/opencv-face/`); 0.363 is the same-person floor. A drifted face starts in the start image: remake the image (matched to the batch's best-scoring frame, face lit from the front), never the clip first.
- **×1.2.** Every Flow clip is sped ×1.2 in post, picture and voice together, pitch kept (01/12: ×1.3 was "nhanh quá").
- **Cutaways.** Each video gets its own, at most 2 (never the same bowl shot in every video, never one an earlier video used), never placed back to back. When a drifted scene must be covered by two touching cutaways anyway (`c3full`), they overlap by a few frames: a one-frame gap flashed the drifted face they hid. After a cutaway that shows the next step, never cut back to the earlier state (`"den_canh": true` runs it to the end of the scene).
- **Fix once** (01/12: "chấm 1 lần … tổng hợp … 1 prompt sửa chi tiết nhất rồi mới sửa"): one full review, one fix list `qa/sua.md`, one fix pass, then only the free machine checks.
- **No labels.** No disclosure or AI chip on the video or in the caption (26/10); only the reminder in the tips file. The visible Flow watermark is removed in post (owner, 28/11); the owner switches on the platform AI label.

Plus House rules 1–12 in full (`quy-tac-nha`): claims, children, AI honesty (an AI character never claims she used the product and never states results; no eating on camera as proof), money, and no posting without Cổng 4. Music: a different track per product unless the owner approved reuse (open question 2 in `references/de-xuat.md`). Every delivery adds one row to `results/creative-tracker/<platform>.csv`.

## Files
- **Character:** `kol/<nv>/nhan-vat.json`: the look anchor `anchor_en`, the voice line `giong_en`, `san_pham_en`, the home `nha_en`, outfits and props; the Flow character name, video model and credits per clip; the fallback voice for fixed lines `giong_sua` (and `du_phong`); the niche, page and caption voice; the approved music. Notes and the character's standing owner rules: `kol/<nv>/nhan-vat.md` (they override the defaults here for that character: e.g. scripts auto-approved, send the raw cut first, no caption).
- **Bible:** `kol/<nv>/ho-so/chan-dung.png` (`chan_dung` in `nhan-vat.json`) (the face every check scores against), `kol/<nv>/ho-so/mat-360/`, `kol/<nv>/ho-so/nha/`. Consent for a real person's likeness: `kol/<nv>/dong-y/`.
- **Product:** `san-pham/<slug>/san-pham.json` (story states `trang_thai` (was `HOP_EN`/`HOP_VI`), reference photos, check lines `kiem_en`), the cutaway library `san-pham/<slug>/kho-xen/` (configured by `kho_xen` in `san-pham.json`), the idea bank `kol/<nv>/<sp>/ngan-hang.json`.
- **Run folder** `kol/<nv>/<slug>/`: `kich-ban.json`, `flow-prompts.md`, `flow/` (`clips/canh-N.mp4`, `scene.mp4`, `khung-*.png`, `flow-log.txt`), `qa/`, `cat/`, `hf-<platform>/`, `stems/`, `caption-<platform>.txt`, `tips-<platform>.txt`, `out/`.
- **Batch file** `kol/<nv>/lo/<name>.json` (format in the `lo.py` docstring). The `kich-ban.json` keys are listed in `references/kich-ban.md`.

## Who does what (the room)
| Step | Agent | Tool |
|---|---|---|
| Facts, packshots, category gate | `nghien-cuu` | maker's page, `tach-nen-trang.py` |
| Script `kich-ban.json` + `trang_thai`, humanizer → loi-noi-viet | `bien-kich` | `kol.py prompt`, `lo.py kiem` |
| Line review (House rules, claims, native Vietnamese) | `kiem-duyet` | `kiem-tra-noi-dung.py` |
| Start images, clips, remakes (one Chrome job at a time) | `san-xuat-hinh` | `lo.py anh/clip`, `kol.py flow`, `flow-browser` |
| Raw-clip gate, final gate judging, one fix list | `kiem-duyet` | `mat_nhan_vat`, `kiem_lien_mach`, `giam_khao`, `tong_hop_sua` |
| Cut, build, audio, render, fixes, files into `results/` | `dung` | `hau-ky/lam.sh`, `xong.sh`, `kol.py nhanh/giao` |
| Caption and tips per platform | `noi-dung` | platform caption rules, `kiem-tra-noi-dung.py` |
| Posting pack, phone page, Cổng 4, Buffer or manual | `dang-bai` | `trang-dien-thoai.py`, Buffer |

## Steps per product (standard mode)
1. **Facts** (about 10 min). Facts only from the maker's own page; reuse `san-pham/<slug>/nghien-cuu/product-facts.md` when it exists. Save the official packshots in the run folder; cut white backgrounds out with `${CLAUDE_PLUGIN_ROOT}/scripts/edit/tach-nen-trang.py`. Run the category gate (House rule 2): a health supplement, infant formula for children under 24 months, or another regulated category is a blocker until the owner has the papers; say so and do not script it.
2. **Script** in `kich-ban.json` (about 10 min), same shape as the reference run.
   - Four scenes. Each `noi` at most about 20 syllables. Scene 1 is the hook and names the product. Scene 4 holds any must-say safety note (allergens, for example), then the CTA (the character's verbatim CTA from `nhan-vat.json`).
   - Numbers as words in `noi`, digits in `hien`. Only facts from step 1. Match the character's register.
   - `humanizer`, then `loi-noi-viet`. Never chain lines with "à" or "ờ".
   - `the`: one chip per variant (official image, name from the pack, colour, the sentence `cau` that names it). `nhan`: 1–3 highlight words per caption. `nhac`: a track the owner approved for this character or product; with none, offer a `kho-nhac/` track or a new one at the gate.
   - Lock the lines before anything goes to Flow: a line change after submit cost a remake and about 20 min.
   - `kol.py prompt <RUN>` writes the prompts and warns about any scene over 24 syllables.
3. **Gate (Cổng 1 + 2 in one message, with a push):** each product's 4 lines, the Flow credits (4 × the character's credits per clip, plus a retry cap, about 150 per video), the music, the platforms, and that the room will accept Flow's "Quyền sử dụng hình ảnh này" for the official packshots. In batch mode also the real start frames. Spend nothing before the OK.
4. **Flow** (30–40 min per video): `kol.py flow <RUN> --cap <approved>` in the background. It starts the one-shot `claude -p --chrome` helper, which reads `flow-browser`. One video at a time on the single Chrome. Read `flow/flow-log.txt` for credits and anything odd.
5. **Check** with `kol.py kiem` (Scribe). Read `qa/kiem-loi.md` and `qa/sheet.jpg`. A missing sentence gets an automatic cutaway plus the library voice (0 credits). A changed face, a garbled product held to the lens, or a broken scene: offer one Flow re-take with its credits (Cổng 3); never re-take without the OK. Then the raw-clip gate (`references/hau-ky.md` §1): `qa/mat_nhan_vat.py <RUN>` (faces every 0.5 s → `qa/mat-nhan-vat.jpg`) and a 4 fps look at every clip for story logic; trim (`mo_dau`, `bo_doan`, `cat_bot`) or remake.
6. **Cut and build** by `references/hau-ky.md`: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/kol/hau-ky/lam.sh <RUN> <vlog|bamgio|none> <cutaways>` runs the chain (face sheet, raw ×1.2, food pass, clock, `kol.py nhanh`, true-peak guard, copies, Scribe, continuity), or `xong.sh` once the raw cut exists. On the contact sheet `qa/snap-<platform>/contact-sheet.jpg` check: captions at most 2 lines and inside the safe box; chips off the face and hands.
7. **Audio** with `kol.py am <platform>`: stems, then `kiem-tra-nhac.sh`, re-levelled automatically for up to 3 rounds; it must end on `RESULT PASS`.
8. **Render and final gate.** `kol.py xuat <platform>`: TikTok gets 2 files through `render-both.sh`, Facebook 1; −14 LUFS; `kiem-tra-video.sh` must PASS on every file; look at the frame grid. Then the final gate (`references/hau-ky.md` §6): Scribe listen, `kiem_lien_mach.py`, the Gemini judge `giam_khao.py` once (`GK=1`), confirm or dismiss each finding by eye, `tong_hop_sua.py` → `qa/sua.md`. Any confirmed "NHẢY MẶT", "LỆCH MẶT" or illogical cut is a blocker: fix it, never deliver it.
9. **Caption and tips** (`noi-dung`): `caption-<platform>.txt` and `tips-<platform>.txt` in the run folder, by the platform caption rules; `[LINK]` until the owner's link; the tips file has the 11 headers, reminds the owner to turn on the AI label (people, scene and voice are AI) and says which line used the library voice; `humanizer` on the caption.
10. **Deliver** with `kol.py giao <platform>`: results folder, VS Code copies, cover, tracker row, and the list of phone-page uploads. Then `dang-bai`: phone page, SendUserFile of the viewing copy, push, Cổng 4, Buffer or "đăng tay". Test run: `KOL_THU=1` delivers into `qa/thu-giao/` and writes no tracker row.

Timing (Lotte reference, 27/11): facts + script + prompts 20–25 min; Flow 30–40; check + cut + build + audio 10–15; render + QA 8–10; caption, tips, delivery, phone 5–10. Link → results about 1 h 30 – 2 h for the first video; each extra video in a batch 45–60 min while Flow runs the next one.

## Fast mode (known character and product, about 20 min)
- No facts to gather: reuse the facts and the last run's checked lines. Only the new hook or new lines are written. The gate is one short message, unless the owner has a standing credit limit for that pair.
1. Copy the last run's `kich-ban.json` into a new run folder and set `"song_song": true`, `"khung_co_san"` (a start image from an earlier run, no Nano Banana step), and optionally `"dung_lai": {"video": <old scene.mp4>, "a": s, "b": s}` with `"dung_lai": true` on the reused scenes (a hook test: only the new clips are made, the old body is reused).
2. `kol.py prompt <RUN>`, then `kol.py flow <RUN> --cap N` in the background: every new scene is its own Frames-to-Video clip, submitted together, downloaded to `flow/clips/canh-N.mp4`; `ghep` joins them plus the reused block into `flow/scene.mp4`.
3. `kol.py nhanh <RUN> tiktok`: kiem → cat → dung → am → xuat (one render) → giao without stopping (measured 8.7 min, about 5 of them the render). The no-music file is the same picture with the voice stem, plus a gain and a limiter.
4. Look at `qa/snap-tiktok/contact-sheet.jpg`; then `dang-bai`.

## Batch mode (02/12/2026: faster, same quality)
For one or more videos of a character and product done before. Target about 30–40 min for one video and 1 h 45 – 2 h for five, plus the owner's time.
1. **Ideas and locked lines** from `kol/<nv>/<sp>/ngan-hang.json`: reuse its locked lines (product, how-to, result, CTA) word for word; write only the hook and the idea's own lines, then `humanizer` and `loi-noi-viet`; never the lines under `khong_noi`.
2. **Scripts with a state table.** Every scene gets `"trang_thai"` (room from the bible, day or night, outfit, camera `truoc`/`nghieng`/`tay`/`pov`, face angle, product state at start and end from the product's state list, e.g. `khong` → `dong` → `mo_kho` → `dang_rot` → `cho` → `chin`, and what must or must not be in frame; see `scripts/kol/trang_thai.py`) and `"khung_en"` (the start image). `kol.py prompt` writes the location, camera and product-state lock sentences into every clip prompt, drops the product sentence in no-product scenes and sets the room tone. Cutaways come from the product's `kho-xen/` (`kho_xen` in `san-pham.json`) (stills tagged with their state): at most 2 per video, never one an earlier video used, with `"zoom": [1.0, 1.08]`.
3. **Batch file and check:** write `kol/<nv>/lo/<name>.json`, then `lo.py kiem <lo.json>`. It catches the product going back to an earlier state, a room picture that does not match the time of day, a missing face angle, a line over 24 syllables, a cutaway reused in the batch or from any earlier run.
4. **Start images before the owner's OK** (0 credits): `lo.py anh <lo.json>` in the background. One worker makes every frame from the bible references, runs `qa/soat_khung.py` per video (SFace face score plus ONE Gemini image call per video for room, light, camera, product state, objects, fingers and label; on a Gemini 503 it checks faces only, rerun later) and regenerates failed frames for free, at most twice. The owner gets the scripts and the real frames together.
5. **Clips after the OK:** `lo.py clip <lo.json>` in the background, `cap` = what the owner approved. One worker submits every clip about 10 s apart, downloads each as soon as it is ready and runs `qa/soat_clip.py` (machine only: face median, jumps between neighbouring frames (a jump in the last 0.5 s only warns), a face in a POV or hands-only clip, length, audio); it remakes a FAIL once within the cap with the fix sentences added.
6. **Edit as clips land:** `lo.py theo-doi <lo.json> --dung` as the Monitor command. When all clips of a video passed, it starts `mat_nhan_vat` → `tho.py` ×1.2 → `xong.sh` with the judge once (`GK=1`), two videos at a time. Then `references/hau-ky.md` step 6: one fix list, one fix pass, delivery.

Renders use 4 workers (`HF_WORKERS`, default 4): 99 s against 118 s with 2, identical frames. Per-run keys that need a look at the footage: `mo_dau` (keep a wordless hook), `cat_bot` (trim a long silent action), `thanh_phan.coc` (cup position; changes on the 1.07 punch-in), `bo_cau` (lines the owner dropped).

## New character (once per character, about 40 min, images 0 credits)
The owner treats every AI KOL like a real person (01/12: "Huyền là 1 nhân vật như có thật"): one face from every angle, one home, one wardrobe, one voice, kept across all videos. Full recipe: `references/nhan-vat-moi.md` (portrait, 360° face set, home by day and night with a floor plan, wardrobe and props, Flow uploads, voice, a `KOL_THU=1` test through the whole chain).

Every video afterwards:
- Home scenes take the matching room from `ho-so/nha/` plus the face set (the reference portrait (`chan_dung`) + the closest angle in `mat-360/`) as start-image references.
- Scenes outside the home (office, hotel, travel) are fine when the story says so, but still use the face set.
- Never invent a new home, change her hair or swap the signature outfit without the owner's OK.
- Score every face start image before spending video credits (`qa/chon_khung.py`). Remake the image, never the clip, when the face is off.

## References
- `references/hau-ky.md`: the 7-step post-production and final gate (01/12/2026), with commands, fixes and timings.
- `references/kich-ban.md`: every `kich-ban.json` key the tools read.
- `references/nhan-vat-moi.md`: the new-character recipe and the real-person rules (consent, voice clone, recasts, dance remakes).
- `references/de-xuat.md`: the owner's open decisions for mass runs and their defaults.
