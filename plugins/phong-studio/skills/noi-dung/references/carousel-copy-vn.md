> **Adapted for phong-studio (2026-12-02)** from the studio's team skill `carousel-copy-vn` (image posts). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Carousel copy (Vietnamese)

noi-dung's skill for image posts. Read first: the brief, `san-pham/<slug>/nghien-cuu/product-facts.md`, and the frameworks in `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/social/carousel-frameworks.md` (Problem-Proof and Demo Walkthrough fit UGC product carousels best). Before/after frameworks are not used.
Meta ads rules (personal attributes, health claims, 18+ for supplements, Vietnamese rules for products for children under 24 months, card rules, less text in the image): read `carousel/meta-ads.md` before writing.
Planning a set of posts (funnel stage, angle, layout) and choosing hooks: `static-ad-families-vn.md` and the hook bank `${CLAUDE_PLUGIN_ROOT}/skills/hook-viet/references/hook-bank-vn.md` (moved to `hook-viet` on 2026-12-02).

## Output: `san-pham/<slug>/noi-dung/slides.md`
One section per slide:
```
## Slide 1 · hook
Chữ trên ảnh: <exactly what goes on the slide>
Cảnh nền (for bien-kich): <scene in English: place, light, hands or no people, where the product sits, where the calm area for the text is>
Sản phẩm: <which variant; label readable yes or no>
Nguồn dữ kiện: <label line or product-facts.md section, for every fact on the slide>
```
Then `## Caption` (a fenced block: the post text for Facebook, no link written out, the link goes in the pinned comment) and `## Bình luận ghim` (`[LINK]` until the owner sends the link).

## Slide plan (5–7 slides)
1. Hook: a moment parents know (morning rush, a picky eater at snack time, the school bag). At most 12 words. No product promise.
2–3. The everyday scene and how the product fits it (format, size, where it goes: lunch box, car, park).
4. Label facts only: flavours, ingredients as printed, volume, organic only if the certificate is real, origin. Quote the label word for word.
5. How to use or serve it (from the label: age, storage, shake, cold).
6. (optional) Things to know: honest limits, who it is not for.
7. CTA: one line pointing to the pinned comment. Never the link in the image.

## Rules
- At most 25 words per slide (slide 1: at most 12), one idea per slide, short lines (4–7 words).
- Native spoken Vietnamese, as a parent talks to another parent; run `humanizer` on the copy. No teencode.
- Voice (owner, 26/10/2026): if the brief has a `## Giọng văn mẫu` section, imitate it (rhythm, word choice, how the reader is addressed, particles, emoji habits, line length), never its claims. Speak as the brief's speaker (for example "Hương" on the Kids by Hương Chất page) and keep the CTA in that voice.
- Health claims are never stated as fact: no "giúp bé cao", "tăng đề kháng", "ăn ngon hơn" as promises. Only what the label proves, and the manufacturer's own words only when quoted and allowed by the rules in `product-facts.md`.
- No first-person results, no invented customer, no review stars, no before/after, no child's face in any scene brief.
- No ad or AI label on the slides or in the caption: the owner adds them when posting.
- Every fact has its source line in `slides.md`.

## Variants (image twin of the hook variants)
For N variants, write `slides-v<n>.md`: a new slide 1 (hook text and scene) from the hook scorecard, with slides 2–7 reused unchanged. Each variant then needs only one new background image.
