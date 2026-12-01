# template-ugc

Starting project for a UGC ad edit in HyperFrames 0.8.177: hook, product shot, proof/benefit, CTA, a caption track, a disclosure chip, a voice track, SFX and a music bed. It passes `check` in 9:16, 4:5 and 1:1. The assets in `assets/` are placeholders (a tone, a gradient): replace them.

## Use it
```bash
hf=san-pham/<slug>/dung/<platform>/hf   # in the workspace; $T = <plugin>/templates
mkdir -p "$hf" && cp -r $T/template-ugc/. "$hf/"
# edit $hf/vars.json, then:
node "$hf/apply-vars.mjs" "$hf"
npx --no -- hyperframes@0.8.177 check "$hf"
```
Set the real voice, music and product files in `vars.json` (`assets`), copy them into `$hf/assets/`, then run `apply-vars.mjs` once. After you hand-edit `index.html`, don't run it again: it rewrites the marked blocks (`VARS`, `HOSTS`, `AUDIO` in `index.html`, `CAPTIONS` in `compositions/captions.html`).

## What to set in `vars.json`
| Key | What |
|---|---|
| `aspect` | `9:16` (1080x1920, the delivery size), `4:5` (1080x1350), `1:1` (1080x1080). Sets canvas size and the safe box. Canvas size is read at compile time, so this is not a runtime variable. |
| `durations` | seconds for `hook`, `product`, `proof`, `cta`. They are laid end to end; the total becomes the root `data-duration`. Match them to the voiceover timings. |
| `colors` | `accent`, `ink`, `paper`: take them from the product label. |
| `assets` | `productImage`, `voice`, `music`, `sfxHook`, `sfxCta` (paths inside the project). |
| `texts` | disclosure chip (keep it empty: no chip on the video since 26/10/2026, owner), hook lead and line, product name and tag, three benefits, proof line, CTA line, where the link is, `warning` (regulated products: leave text in; empty = hidden). Spell them exactly as in `final-post.md`. |
| `captions` | `start`, `end`, `text`, `hl` (words to highlight, 1-3). Chunks of at most 45 characters and 0.9-3.1 s, timed to the voice. |

Texts and the product image reach the scenes as sub-composition variables (`data-variable-values` on each host, bound by `data-var-text` / `data-var-src`). You can also override them per render: `render --variables '{"hookLine":"..."}'`.

## After filling it
1. `check` must show 0 findings. Then snapshot the hook, product, proof and CTA times (`snapshot --at 1,4,10,17`) and look.
2. Carve the music under the voice once the real voice is placed: `node <plugin>/skills/hyperframes-audio/scripts/carve.mjs --comp "$hf/index.html" --bed music-bed --voice vo-01 --core $T/bo-cong-cu/hyperframes-core`.
3. `normalize-audio`, then the final render (see `<plugin>/skills/dung/references/hf-ugc/SKILL.md`). The music sits in exactly one `<hf-audio-group id="music">` so `bo-cong-cu/render-both.sh` works for TikTok and Instagram.

Scenes: one `compositions/<name>.html` each, with the layout in the safe box (platform manuals). The scene box ends above the caption area, so captions never cover scene text. Captions have a dark pill behind them so they read on the light scenes.
