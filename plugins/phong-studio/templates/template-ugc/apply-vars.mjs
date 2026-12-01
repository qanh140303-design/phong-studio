// Fill template-ugc from vars.json. Usage: node apply-vars.mjs [project-dir]   (default: this folder)
// Rewrites ONLY the marked blocks: index.html (VARS css, root attrs, HOSTS, AUDIO) and compositions/captions.html (CAPTIONS).
// Run it once when you start a project. After you hand-edit index.html, don't run it again: it overwrites those blocks.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const dir = path.resolve(process.argv[2] ?? path.dirname(fileURLToPath(import.meta.url)));
const v = JSON.parse(fs.readFileSync(path.join(dir, "vars.json"), "utf8"));

// Canvas + safe box per aspect. 9:16 = house safe box x70-930, y290-1420 (platform manuals). 4:5 / 1:1 are simple 60 px margins.
const ASPECTS = {
  "9:16": { w: 1080, h: 1920, l: 70, r: 150, t: 290, b: 500, capB: 500, chipT: 292 },
  "4:5": { w: 1080, h: 1350, l: 60, r: 60, t: 120, b: 200, capB: 170, chipT: 48 },
  "1:1": { w: 1080, h: 1080, l: 60, r: 60, t: 110, b: 170, capB: 140, chipT: 40 },
};
const A = ASPECTS[v.aspect];
if (!A) throw new Error(`aspect must be one of ${Object.keys(ASPECTS).join(", ")}`);
const d = v.durations;
const starts = { hook: 0, product: d.hook, proof: d.hook + d.product, cta: d.hook + d.product + d.proof };
const total = +(starts.cta + d.cta).toFixed(3);
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;");
const reEsc = (s) => s.split("").map((ch) => (".*+?^$()|{}[]\\".includes(ch) ? "\\" + ch : ch)).join("");
const attrJson = (o) => esc(JSON.stringify(o));
const swap = (src, tag, body) => {
  const re = new RegExp("(<!-- " + tag + ":START -->)[^]*?(<!-- " + tag + ":END -->)");
  if (!re.test(src)) throw new Error(`marker ${tag} not found`);
  return src.replace(re, (_, a, b) => `${a}\n${body}\n      ${b}`);
};

// ---------- index.html ----------
const ip = path.join(dir, "index.html");
let html = fs.readFileSync(ip, "utf8");
const css = `/* VARS:START */
      :root{--accent:${v.colors.accent};--ink:${v.colors.ink};--paper:${v.colors.paper};--safe-l:${A.l}px;--safe-r:${A.r}px;--safe-t:${A.t}px;--safe-b:${A.b}px;--scene-b:${A.capB + 260}px;--cap-b:${A.capB}px;--chip-t:${A.chipT}px;--W:${A.w}px;--H:${A.h}px}
      /* VARS:END */`;
html = html.replace(/\/\* VARS:START \*\/[\s\S]*?\/\* VARS:END \*\//, css);
html = html.replace(/(<div\s+id="root"[^>]*?)data-duration="[^"]*"/, `$1data-duration="${total}"`);
html = html.replace(/(<div\s+id="root"[^>]*?)data-width="[^"]*"/, `$1data-width="${A.w}"`);
html = html.replace(/(<div\s+id="root"[^>]*?)data-height="[^"]*"/, `$1data-height="${A.h}"`);
html = html.replace(/<meta name="viewport"[^>]*>/, `<meta name="viewport" content="width=${A.w}, height=${A.h}" />`);

const t = v.texts;
const host = (id, comp, vals) =>
  `      <div id="${id}" data-composition-id="${comp}" data-composition-src="compositions/${comp.replace("ugc-", "")}.html" data-start="${starts[comp.replace("ugc-", "")]}" data-duration="${d[comp.replace("ugc-", "")]}" data-track-index="1" data-width="${A.w}" data-height="${A.h}" data-variable-values="${attrJson(vals)}"></div>`;
const hosts = [
  host("hf-hook", "ugc-hook", { hookLead: t.hookLead, hookLine: t.hookLine }),
  host("hf-product", "ugc-product", { productImage: v.assets.productImage, productName: t.productName, productTag: t.productTag }),
  host("hf-proof", "ugc-proof", { benefit1: t.benefit1, benefit2: t.benefit2, benefit3: t.benefit3, proofNote: t.proofNote }),
  host("hf-cta", "ugc-cta", { ctaLine: t.ctaLine, ctaSub: t.ctaSub, warning: t.warning }),
  `      <div id="hf-captions" data-composition-id="ugc-captions" data-composition-src="compositions/captions.html" data-track-kind="captions" data-start="0" data-duration="${total}" data-track-index="4" data-width="${A.w}" data-height="${A.h}"></div>`,
  `      <div id="hf-chip" data-composition-id="ugc-chip" data-composition-src="compositions/chip.html" data-start="0" data-duration="${total}" data-track-index="3" data-width="${A.w}" data-height="${A.h}" data-variable-values="${attrJson({ disclosure: t.disclosure })}"></div>`,
].join("\n");
html = swap(html, "HOSTS", hosts);

const audio = [
  `      <audio id="vo-01" src="${v.assets.voice}" data-audio-group="voiceover" data-start="0" data-duration="${total}" data-track-index="5" data-volume="1"></audio>`,
  `      <audio id="sfx-hook" src="${v.assets.sfxHook}" data-audio-group="sfx" data-start="0.05" data-duration="0.6" data-track-index="6" data-volume="0.5"></audio>`,
  `      <audio id="sfx-cta" src="${v.assets.sfxCta}" data-audio-group="sfx" data-start="${(starts.cta + 0.3).toFixed(2)}" data-duration="0.5" data-track-index="7" data-volume="0.5"></audio>`,
  `      <hf-audio-group id="music" data-label="Music bed"></hf-audio-group>`,
  `      <audio id="music-bed" src="${v.assets.music}" data-audio-group="music" data-start="0" data-duration="${total}" data-track-index="10" data-volume="0.5" data-automation='{"version":1,"lanes":[{"target":"volume","points":[{"t":0,"v":0},{"t":0.8,"v":1},{"t":${(total - 0.8).toFixed(2)},"v":1},{"t":${total},"v":0}]}]}'></audio>`,
].join("\n");
html = swap(html, "AUDIO", audio);
fs.writeFileSync(ip, html);

// ---------- captions ----------
const cp = path.join(dir, "compositions", "captions.html");
let cap = fs.readFileSync(cp, "utf8");
const chunks = v.captions
  .map((c, i) => {
    let text = esc(c.text);
    for (const h of c.hl ?? []) text = text.replace(new RegExp(reEsc(esc(h)), "i"), (m) => `<b>${m}</b>`);
    return `        <div class="cap clip" id="cap-${i + 1}" data-start="${c.start}" data-duration="${+(c.end - c.start).toFixed(3)}">${text}</div>`;
  })
  .join("\n");
cap = swap(cap, "CAPTIONS", chunks);
fs.writeFileSync(cp, cap);
console.log(`ok: ${v.aspect} ${A.w}x${A.h}, ${total}s, ${v.captions.length} caption chunks`);
