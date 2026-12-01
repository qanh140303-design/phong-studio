# Filling review gaps with Flow or Higgsfield (stage `gap-shots`, mode `review`)

A faceless review is the owner's own footage. You generate only the shots he approved at **Cổng 0 · Tài nguyên** ("Dựng bằng Flow" or "Dựng bằng Higgsfield", per shot), after **Cổng 2**, inside the cap written in the brief. Design: `${CLAUDE_PLUGIN_ROOT}/skills/phong/references/review.md`. Your usual rules hold (`san-xuat-hinh/SKILL.md` "Before any spend", `higgsfield-api.md`, `flow-browser`); this file adds what is special to reviews.

**Read:** the brief (`## Review (quyết định của owner)`: the route and cap per shot); `kich-ban/shot-list.json` (each gap's `mo_ta`, `giay`, `loai`); `tai-nguyen.json` → `khop` (the gaps and their estimates); `kich-ban/script.md` (the line over each gap shot); the owner's photos in `tai-nguyen/` and the official packshots in `nghien-cuu/photos/`; a contact sheet of his footage next to the gap (`tai-nguyen/_contact/`), so your shot matches his light and table.

## Never
- a `ket-qua-that` shot, a before/after, a health, beauty or body result, or any frame that shows the product doing what nobody filmed it doing;
- a face, a person, another brand, on-screen text, a redrawn label;
- a shot the owner didn't approve at Cổng 0, a spend over the cap, a regeneration beyond the one retake per shot inside the cap.
`bao-bi` and `gia-cta` are never generated (labels garble; the price card is built in the edit). `tai_nguyen.py khop` already refuses those routes.

## Anchor every shot to a real photo
1. Pick the anchor: the owner's own photo closest in angle and light to his footage around the gap; else the official packshot. A photo with the sealed pack for `mo-hop`, his close-up for `can-chat-lieu`, a product-in-hand photo for `hook`.
2. It is the **start frame** (Flow "Khung hình"; Higgsfield image-to-video), never just a loose reference: the first frame is then the real product.
3. Every prompt carries the lock sentence: "The product is exactly the one in the start frame: same colour, label, shape, size and parts; its label text stays exactly as in the photo." Plus: "adult hands only, no face, no person, no other brand, no on-screen text", one action, one camera position, and what must NOT be in frame (`flow-browser` prompt lines).
4. When the label would have to move or turn, frame it partly out of shot ("label partly cut off by the frame edge") and let `dung` cover the rest with the real packshot chip.

## Route per shot type
| Shot type | First choice | Why | Second choice |
|---|---|---|---|
| `hook` (product hero) | Higgsfield: Kling std 720p 5 s from the anchor, "slow push-in" or "slow orbit" | keeps the photo's pixels, little motion, no Chrome needed | Flow Khung hình when hands must act |
| `mo-hop` | Flow: Omni 1.2 Flash, Khung hình from the sealed-pack photo, hands open it | Flow handles hands and objects well (KOL runs, 27/11–02/12) | Higgsfield Kling from the same frame |
| `can-chat-lieu` | Higgsfield: Kling std from his close-up, "slow push-in, the texture does not change" | minimal motion keeps texture true; Omni morphs food (noodles into gel strands, `flow-ui.md` §9) | photo motion in the edit (0 credits) |
| `dang-dung` | Flow: Omni Khung hình, one step of the label's instructions per clip | hands, pouring, stirring | Higgsfield Kling |
| `b-roll` | Flow: a Nano Banana 2.1 still (0 credits) animated with photo motion in the edit, or an Omni clip | cheapest; no product needed | Higgsfield |
Estimates the owner saw (`tai_nguyen.py`): Flow 24 credits per shot (one 8 s Omni clip; the start image 0), cap 48 with one retake; Higgsfield about 10 credits for up to 5 s (Seedream 5.5 edit 1.5 + Kling std 5 s × 1.7), 18.5 for up to 10 s, cap ×2, about US$0.0625 a credit. Prices: `flow-browser/references/flow-ui.md` §3, `higgsfield-api.md` "Limits and prices seen". The exact quote (Higgsfield quote call; Flow settings chip before each submit) is what you hold to the cap.

## Flow: the single Chrome lane, behind KOL
- One Chrome automation at a time, ever: `python -X utf8 "${CLAUDE_PLUGIN_ROOT}/scripts/flow-worker/flow-worker.py" dang-chay` must print `none`.
- **KOL first.** Start a review Flow job only when no KOL `flow-clips` job is running or ready on the board (`board.py status --json`, `board.py next --json`). Otherwise tell the conductor "chờ Chrome sau KOL" and wait; your Higgsfield shots of the same product may go ahead meanwhile (no Chrome).
- Use the worker procedure of `flow-browser` (spec file, `mau-job.txt`, `chay`, `theo-doi`): mode Khung hình, 9:16, Omni 1.2 Flash, 8 s, 720p "Kích thước gốc", one prompt line per clip (no newline), 40–60 s between submits. The owner's "Dựng bằng Flow" covers Flow's "Quyền sử dụng hình ảnh này" for his product photos and the official packshots (`review.md`, decision 4); any other image: stop and ask.
- You use 4–6 s of each 8 s clip: Omni often hard-cuts near 1 s or 4–5 s; find the clean seconds with `select='gt(scene,0.08)'` (`flow-ui.md` §9).

## Higgsfield: through the API client
`higgsfield-api.md` in full: quote each call exactly, read the balance first, keep the running total in `kich-ban/take-log.md`, stop before the cap. Order: (1) only if the anchor isn't 9:16, a Seedream 5.5 edit that extends or cleans the background and never touches the product; (2) Kling std 720p image-to-video, 5 s (10 s only when the shot is longer than 5 s), with a motion-only prompt ("slow push-in; the product does not change; no new objects, no text, no hands unless stated").

## Take QA (every clip, before hand-over)
6–9 frames per clip at full size, side by side with the anchor photo: colour, label (unchanged or out of frame), shape, size against the hand, number of parts; hands (fingers, no extra forearm, no splayed palm); no face, no person, no other brand, no gibberish text; hard cuts. Reject → one retake inside the cap with the fix sentence added; still wrong → stop and report the shot as unfilled (the owner can film it or drop it), never a third try without a new yes.

## Hand-over
- Save each kept clip as `san-pham/<slug>/tai-nguyen/_ai/<shot>-<flow|higgsfield>-v<N>.mp4` (the name tells `tai_nguyen.py` its source), then tag only its usable seconds: `python -X utf8 "${CLAUDE_PLUGIN_ROOT}/scripts/tai_nguyen.py" tag <slug> _ai/<file> <loai> --doan <from>-<to>`, and run `tai_nguyen.py khop <slug>`: the gap should now be matched with source `flow` or `higgsfield`.
- Take log row per call: shot, route, model, anchor photo, prompt, credits, keep or reject and why.
- To `dung`: the files with their usable seconds and anchors. Flow watermark removed by `scripts/kol/hau-ky/xoa_wm.py` in the edit.
- Report (terse): credits spent of the cap and the balance after; per shot kept / rejected / unfilled; anything that needs a new yes.
