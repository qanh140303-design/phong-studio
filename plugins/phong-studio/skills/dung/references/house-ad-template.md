> **Adapted for phong-studio (2026-12-02)** from the studio's reference `house-ad-template.md` (written for the studio from the owner's own ad). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

> **Local note (2026-10-20):** two positions here are outdated. (1) The disclaimer no longer sits in the small top-120 slot: it is a warning card at caption size or larger, contrasting, inside the safe box, read at normal speed and loudness (House rule 2, Luật Quảng cáo Art. 19.2). (2) On TikTok, hook and CTA blocks keep a 660 px bottom margin (TikTok's own safe-zone template). Your platform manual gives the exact positions.

# House ad template (vertical 9:16, ~30 s)

A proven layout and motion system taken from the owner's finished HyperFrames ad
(that file isn't on this PC). Start from the skeleton in `${CLAUDE_PLUGIN_ROOT}/templates/bo-cong-cu/`; the recipes below are the reference.
It is a **style and structure reference only**. Its copy speaks in a shop owner's voice, which an affiliate partner must never do.

## Canvas
- 1080 × 1920, 30 fps. Composition root: `data-width="1080" data-height="1920"`. Authoring skill: `general-video`.
- Picture: one stitched footage track (`<video>` muted, full-bleed `object-fit: cover`) + one voice/music track, with all text as HyperFrames overlays above them.

## Beat map (31 s reference; scale the times to the script)

| Time | Beat | What's on screen |
|---|---|---|
| 0–4 s | Hook | Hook line pops in word by word (88 px); the key word is blown up (~250 px, accent color) with an icon; a pill-shaped question tag. Exits upward at ~3.8 s. |
| 4–12 s | Problem ×3 | Three "pain chips" in sequence, top-left, numbered 1/3 · 2/3 · 3/3, each about 2–3 s. |
| 12–17 s | Solution reveal | Product name card (top right) over the hero shot. |
| 17–20 s | Demo | Two chips: how it's used + the sensory detail (format, taste, texture). |
| 20–22 s | Mechanism | Two stacked cards explaining *how* it works (compliant wording only). |
| 22–27 s | Proof | Certification seals pop in, a star-rating card, and a sold-count number that counts up. |
| 27–31 s | CTA | Ask pill → CTA card (accent background, big action line, icon pulse) → offer line. The disclaimer is pinned at the top for the whole CTA (regulated products). |

## Layout zones (keep clear of TikTok/Reels buttons and bottom UI)
| Element | Position |
|---|---|
| Subtitles | `left: 70px; right: 150px; bottom: 500px`, centered, `max-width: 860px` |
| Hook block | `left: 70px; right: 110px; bottom: 470px` |
| Chips (problem/demo/mechanism) | `left: 60px; top: 190px` |
| Product card | `right: 40px; top: 260px; width: 320px` |
| Proof stack | `left: 60px; top: 880px; width: 560px` |
| CTA block | `left: 60px; right: 140px; bottom: 420px` |
| Disclaimer | `left: 60px; right: 60px; top: 120px`, centered |
| Legibility scrims | bottom gradient 1100 px tall during the hook, 760 px under subtitles (ink at 0 → 0.55–0.8 alpha) |

## Type
- **Be Vietnam Pro** 600/800 from **local font files split by subset** (vietnamese / latin-ext / latin), so Vietnamese diacritics always render. Copy the `@font-face` blocks and `assets/fonts/` from the reference project.
- Subtitles: 800 weight, 64 px, line-height 1.18, near-white `#fffdf8`, a 3–4 px dark outline built from stacked `text-shadow`, and 1–3 key words per chunk in the accent color. `text-wrap: balance`.
- Size scale: hook 88 · key word ~250 · chips 50 · mechanism 44 · CTA main 72 · CTA sub 34 · offer 30 · disclaimer 26 px.

## Palette
Pull 3–4 colors from the **product label** (the reference used mustard / amber / cream from the packaging) or from the store's brand tokens. Define them as CSS variables (`--accent`, `--ink`, `--cream`, `--paper`) and use only those.

## Motion (GSAP, one paused timeline)
| Element | From → to | Duration / ease |
|---|---|---|
| Hook words | `{y: 50, opacity: 0, scale: 0.85}` → rest | 0.32 s `back.out(2.2)`, stagger 0.2 |
| Key word | `{scale: 2.4, opacity: 0}` → rest, then a 1.06 pulse | 0.42 s `back.out(1.8)` |
| Chips in / out | `{x: -80, opacity: 0, scale: 0.9}` → rest; out `{x: -60, opacity: 0}` | 0.42 s `back.out(1.8)` / 0.25 s `power2.in` |
| Cards | `{x: 90 (or y: 80), opacity: 0, scale: 0.92}` → rest | 0.5 s `back.out(1.6)` |
| Seals | `{scale: 0, rotation: -30}` → rest | 0.45 s `back.out(2.2)`, stagger 0.25 |
| Number count-up | tween `n` 0 → value, write it to the element `onUpdate` | 1.3 s `power2.out` |
| Subtitle chunk | `{y: 26, scale: 0.9, opacity: 0}` → rest, at each chunk's `data-start` | 0.22 s `back.out(2)` |

## Subtitle chunking
- 0.9–3.1 s per chunk, ≤ 45 characters, cut at natural phrase breaks, digits not words.
- Every chunk is its own `.sub.clip` with `data-start` / `data-duration` timed to the voiceover.
