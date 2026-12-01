> **Vendored reference** (higgsfield-ai/skills `higgsfield-product-photoshoot` (studio-adapted copy); licence MIT, see `LICENSE-higgsfield.txt` at this skill's root). Copied into phong-studio on 2026-12-02 from the studio's vendored copy. Guidance only: the House rules (`quy-tac-nha`) and this skill's SKILL.md win where they differ.

# Higgsfield image prompting: which model, how to prompt, which presets

A short excerpt for bien-kich's still images. Sources, all read 2026-10-26: higgsfield-ai/skills `higgsfield-generate/references/model-catalog.md` (MIT, commit f83af0b); OSideMedia/higgsfield-ai-prompt-skill `image-models.md`, `skills/higgsfield-style`, `skills/higgsfield-apps` and `skills/higgsfield-character-design` (MIT, commit 6a6a5dd); Google's official Nano Banana prompting guides (links at the end). House rules in `../SKILL.md` win over everything here. Model names and credit costs change: confirm with `higgsfield model list --json` or the MCP `models_explore` before a quote.

## 1 · Which model for which job
| Job | Model | Why |
|---|---|---|
| Product photos, lifestyle scenes, carousels, ad packs | `higgsfield product-photoshoot` (runs GPT Image 2) | The backend writes the prompt; this skill's default |
| Mascot, cartoon or illustrated character, cast sheet | **Nano Banana 2** (`nano_banana_flash` on the CLI) | The catalog's pick for character and cartoon work; holds its input images best, so it is also the model for one-line fixes |
| Fixing one detail on a good image (logo, colour cast) | Nano Banana 2 | "change the label to the one in image two" instead of a re-roll |
| Faces, character sheets of people, face edits | Seedream 5.0 Pro (`seedream_v5_pro`) | Up to 10 references. We show no faces (House rule), so we rarely need it |
| Typography and on-image text | GPT Image 2.5 (`gpt_image_2_5`) | Best text rendering. **We don't use it for text**: our text is HTML overlaid later |
| Vectors, icons, flat brand marks | Recraft V4.1 (`--model_type vector`) | Clean vector-style graphics |
| Empty locations, backgrounds with no people | Soul Location, or Soul Cinema for film-grade light | Nano Banana makes locations too clean and symmetrical |
| Cheap drafts before the real run | Nano Banana 2 Lite (1k only) or Z Image | Iterate the idea, not the final |

- **CLI id trap:** on the CLI, `--model nano_banana_2` runs **Nano Banana Pro** (dearer). For Nano Banana 2 use `nano_banana_flash`. On the MCP, `nano_banana_2` is Nano Banana 2.
- Nano Banana Pro only when the owner names it or a brief is very complex (it reasons first, takes up to 14 references, costs more).
- Soul style presets (`higgsfield preset list soul-v2`, then `--style_id`) do not combine with an image reference, so they don't fit product work.
- All Nano Banana output carries an invisible SynthID watermark and C2PA credentials. That is fine; it doesn't replace the owner's AI label.

## 2 · Nano Banana prompt rules
From Google's guides, adapted to our flow.
1. **Describe the scene; don't list keywords.** A short narrative paragraph beats a list of adjectives. Order that works: subject → composition → action → location → style → camera and light.
2. **Name each reference's role.** "Image 1 is the character and pack design sheet. Image 2 sets the location and light. Image 3 is the exact product: keep its shape, colours and label unchanged." Never leave the model to guess what a reference is for. The pack photo goes in as an object reference, not as a style reference.
3. **Describe the empty areas positively** (Google calls these "semantic negative prompts"). Instead of "no clutter, no text in the top", write "the upper third is a calm, empty wall of soft cream plaster with nothing on it". The calm area is where our HTML text goes, so ask for it in words that describe what is there. Keep the House-rule ban line at the end anyway ("no text, no letters, …"): it is cheap insurance, but the positive description does the real work.
4. **Be hyper-specific about what matters.** Name the identifying details of the pack (cap shape, colour bands, the window on the box) and the materials: 2–4 properties per surface (base, roughness, one imperfection, edge), for example "matte paperboard carton with soft rounded edges and a light film of condensation". Without them, products get a plastic sheen.
5. **One style anchor.** One main style token plus one or two supporting ones. Ten adjectives dilute to generic. The word "cinematic" adds nothing; name the lens or the light instead ("shallow depth of field, warm highlights, cool shadows").
6. **Palette as hex codes**, 5–7 of them, pasted in the style lock (see `mascot-cast-sheet.md`). Don't describe colours in prose.
7. **Control the camera** with photo language: "three-quarter overhead angle", "macro shot", "50 mm, eye level with the table".
8. **Generate wider, then crop.** Ask for a little more room than the final frame needs (for example 4:5 with the product in the central area and extra space all round, or 1:1 for a Facebook Feed carousel card that must survive a 1:1 crop) and crop to 1080×1350 or 1080×1080 in the edit. Edges are where models put artefacts, and the crop gives the layout freedom. When editing, Nano Banana keeps the input's ratio and adopts the ratio of the last image given; say "Do not change the input aspect ratio" if it drifts.
9. **Iterate in small steps.** "Keep everything the same, but make the light warmer." After many edits a character can drift: start a new session from the cast sheet and the full descriptor.
10. **Ask for one image when you want one.** Nano Banana Pro tends to return a 4-view sheet when asked for a character; write "one single composition" for a scene. Ask for the sheet only when you want the sheet.
11. **Plastic look fix:** a trailing line such as "light atmospheric haze, subtle film grain, deep shadows" moves texture toward photographic.
12. **Locations:** describe the location in words rather than as an image reference; give it one anchor object ("the mascot stands left of the fruit bowl"); prefer a three-quarter angle to a straight-on front view.

Small text, fine details and data in diagrams can come out wrong on every Nano Banana tier, which is one more reason the model draws no text for us.

## 3 · Higgsfield apps and presets worth knowing
Browsing the catalogs costs nothing. **Running a preset or app spends credits** (`execute_preset` on the MCP, or the app's Generate button), so it needs a quote and the owner's approval like any other job. Browsing never counts as approval.
- **Product-shot catalog:** MCP `get_presets` with `source: "marketing_studio"`, `category: "product-shot"`. Ready-made product scenes; check that the result draws no text and keeps the pack true.
- **Apps for products:** Packshot (clean product photography), Giant Product (the product at epic scale in a scene), Macro Scene (extreme close-up showcase), Fridge Ad (fridge reveal).
- **Apps for a mascot or a stylised look:** 3D Render (an image redone in a 3D style), 3D Figure (a figurine or toy version).
- Marketing Studio's DTC ad formats (headline, bullet points, us-vs-them) draw text into the image, so they don't fit our flow.
- Use an app when the job is one well-defined click (a packshot); write the prompt yourself when you need control over every element (a mascot scene with the cast sheet).

## Sources
- higgsfield-ai/skills, `higgsfield-generate/references/model-catalog.md`: https://github.com/higgsfield-ai/skills (MIT, Copyright (c) 2026 Higgsfield AI; the full notice is in `../LICENSE`).
- OSideMedia/higgsfield-ai-prompt-skill, `image-models.md` ("Routing by Asset Class", Nano Banana family), `skills/higgsfield-style` ("Style Best Practices", "CGI Material Contract"), `skills/higgsfield-apps` ("Product & Commercial", "Animation & Effects"), `skills/higgsfield-character-design` ("Style Sheet", "Sheet Construction Laws"): https://github.com/OSideMedia/higgsfield-ai-prompt-skill
- Google, "Nano Banana image generation", prompting guide and strategies: https://ai.google.dev/gemini-api/docs/generate-content/image-generation and https://ai.google.dev/gemini-api/docs/image-generation
- Google Developers Blog, "How to prompt Gemini 2.5 Flash Image Generation for the best results" (2025-08-28): https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/
- Higgsfield MCP server instructions (product-shot catalog route; browsing never authorises `execute_preset`).

```
MIT License

Copyright (c) 2026 O-Side Media

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
