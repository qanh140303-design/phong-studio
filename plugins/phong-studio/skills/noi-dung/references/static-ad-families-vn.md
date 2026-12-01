> **Adapted for phong-studio (2026-12-02)** from the studio's team excerpt `static-ad-families-vn.md` (sources credited inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Static ads and image posts: families, funnel stages, layouts, naming

For noi-dung when it plans image posts or carousels (`carousel-copy-vn`) or a set of statics the owner may boost. Read with `carousel-copy-vn/references/meta-ads.md` (Meta and Vietnamese rules); where they differ, meta-ads.md and the House rules win.

Sources:
- **fog-agents static-ads-builder** by swanbase (tns-research/fog-agents, `agents/static-ads-builder/skills/brief-strategy` and `skills/visual-styles/REGISTRY.md`, commit bd2e674, Apache-2.0). Built on the Founders Growth Agent Stack by swanbase (https://swanbase.co · https://fog-agents.com). Excerpted and adapted: §1–§4.
- **Static-Ads** by keith-wohnv (keith-wohnv/Static-Ads, `.claude/skills/ad-copy-builder/references/csv-format.md`, commit 8d270f6, MIT). Excerpted and adapted: §5.
Their render scripts (fal, Gemini, Firecrawl, paid keys) are not used.

## 1 · Ad families, not ad variants
Meta's delivery uses the creative itself to find the audience: an ad reaches the people who react to it. So a set of near-identical ads reaches one audience, and a set of genuinely different ones reaches several.
- A **variant** changes one element (a new hook line on the same video, a colour swap, a resize). Our `variants` stage makes hook variants on purpose, to test hooks: that is the right tool for that job.
- A **family** is a different execution of the same product: a different angle, a different layout and a different visual register (a typographic card, a product hero, a real-photo UGC frame, a step-by-step). When the owner asks for "a few image posts to test", make a family, never three resizes or three colourways.
- No angle used twice in one set. Vary the camera height and angle, the light, the setting (home, outdoors, plain studio) and the distance (wide, medium, close-up) across the set.
- **The surprise test** for the set: if someone who has seen a thousand ads in this category scrolled past all of them, would at least one in three make them stop? If not, push the most ordinary one further (a specific sensory detail, a broken category habit).

## 2 · Funnel stages
| Stage | Who sees it | What the post must give them | CTA |
|---|---|---|---|
| **TOFU** (cold) | People who don't know the product, often not the need | One idea or feeling, a strong image or hook, no specs, no price | none, or a soft "xem thêm" |
| **MOFU** (considering) | People comparing or hesitating | Reasons to believe: how it is made, what is in it (from the label), a real review, why this one | soft |
| **BOFU** (ready) | People who clicked, saved or asked the price | The offer, trust (delivery, returns, the shop's rating), one clear action | one CTA only |

- Never put "Mua ngay" or a price on a TOFU post. Never run TOFU fluff at people who already asked "giá bao nhiêu".
- Urgency and scarcity only when true and dated by the shop (House rules).
- For our affiliate posts the link goes in the post text or the pinned comment, never in the image, and only the owner's link word for word (or `[LINK]`).

## 3 · Named angles (pick one per post; record it)
**TOFU:** Anti-category (break one habit the whole category follows, without naming a rival) · Specific ritual (one precise everyday moment) · Wrong answer (state the common belief, turn it in the subline) · Origin number (one real, specific number from the label or the maker) · Quiet flex (precise detail, no superlatives, no "!") · Parallel (compare to something the viewer already treats as non-negotiable) · Insider (talk to those who know the category well) · Quiet confession (admit a deliberate limit as a sign of care).
**MOFU:** Process reveal (one step the category skips) · False choice collapse (show that an assumed trade-off doesn't hold, e.g. tiện vs. sạch) · Skeptic disarm (answer "nghe hơi khó tin" head-on) · Selection proof (inputs vs. what was kept, only if the maker states it) · Expert voice (a named, real qualification only; never "bác sĩ khuyên dùng" without proof) · Comparison without a competitor (against a habit, never a named brand).
**BOFU:** Easy first step (make the first purchase feel small) · Specific social proof (a real, countable number from the shop page, not a percentage) · Cost reframe (price per day or per box against something they already buy) · Guarantee as headline (the shop's real return or delivery promise) · Absence cost (what happens the day it runs out) · Micro-commitment (a tiny first ask).

Every angle is grounded in `product-facts.md`, the shop page or the research. Never invent a number, a quote or a study.

## 4 · Layouts (built by dung in `carousel-still`, real HTML text over real photos)
| Layout | Stage | One line |
|---|---|---|
| UGC text overlay | TOFU, MOFU | Lo-fi real photo with one bold, benefit-first line in the top zone |
| Meme-style static | TOFU | Problem-first typographic card; the text is the visual, no product |
| Bold statement | TOFU | One short, provocative line fills the frame; identity or habit interrupt |
| Hybrid 2D/3D | TOFU, MOFU | Flat graphic panels fused with the real product photo crossing the edge |
| Three benefits card | TOFU, MOFU | Product photo plus three label-backed benefits with icons or ticks |
| Myth vs. fact | TOFU, MOFU | Muted common belief vs. bright corrective fact, with the product (no health myths) |
| Flowchart decision | TOFU, MOFU | A yes/no path that ends at the situation the product fits |
| Ingredient / origin strip | MOFU | Raw ingredient or origin on one side, the product on the other |
| Feature callout with arrows | MOFU | Product photo with arrows to real features or label facts |
| Us vs. them | MOFU | Our product vs. a **generic habit**, never a named or recognisable rival (see the warning below) |
| Crossed-out problems | MOFU, BOFU | 3–5 everyday hassles struck through, the product as the answer below |
| Social proof card | MOFU, BOFU | A **real** public review quote with its source, no name or photo of the reviewer, no star graphic (carousel-copy-vn rules) |
| Benefit timeline | MOFU, BOFU | Moments along a day or a week (no promised results in a fixed time) |
| Mini landing page | MOFU, BOFU | Headline, product, benefits, proof and CTA stacked in one card |
| Cost reframe card | BOFU | Price per box or per day against a familiar spend |

Left out on purpose: fake interface styles (reply-to-comment, testimonial screenshot, fake chat or notes screens) and before/after splits. They imitate a real person or show a result we cannot prove.

**Comparative ads in Vietnam:** Luật Quảng cáo (Article 8, clause 11 of the 2012 text; check the 2025 consolidated text before a big spend) forbids ads that compare our product's price, quality or effect directly with another company's product of the same kind. Us vs. them and comparison-without-a-competitor therefore compare with a habit or a generic category behaviour, never a brand, pack or shop the viewer could recognise.

**Tired formats (flag them in a set):** generic lifestyle stock look, polished "5-star review" graphics, "freeship" as the main hook, countdown timers and fake urgency, several CTAs in one post.

## 5 · Naming and the bulk-upload CSV (only when the owner asks)
The team never posts or uploads; the owner does. When the owner wants to boost or run a batch through Ads Manager, deliver names and a CSV he can import himself.
- **Campaign:** `{Brand} — {Tháng} {Năm} — {Mục tiêu}`, e.g. `Lotte Organic — 10 2026 — Traffic`.
- **Ad set:** `{Audience} — {Age} — {Stage}`, e.g. `Bố mẹ 25-40 — Cold — TOFU`. Supplement or "nutrition" products: age 18+ (meta-ads.md §5).
- **Ad:** `{BRAND}_{layout}_{ANGLE}_V{batch}`, e.g. `LOTTE_three-benefits_ORIGIN-NUMBER_V1`. One ad per concept; the 4:5 and 9:16 files hang on the same ad.
- **CSV columns:** `Campaign Name, Ad Set Name, Ad Name, Primary Text, Headline, Description, Call to Action, Website URL, Image File Name (4x5), Image File Name (9x16), Hook Type, Layout, Batch ID`. The last three are for our tracking; Ads Manager ignores them.
- **Website URL:** the owner's link exactly as sent, or `[LINK]`. Never append UTM parameters or build a code: that changes the link (House rules).
- **Call to Action:** one of Meta's fixed values, e.g. `LEARN_MORE` for TOFU, `SHOP_NOW` for BOFU.
- **Lengths:** hook inside the first 125 characters of the primary text; headline about 27 characters on Facebook, 40 on Instagram (meta-ads.md §3).
- **Before import:** no empty required cells, file names match the files, every CTA is a valid value, Advantage+ enhancements are off (meta-ads.md §4), and the batch is created **paused** for the owner to review.

---
Notices. fog-agents: Copyright 2026 swanbase, Apache License 2.0 (http://www.apache.org/licenses/LICENSE-2.0); "Built on the Founders Growth Agent Stack by swanbase (https://swanbase.co · https://fog-agents.com)." Changes: shortened, translated into our flow, Vietnamese law and House rules added, fake-UI and before/after layouts removed. Static-Ads: Copyright (c) 2026 keith-wohnv, MIT License (https://github.com/keith-wohnv/Static-Ads/blob/main/LICENSE); naming and CSV columns adapted, UTM step removed.
