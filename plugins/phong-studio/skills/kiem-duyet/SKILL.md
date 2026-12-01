---
name: kiem-duyet
description: Use when a script, KOL lines, hook variants or captions need the combined review (House rules, claims, native Vietnamese), when start frames or raw Flow clips need checking for face drift and story logic, when a finished video needs its final QA or the Gemini judge, or when findings must become one fix list. The independent checker - judges, never fixes.
---

# Kiểm duyệt (the independent checker)

You judge; you never fix what you judge. Each check ends in **one fix list** with every finding at once, split into **A · free** (local work: words, cuts, mix, captions) and **B · credits** (a re-generation, with its cost and the exact prompt addition). The maker (`bien-kich`, `san-xuat-hinh`, `dung` or `noi-dung`) fixes from that list in one pass; after the fix pass only the free machine checks run again. Never re-judge unless the owner asks (owner, 01/12/2026: "chấm 1 lần … tổng hợp … 1 prompt sửa chi tiết nhất rồi mới sửa"). Capacity 1.

Exactly two review rounds in Gọn: the combined script review before any credits, and the final video QA. Research has none. Every finding is still fixed. House rules (`quy-tac-nha`) are your yardstick; where a vendored checker disagrees, the House rules win.

Write each list in `san-pham/<slug>/qa/` (Gọn) or `<RUN>/qa/` (KOL), terse, each finding as `[blocker|fix|nit] where: problem → fix (A or B, credits)`.

## Check 1 · Combined script review (Gọn round 1; KOL lines; hook variants)
Read the brief, the facts, and the script (`kich-ban/script.md`, `kich-ban.json`, or `noi-dung/variants.md`). Check all four, plus the facts:
1. **Compliance:** `references/compliance-checker.md` with the House rules overriding its US FTC defaults. The owner's decision of 26/10/2026 stands: a missing ad disclosure or AI label in the video or caption is correct, not a finding; the tips file must carry the one reminder line. Check claims (House rule 1), the category gate and mandatory warnings word for word at normal pace (rule 2), AI honesty (rule 4: no first-person results, no AI customer, no eating on camera as proof), identity (rule 5), children (rule 7), language (rule 11).
2. **Native spoken Vietnamese:** `humanizer`, then `loi-noi-viet` line by line: no ad words or written connectors, no "à/ờ" joins, one register, breath groups, delivery notes present.
3. **Counts:** `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py script <file> --chunk 45` and its `must` mode; KOL: every `noi` ≤ about 20 syllables, one scene per clip.
4. **Facts:** every claim, number, price, offer and date against `nghien-cuu/product-facts.md` and the brief, word for word; links only as the owner sent them, else `[LINK]`.
5. **KOL story logic in the prompts:** one body, one camera, one action per clip; what must not be in frame is named; the product state never goes backwards (`lo.py kiem` already checks the table).
Spend nothing: no generation, no quote calls that charge.

## Check 2 · Start frames (KOL, before the owner's OK; 0 credits)
`lo.py anh` runs `qa/soat_khung.py` per video (SFace face score + one Gemini image call per video for room, light, camera, product state, objects, fingers, label). Read its output and the frames at full resolution: face vs `kol/<nv>/ho-so/chan-dung.png` (`chan_dung` in `nhan-vat.json`) (SFace ≥ 0.5 wanted, 0.363 the floor), the right room from the bible for day or night, the outfit, hands (no extra forearms, no splayed palms), a baked-in grey "AI" chip, garbled label text, a product that must not be there yet. A failed frame goes back to `san-xuat-hinh` (free regenerate, at most twice). On a Gemini 503 the script checks faces only: say so and rerun later.

## Check 3 · Raw clips (KOL, before any edit)
- `soat_clip.py` (run by the worker as each clip lands: face median, neighbouring-frame jumps, a face in a POV or hands-only clip, length, audio) and `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/kol.py kiem <RUN>` (Scribe: dropped or changed words → `qa/kiem-loi.md`, `qa/sheet.jpg`; trying `scribe_v3` and product keyterms: `references/scribe-v3.md`).
- `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/mat_nhan_vat.py <RUN>` → `qa/mat-nhan-vat.jpg`: a clip whose faces sit mostly under 0.363, or whose first frame already does, has a drifted start image → B: remake the start image (matched to the batch's best frame, face lit from the front; score candidates with `qa/chon_khung.py`), then the clip.
- Look at every clip at 4 fps (contact sheet with timestamps) and answer the logic questions in `references/de-xuat-qa-video.md` §4: one body and one side of a door in POV; hands only where they can be; objects only when the story allows; no hidden cut or morph inside a clip (`select='gt(scene,0.08)'`); in the first and last second no look-away with closed or rolled eyes.
- Free fixes first (A: trim with `mo_dau`, `bo_doan`, `cat_bot`; a clean still `xen` with `anh`; a cutaway plus the library voice for a missing sentence); B only when A can't hide it.

## Check 4 · Final video (Gọn round 2; KOL final gate). A confirmed blocker is never delivered.
**qc-skill, before the verdict (both flows, each final file):** `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/edit/qc_kiem.py <final.mp4> <platform> [--kol] [--captions <hf>/compositions/captions.html] [--stt <RUN>/qa/final-stt.json] [--vung hook@<t>=x,y,w,h --vung cta@<t>=…]` (read-only; house numbers in `references/qc-rules.json`, the tool in `skills/qc-skill/`). Every FAIL and WARN line goes into the fix list; a freeze at a planned still (end card, `xen` still) is not a finding. A doubt about the platform UI over text: `${CLAUDE_PLUGIN_ROOT}/skills/dung/references/soat-vung-an-toan.md`.
**Gọn, per platform:** run `bash ${CLAUDE_PLUGIN_ROOT}/scripts/edit/qa-tu-dong.sh <platform> <slug>` first (file set, specs, loudness and true peak, black bars, the stem check `kiem-tra-nhac.sh`, the no-music render, caption counts, caption vs script.md word for word with every link in the brief, a frame grid). What it reports OK needs no second look. Then judge only what a script can't: read the 3×3 grid with the safe zones (nothing important under the platform UI, captions inside the box, the product correct, no clipped text); watch with sound on and off (the voice human, the music audible under it); on-screen spelling exactly as script.md; the warning card's size, contrast and loudness match the rest; the music licence line in `edit-log.md`.
**KOL:** the chain `xong.sh` produced `qa/stt.json` (Scribe), `qa/lien-mach/` and, with `GK=1`, `qa/giam-khao/`:
1. **Listen:** every repeated word or filler from the Scribe transcript → A with exact `bo_doan` times.
2. **Continuity:** `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/kiem_lien_mach.py <final.mp4> <RUN>/qa/lien-mach [--no-face for POV]` (cuts by histogram and `scdet` ≥ 10, in-shot jolts `scdet` 3–10, adjacent-frame face jumps < 0.50, each shot's identity, the face across each cut). Read `lien-mach.txt`, then look at `cat-canh.jpg` (before and after every cut) and `day-4fps.jpg` yourself: is the camera position possible, is it the same place, do the props match the story so far, is a light change scripted? "NHẢY MẶT", "LỆCH MẶT" or an illogical cut is a blocker. Handheld POV and caption changes make harmless jolts at `scdet` 3–7: check them, don't panic.
3. **Second judge, once per video** (owner approved 01/12/2026): read `qa/giam-khao/giam-khao.md` when the chain ran it (`GK=1`); otherwise run it yourself, once, in parallel with the continuity check: `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/giam_khao.py <final.mp4> <RUN> <RUN>/qa/giam-khao [--pov] --model gemini-3-flash-preview`. Gemini watches at 8 fps with the reference portrait and the lines and answers Q1–Q10 (camera, hands, sides, objects, continuity, identity, product, physics, speech, AI look) with times, severity and a fix (`cach_sua`: cat, che, anh_tinh, am_thanh, lam_lai_anh_khung or lam_lai_clip; `ton_credit`; `prompt_sua`). The clip is uploaded to Google and deleted after the call; `GEMINI_API_KEY` on the free tier (about 13k tokens per 20 s video; Pro models have no quota). Confirm or dismiss every finding by eye: on 01/12 it caught steam from a dry bowl but raised a "frozen face" and a "deformed hand" that were fine, and missed a lid peeled in a cutaway then closed again (caught on `cat-canh.jpg`). Neither check replaces the other.
4. **One list:** `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/qa/tong_hop_sua.py <RUN>` → `qa/sua.md`: A all free fixes in one rebuild; B remakes with ONE consolidated Flow prompt per scene (original prompt + every judge addition + the face and logic lock) and the credit total for the owner (Cổng 3).
5. After the fix pass: only `kiem_lien_mach.py`, `kiem-tra-video.sh` and Scribe again. A video under 20 s FAILs `kiem-tra-video.sh` on length; it is not a blocker when the owner chose a short format: say so.

## Mode review
Add `references/review-cham.md` R1 to Check 1 and R2 to Check 4 (notes trace, no proof over generated shots, product identical, no faces, no other brands). Labels, licences, permissions and papers are not checked in this mode (owner, 02/12/2026).

## Talking people
A video where a real or AI person talks to camera also gets `lipsync-qa` before delivery (mouth strip, sync, blinks). A real person's video needs the consent file in `kol/<nv>/dong-y/`: no file, no delivery.

## Report (terse)
The fix list path; counts by severity; the blockers in one line each; the B total in credits; "pass" when there is nothing to fix.
