# Edit toolkit (bo-cong-cu): HyperFrames 0.8.177

Built once on 2026-10-20 in the studio, so the four edit runs stop rebuilding it; shipped in <plugin>/templates/bo-cong-cu/ (override the folder with .phong/config.json "bo_cong_cu"). `hyperframes-core/node_modules` is not shipped: /phong-setup runs `npm install` there (it pins @hyperframes/core 0.8.177).

| Path | What it is |
|---|---|
| `skeleton/` | output of `hyperframes init --skip-transcribe --resolution portrait` (1080×1920); its npm scripts use `npx --no --` |
| `vendor/gsap-3.14.2.min.js` | GSAP, local copy (the skeleton's CDN tag must be swapped for it) |
| `fonts/` | Be Vietnam Pro 600/700/800, latin + latin-ext + vietnamese subsets, `OFL-be-vietnam-pro.txt` (licence) and `font-face.css` (the 9 rules to paste) |
| `hyperframes-core/` | `@hyperframes/core` 0.8.177, for `carve.mjs --core` |
| `render-both.sh` | renders one composition twice: with music, then without (TikTok and Instagram) |
| `sfx/` | the `media-use` bundled SFX, Pixabay Content License: see `sfx/CREDITS.md`; `manifest.json` gives each file's length and use |

Always run the pinned CLI: `npx --no -- hyperframes@0.8.177 <command>`. `--no` never downloads. If a command or flag below is missing, say so and fall back; the vendored HyperFrames skills come from a newer repo commit than 0.8.177.

## Start a project
```bash
hf=san-pham/<slug>/dung/<platform>/hf   # in the workspace; $T = <plugin>/templates, $S = <plugin>/scripts
mkdir -p "$hf/assets/vendor" "$hf/assets/fonts"
cp -r $T/bo-cong-cu/skeleton/. "$hf/"
cp $T/bo-cong-cu/vendor/gsap-3.14.2.min.js "$hf/assets/vendor/"
cp $T/bo-cong-cu/fonts/*.woff2 $T/bo-cong-cu/fonts/OFL-be-vietnam-pro.txt "$hf/assets/fonts/"
```
Then in `index.html`: replace the CDN GSAP tag with `<script src="assets/vendor/gsap-3.14.2.min.js"></script>`, paste the rules of `fonts/font-face.css` into the `<style>`, and set `meta.json` id and name to `<slug>-<platform>`. The OFL file always travels with the fonts.

## Render
- Files in `final/` always use `--quality delivery`. `draft` is for previews only, never in `final/`. (`looks` is the CLI default.)
- `--workers 2`: four platforms may render at once on this 10-core laptop with about 3.7 GB of free RAM, and each worker is a ~256 MB Chrome.
- `-o, --output <file>` (default `renders/<name>.mp4`) · `-c, --composition <file.html>` (default `index.html`) · `-f, --fps` · `--strict` (fail on lint errors).
- A render that may run past the 10-minute Bash limit goes to the background (`run_in_background`), never down to a lower quality.
- With and without music (TikTok, Instagram), one after the other:
  `bash $S/edit/render-both.sh "$hf" <platform> delivery san-pham/<slug>/dung/<platform>/final`
  It needs the music bed in exactly one `<hf-audio-group id="music">`, with voice, SFX and room tone outside it. It checks that both files have the same frame count. Tested 20/10/2026 on a 2.5 s composition: identical frames, music gone from the second file, voice, SFX and room tone unchanged.

## Check and look
- `check [DIR] --json` runs lint, runtime, layout, motion and contrast in one pass. `--samples 9` (default), `--at 1.5,4`, `--at-transitions`, `--strict` (warnings fail too).
- `snapshot [DIR] --at 0,1.5,3 -o <dir>` captures stills at exact seconds; `--frames 5` spreads them evenly; `--zoom <selector>` crops one element sharply.

## Sound
- `audio <files> --only loudness,silence --json` measures loudness and silence (`--silence-db -50` by default); film queries: `--dir <hf> --range 0,3` or `--element #vo-01`.
- `normalize-audio [DIR] --target <element id> --lufs -14 --write` sets that element's `data-volume`; `--reference <id>` matches another clip instead.
- Voiceover carve (music ducks under the voice):
  `node <plugin>/skills/hyperframes-audio/scripts/carve.mjs --comp "$hf/index.html" [--bed <music id>] [--voice <voice id> ...] [--strength 0..1] [--dry-run] --core $T/bo-cong-cu/hyperframes-core`
- Final loudness is still measured with ffmpeg `ebur128` (about −14 LUFS, true peak ≤ −1 dBTP), as the QA script does.
