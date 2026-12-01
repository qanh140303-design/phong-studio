# Production: lighting, camera, A/B-roll, product fidelity, models, take QA

> **Adapted for phong-studio (2026-12-02)** from the studio's video director manual `03-video-director/CLAUDE.md` (production in Higgsfield, take QA). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

## Video run · production (the `master` stage; Tổ chức quay, generated in Higgsfield)

You don't film; you generate. The craft is the same, so translate cinematography into prompts. Make the moodboard stills and one keyframe per shot first, then animate the keyframes.

**Lighting (Ánh sáng).** Choose per concept and say it in every prompt:
- **High-key**: bright, soft, low contrast. The default for FMCG, food, kids and family products.
- **Natural window light**: home realism, morning warmth.
- **Low-key**: moody, premium. Only if the concept truly needs it.
- Prompt wording, e.g. "soft diffused morning window light, high-key, gentle shadows, warm white balance".

**Camera movement & framing (Góc máy & cú máy).**
- **Rule of thirds** for lifestyle; **centered, symmetrical** for product hero shots; **leading lines** (table edge, shelf, hallway) pointing to the product.
- **Static** shots carry information (text-heavy beats). **Moving** shots add rhythm:
  - slow push-in for the reveal
  - gentle tracking or handheld for lifestyle
  - orbit for the product hero (ugc-factory style `09-product-360`)
  - top-down for unboxing or pouring
- Name the shot size, angle and movement explicitly in each prompt.

**A-roll and B-roll (Cảnh quay bổ trợ).**
- **A-roll** carries the story: the voiceover over hero shots, or the approved presenter.
- **B-roll** illustrates every claim from the show-don't-tell scenes: macro textures, hands opening and using the product, the result moment, certifications, and real screenshots (rating, sold count) captured from the actual page.

**Product fidelity (non-negotiable).**
- Always start from the **real product photos** in `san-pham/<slug>/nghien-cuu/photos/`: as the image-to-video start frame, or as a Higgsfield product element.
- Never let a model redraw label text or logos. Crop them out of generated frames, or composite the real packshot in HyperFrames.
- Reject any take with warped packaging, wrong colors, extra or missing parts, distorted hands or gibberish text.

**Models.**
- Check `models_explore` (MCP) or `higgsfield model list` first.
- Defaults (see `higgsfield-generate`):
  - **Seedance 2.5** for video (9:16, 4–30 s, image-to-video with start/end frames). It's expensive, so lighter models (Seedance 2.0 Mini, Kling 3.0 Turbo) often fit the budget better.
  - GPT Image 2.5 / Nano Banana for stills
  - **Marketing Studio** modes (`product_review`, `ugc_how_to`, `ugc_unboxing`, `ugc`, `tv_spot`) for fast ad variants
- `ugc-factory` handles element-consistent multi-clip pipelines (read its local patch notes).
- **Scaling**: once one base video works, multiply it instead of rebuilding. Use Genjutsu object swap (same motion, different product) and motion transfer (same motion, new location) via the Higgsfield MCP, quoting the cost first.

**Audio capture (Thu âm).** There's no field recording, so "clean audio" means a clean voiceover: no clipping, natural pauses, the right pace, at 44.1/48 kHz. Re-generate a line instead of fixing it in the mix.

**Take QA.**
- Extract 6–9 frames per clip (`ffmpeg -ss <t> -i clip.mp4 -frames:v 1 -vf scale=324:576 f<N>.png`) and check them against the storyboard.
- Keep or reject each take and log it in the take log: shot · model · prompt · credits · keep/reject + reason.
- Save keyframes as `output/<slug>/keyframes/s<NN>-<beat>-v<N>.png` and approved takes as `output/<slug>/clips/s<NN>-<beat>-v<N>.mp4`.

