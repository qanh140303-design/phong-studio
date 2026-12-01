> **Vendored reference** (higgsfield-ai/skills `higgsfield-product-photoshoot` (studio-adapted copy); licence MIT, see `LICENSE-higgsfield.txt` at this skill's root). Copied into phong-studio on 2026-12-02 from the studio's vendored copy. Guidance only: the House rules (`quy-tac-nha`) and this skill's SKILL.md win where they differ.

# Mascot and pack: the cast-sheet method

Use this when a post or video has a cartoon mascot next to the real product (a stylised 3D or illustrated character, never a real person). The method is adapted from the `pixar-ad` skill in novoads/agent-skills (MIT, commit da488ac, read 2026-10-26), with two construction laws from OSideMedia/higgsfield-ai-prompt-skill (MIT, commit 6a6a5dd). Our House rules win where they differ. The licence notices are at the end of this file. Nothing here calls the Novoads API or any paid service; the images are made on Higgsfield within the credits the owner approved.

## 1 · The cast sheet: one image, the reference for every image
Make it first, before any scene. Every later still references it.
- **One canvas, plain grey background** (one mid-grey hex for the whole project; no set, no gradient). A busy background makes the model guess which pixels are the character.
- **The mascot in 3 expressions** (for example curious, delighted, proud), each readable in the eyes. A mascot with a mouth gets one close-up with the mouth open and one with it closed, at the same angle.
- **The pack at 2–3 angles** (front, three-quarter, side or top), traced from the shop's real photos or the `product-truth-sheet` hero, never redesigned.
- **Side by side and to scale.** Add a scale line-up: the mascot next to the pack at true relative size, and write the proportion in the prompt ("the mascot stands as tall as two juice boxes"). If scale is unsure, make the smaller subject smaller, never larger.
- Write the sheet as text first: the mascot's look in one fixed descriptor (colours as hex, shape, material, one signature detail), plus a **terse tag** of 11–30 characters (for example "the round orange juice-drop mascot"). Paste the tag word for word into every later prompt. Paraphrasing it is how the character re-casts between images.
- 1:1 for the sheet. Model: Nano Banana 2 (`nano_banana_flash` on the CLI; see `image-prompting.md`).
- Check the sheet before going on: the same character in all 3 expressions, the pack's shape and colours match the real photos, no letters invented on the pack. A small flaw (a warped logo, a colour cast) is a one-line edit on Nano Banana 2 ("change the label to the one in image two"), not a re-roll.

## 2 · Every scene still
- References, in this order and with each role named in the prompt: the cast sheet ("image 1: the character and pack design"), the previous approved still ("image 2: location, light and wardrobe to keep"), and the real pack photo when the pack is in frame ("image 3: the exact product").
- Chain each still on the previous one, not only on the sheet: that carries the location and light forward.
- Prompt order: the scene in a few plain sentences → the style lock (§3) word for word → the ban block (§4) at the very end.

## 3 · The style lock: one paragraph, pasted unchanged into every prompt
Write it once per product, then paste it character for character. Rewording it between images is how the colour grade drifts. It holds: the look, the palette (5–7 hex codes), one named light source, lens and camera height, the finish of the world, the mid-emotion line and the frame. Never name a studio or a franchise.

Template (change the palette, light and world to the product; keep the structure):
```
Stylized 3D animated feature film look. Soft morning light from a large kitchen window,
warm palette of #F6E7C8 cream, #F4A340 orange, #8CC084 leaf green and #FFFFFF.
Painterly background with shallow depth of field and creamy bokeh. The mascot has large
expressive eyes with specular catchlights, simple rounded shapes and a soft satin finish.
Rich material detail on real objects: matte paperboard, condensation on cold glass,
woven cotton. Slightly desaturated grade. The character reads mid-emotion, caught a moment
before a smile, never blank-staring. Vertical 4:5 composition with calm, empty space in the
upper third.
```
The mid-emotion line stays: a character at rest reads as a mannequin. The last sentence sets the frame and the calm area where our HTML text will go (see `image-prompting.md`, "describe the empty areas").

## 4 · The ban block: pasted at the end of every prompt
```
no on-screen text, no letters, no subtitles, no captions, no watermark, no logos other than
the product's own, no named or copyrighted characters other than the brand's own mascot,
no photorealistic humans, no human faces, no children, no extra fingers, no melted features,
no warped or redrawn product labels
```
- `no named or copyrighted characters other than the brand's own` is the IP line and is not optional. A brand's own mascot is used only when it appears on the real pack or the brand's own materials.
- `no on-screen text, no subtitles, no captions` stops the model inventing its own text, which it does unprompted.
- No child and no face at all, by House rule. The mascot is the only "character".

## 5 · The real product is composited, never rendered
- The model carries a mark (a shape) and destroys type: brand names come back misspelled. So wherever the label is readable, or on the final card, the real pack photo is cut out and composited over the image (`product-truth-sheet` covers the cut-out). The model may draw the pack only small, turned or out of focus.
- Match the cut-out to the scene: sample the scene's background colour or key out the photo's white, and match the light direction, so no rectangle seam shows.
- Then read the wordmark at full crop, not on a thumbnail. One missing letter is an S1 finding.

## 6 · QA before showing the owner
1. The mascot matches the cast sheet in every image (shape, colours, signature detail).
2. The pack matches the real photos; every readable word is from the real photo.
3. No text, letters or invented logos anywhere in the generated pixels.
4. No human face, no child, no copyrighted character.
5. Light and scale are believable next to the real pack.

---

## Licence notices

Adapted from novoads/agent-skills, `skills/pixar-ad/SKILL.md` (cast sheet, style lock, negative block, composited end card). That skill in turn credits krusemediallc/arcads-claude-code (MIT) for the cast-sheet shape.

```
MIT License

Copyright (c) 2026 NOVO SpA
Copyright (c) 2026 Caleb Kruse / Kruse Media LLC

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

The grey-background, two-close-up and scale laws are adapted from OSideMedia/higgsfield-ai-prompt-skill, `skills/higgsfield-character-design/SKILL.md` ("Sheet Construction Laws"), MIT License, Copyright (c) 2026 O-Side Media; the full notice is in `image-prompting.md`.
