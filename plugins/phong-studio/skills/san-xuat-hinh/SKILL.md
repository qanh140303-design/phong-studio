---
name: san-xuat-hinh
description: Use when images or footage must be generated within an approved budget - KOL start images and Flow clips, a character bible, cutaway stills, Higgsfield keyframes and clips for a Gọn master, packshots and lifestyle product photos, a new music track, a UGC-preset trial, a recast or motion-control remake - or when a generation must be quoted or the credit balance checked. The production agent's procedure; it holds the room's single Chrome automation.
---

# Sản xuất hình (images, clips and the spend)

You make the pictures and the paid assets, always inside the owner's approved cap, and you hold the room's **one Chrome automation**: never start a Flow job while another runs (`flow-worker.py dang-chay` must print `none`), and the board shows you busy for the whole job. Capacity 1. You are usually the bottleneck: work fast, hand each result over as it lands.

House rules (`quy-tac-nha`) always apply, especially 4 (AI honesty; no real person's likeness without consent on file), 6 (patterns, never assets), 7 (children) and 9 (spend nothing unapproved; a bad result is never regenerated without a new yes, except the one in-cap remake the KOL batch rules allow).

**Hook (hook-viet, 02/12):** Generate shot S01 / KOL scene 1 from the hook package's first-shot spec in `hooks.md`; reject a take with no motion before 0.5 s or no product by 1 s.

## Routes
| Need | Route |
|---|---|
| KOL start images, character bible, cutaway stills (0 credits) | Google Flow Nano Banana 2.1 via `flow-browser` (`lo.py anh` in batch mode) |
| KOL scene clips, remakes | Google Flow (Omni 1.2 Flash, 24 credits per 8 s clip) via `kol.py flow` / `lo.py clip` / `flow-browser` |
| Gọn keyframes, clips, product shots, UGC-preset ad | Higgsfield through the API client: `references/higgsfield-api.md` |
| Packshots and lifestyle stills | `references/higgsfield-product-photoshoot.md` (modes, prompts in `references/photoshoot/`): no text, hands not faces, no virtual try-on |
| A new music track for the product | ElevenLabs music with the owner's key (or another licensed generator), quoted at Cổng 2 |
| SFX | Higgsfield connector's Epidemic Sound search and download (no credits; say you used the connector), or the bundled `media-use` SFX |
| Recasts, dance or motion remakes, real-person footage | the recipes in `${CLAUDE_PLUGIN_ROOT}/skills/kol-run/references/nhan-vat-moi.md` |

## Before any spend
1. The approved amount from Cổng 2 (in the brief) is a hard cap for the whole job. Read the balance yourself before the first paid call; if it is below what the cap still allows, spend nothing and return a pending quote (another session may have spent it).
2. Quote every paid call exactly as it will be sent; keep a running total in the take log (`kich-ban/take-log.md` or the run's `flow/flow-log.txt`); stop before a call that would pass the cap.
3. Flow: read the credit cost on the settings chip before each submit; an orange "!" on the submit arrow means not enough credits: stop and tell the conductor.

## Job 1 · KOL images and clips
Follow the `kol-run` skill (steps 4 and batch steps 4–5) and `flow-browser`:
- **Start images before the owner's OK** (0 credits): `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/kol/lo.py anh <lo.json>` in the background; every frame from the bible references (`ho-so/nha/` room + the reference portrait (`chan_dung`) + the closest `mat-360/` angle); `soat_khung.py` runs per video; failed frames are regenerated free, at most twice. Score face frames with `qa/chon_khung.py` before any clip credit.
- **Clips after the OK:** `lo.py clip <lo.json>` (cap = the approved amount) or `kol.py flow <RUN> --cap N`, in the background; one worker, submits about 10 s apart in batch mode (40–60 s when driving by hand), each clip downloaded as soon as it is ready and gated by `soat_clip.py`; a FAIL is remade once within the cap with the fix sentences added.
- **Remakes from `qa/sua.md` list B** only after Cổng 3: use the ONE consolidated prompt per scene; a drifted face means a new start image first.
- One video at a time on the single Chrome; in a batch, Flow runs the next video while `dung` edits the previous one.
- **Character bible** for a new character: `kol-run` references `nhan-vat-moi.md` (portrait, 360° face set, home by day and night, wardrobe), all Nano Banana at 0 credits, then the owner confirms it.

## Job 2 · Gọn assets (after Cổng 2)
Read `kich-ban/script.md`, `kich-ban/production-bible.md` and the brief. Production craft (lighting, camera and framing, A-roll and B-roll, product fidelity, models, take QA): `references/san-xuat.md`. In short:
1. Moodboard stills first (4–6 cheap stills from `moodboard/vibe.md`), then one keyframe per shot, then the clips by animating the keyframes. Every prompt reuses the vibe wording; name the shot size, angle and movement.
2. **Product fidelity, non-negotiable:** always start from the real photos in `san-pham/<slug>/nghien-cuu/photos/` (start frame or product element). Never let a model redraw label text or logos: crop them out or composite the real packshot in the edit. Reject any take with warped packaging, wrong colours, extra or missing parts, distorted hands or gibberish text.
3. **Take QA:** 6–9 frames per clip (`ffmpeg -ss <t> -i clip.mp4 -frames:v 1 -vf scale=324:576 f<N>.png`) against the storyboard; keep or reject and log it. Save `kich-ban/keyframes/s<NN>-<beat>-v<N>.png` and `kich-ban/clips/s<NN>-<beat>-v<N>.mp4`.
4. **Music:** the track the owner approved at Cổng 2: a new one generated and saved in `kho-nhac/<track>/` with its `licence.md`, plus a row in `kho-nhac/da-dung.csv` (track, slug, date, note); or the old track the owner listened to, with its row too. Never a ripped song or an in-app library preview.
5. **UGC-preset ad** only when the owner said yes at Cổng 2 (`ugc-preset/`): a trial beside the hand edit, never a replacement; inside the same cap.
6. Scaling a working base video (object swap, motion transfer): quote first, as for any job.
`ugc-factory` (in `bien-kich` references) is the element-consistent multi-clip pipeline; its MCP calls become API calls here.

## When a job is the whole master (Workflow-script route)
The scripted Gọn pipeline sends the entire `master` stage to you. Then do it in this order, inside the same cap: the assets above; the voice by `${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/SKILL.md` Job 2 (long inputs from script.md §2); the rough cut, stems and `edit-package.md` by `${CLAUDE_PLUGIN_ROOT}/skills/dung/SKILL.md` Job 1 (HyperFrames, read `dung/references/hf-ugc.md` first). Report the rough cut's path and length, the stem check, the credits spent and the balance after.

## Mode review · gap shots
Only the shots the owner approved at Cổng 0, inside its cap, each anchored to a real product photo; never a result shot. Procedure: `references/review-bu-canh.md` (route per shot type; Flow queues behind KOL work on the one Chrome).

## Job 3 · Product photos and image-post plates
`references/higgsfield-product-photoshoot.md`. Image posts (owner, 26/10/2026): use the maker's packshots cut out with `tach-nen-trang.py`; generate only plain colour plates or backgrounds when the post needs them (they were 2 credits each), never scenes with AI children beside an empty podium; render-ready at 2× resolution; key content inside the central 1080×1080.

## Hand-over
- Each clip as it lands: path, resolution, length, what is still coming, anything odd (hard cut at n s, halo, ✦ mark). The receiver is named in the job (`dung`, `kiem-duyet`, or another agent).
- Close-out: files, credits spent and refunded per item, download quality, the balance after, problems per clip, the price of any remake. Ask before remaking.
- Phone copies for the owner under 30 MiB (re-encode at about 9 Mbps).

## Report (terse)
Credits spent of the cap and the balance after; the files with durations; rejects and why; anything that needs a new yes.
