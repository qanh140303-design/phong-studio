> **Adapted for phong-studio (2026-12-02)** from the studio's reference `effect-style-checklist.md`. Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Effect style checklist (HyperFrames)

Styles seen in saved Instagram reels where Claude edits talking-head clips. None of the creators shared their skill, so these are names and looks only. Use the list to pick or build a HyperFrames effect, then tick it off once a working composition exists.

Sources (memos in `the owner's memo library marketing/`):
- "Seventeen video effects made with Claude - @tenfoldmarc" (items 1-17)
- "Claude slash-command skills for editing reels - @iamajene" (items 18-22)
- "One-line Claude skill that renders reels - @adilet.fndr" (the pipeline ideas at the end)

"Closest card" is the nearest existing card in `style-library/registry.json` (checked 2026-10-26). "Needs cutout" means the speaker has to be separated from the background first (background removal); check which tool is approved before using one.

## @tenfoldmarc: 17 effects

All 17 exist as effect folders in https://github.com/tenfoldmarc/studio-plugin (46 effects in all, found 2026-10-26). It is a paid product ("for buyers of Creator Studio") with no license, so don't copy its code. It is a candidate on the approval page only.

| # | Effect | What it looked like | Closest card | Needs cutout | Done |
|---|---|---|---|---|---|
| 1 | Orbit | Not seen in the sample frames | `kallaway.t1.section.orbit`, `kallaway.t1.stat.orbitstat` | ? | [ ] |
| 2 | Couch wall | A wall of screenshots behind the speaker, with a big caption word ("course") | `kallaway.t1.overview.logowall`, `vox-explainer.t1.section.collage` | Yes | [ ] |
| 3 | UI world | Not seen | none | ? | [ ] |
| 4 | Frame break | Not seen; the name suggests the speaker stepping out of the video frame | none | Yes | [ ] |
| 5 | Digital zoom | A tight punch-in on the speaker with a caption | HyperFrames punch-in (`hyperframes-animation`) | No | [ ] |
| 6 | Phone mockup | Not seen; the name suggests the clip playing inside a phone frame | none | No | [ ] |
| 7 | Checklist | An app-style panel ("Drop your clips") with items over the clip | `kallaway.t1.overview.checklist`, `vox-explainer.t1.overview.checklist` | No | [ ] |
| 8 | Headline wall | Not seen | `vox-explainer.t1.overview.big-type` | ? | [ ] |
| 9 | Zoom-through cut | A blurred, radial zoom used as the cut between two shots | none | No | [ ] |
| 10 | Chart grow | Not seen; the name suggests a chart that grows on screen | `vox-explainer.t1.stat.column-chart`, `kallaway.t1.stat.growtharrow` | No | [ ] |
| 11 | Pull-back reveal | The clip shrinks into a window inside an app UI, revealing the screen around it | none | No | [ ] |
| 12 | Green screen | Not seen; the speaker over a new background | none | Yes | [ ] |
| 13 | Paper cut | Not seen; the name suggests a paper cut-out look | `vox-explainer.t1.section.cutout` | Yes | [ ] |
| 14 | Doodle boil | A white, hand-drawn outline that wobbles around the speaker, plus small doodles (a heart). The creator's favorite | none | Yes | [ ] |
| 15 | Vertigo | Not seen; the name suggests a dolly-zoom (background stretches while the speaker stays the same size) | none | Yes | [ ] |
| 16 | Cover story | Not seen clearly; the name suggests a magazine-cover layout | none | Yes | [ ] |
| 17 | Glass type | Not seen; the name suggests text on a frosted-glass panel | `kallaway.t2.lower-third.glasscard`, `style-templates/left-glass-popout` | No | [ ] |

## @iamajene: 5 slash-command styles

| # | Style | What it looked like (his own descriptions in quotes) | Closest card | Needs cutout | Done |
|---|---|---|---|---|---|
| 18 | Glass explainer reel | A dotted, glowing-particle backdrop behind the content | `kallaway.t2.lower-third.glasscard` | ? | [ ] |
| 19 | Cinematic type reel | Big serif keywords over the clip ("contrast") | `kallaway.t1.section.kinetic`, `kallaway.t1.section.type-scale` | No | [ ] |
| 20 | Image cluster reel | "Metaphor images cluster above your head" | `vox-explainer.t1.section.collage` | Yes | [ ] |
| 21 | Cutout grid reel | "You over a 2x2 grid of images that change together" | `vox-explainer.t1.overview.grid6` | Yes | [ ] |
| 22 | Cutout backdrop reel | "You cut out over a full-screen image per idea" | `vox-explainer.t1.section.cutout` | Yes | [ ] |

His idea worth keeping: one skill or preset per style, named after the look, so a request is a single command.

## @adilet.fndr: pipeline ideas (not effects)

- [ ] A scene library built from our own best-performing videos, not only third-party styles.
- [ ] Written hook patterns (payoff within about 1.5 s) and pacing rules (a visual event about every 0.6 s), as shown on screen in his reel. Compare with `references/short-video-editing-coach.md` before adopting them.
- [ ] Kinetic captions: words pop in sync with the voice (`captions-overlay`, `embedded-captions`).
- [ ] A motion self-check before render: score the motion and fix weak moments (`hyperframes-cli` snapshot/check).

## Notes

- Items marked "Not seen" are names only. Don't treat the guessed look as the creator's version.
- Every style here still follows the house rules and the platform manual (safe zones, caption style, claims).
