export const meta = {
  name: 'image-pipeline',
  description: 'Image post (carousel) for one product: facts + clean packshot cutouts, Meta ad research, slide copy, rules review, Nano Banana plates, layout + delivery',
  whenToUse: 'The owner wants a UGC/ad image carousel for a product (owner 26/10/2026). Credits must already be approved in args.credits.',
  phases: [
    { title: 'Facts', detail: 'Agent 1: product facts + clean packshot cutouts (skipped when both exist)' },
    { title: 'Research', detail: 'Agent 1: meta-ads-nhanh.py, then patterns' },
    { title: 'Art', detail: 'Agent 3: 4 Nano Banana colour plates within the cap' },
    { title: 'Copy', detail: 'Agent 2: slides.md in the reference layout' },
    { title: 'Review', detail: 'rules + Meta policy + native Vietnamese, then fixes' },
    { title: 'Deliver', detail: 'giao-carousel.py, visual QA, demo page' },
  ],
}

// args: { plugin (the phong-studio plugin folder, CLAUDE_PLUGIN_ROOT), slug, date (YYYY-MM-DD), label, platform ('facebook'),
//         credits (approved Higgsfield cap, number), terms ('a;b;c'), run (copy folder, e.g. 'v1'), plates (e.g. 'anh-nen-v1'),
//         research (bool, default true), ref (the owner's reference image, workspace path), styleRef (log.md of earlier approved
//         plates to match, optional), voice (the brief's voice name, default: the voice in the brief's "Giọng văn mẫu"),
//         haveFacts (bool: product-facts.md and the web-*.png cutouts already exist), notes? }
// Paths are workspace-relative (agents run in the workspace; layout: scripts/WORKSPACE.md); plugin scripts take args.plugin.
// Deliver needs the carousel layout scripts (giao-carousel.py, dung-carousel.py, xem-truoc-post.py, khuon_so.py) and a brand
// folder: they were brand-specific in the studio and are not shipped yet; put them in <plugin>/scripts/edit/ to enable it.
const A = args || {}
const slug = A.slug
const run = A.run || 'v1'
const plates = A.plates || 'anh-nen-v1'
const platform = A.platform || 'facebook'
if (!slug || !A.date || !A.label) throw new Error('args need slug, date and label')
if (typeof A.credits !== 'number') throw new Error('args.credits must be the owner-approved credit cap (a number)')
if (typeof A.plugin !== 'string' || !A.plugin.trim()) throw new Error('args.plugin must be the phong-studio plugin folder (CLAUDE_PLUGIN_ROOT)')
const PLUGIN = A.plugin.trim().replace(/[\\/]+$/, '')
const S = (f) => `${PLUGIN}/scripts/${f}` // a plugin script
const SP = `san-pham/${slug}` // the product folder in the workspace
const BRIEF = `${SP}/brief.md`
const FACTS = `${SP}/nghien-cuu/product-facts.md`
const CUTS = `${SP}/kich-ban/san-pham`
const SLIDES = `${SP}/noi-dung/${run}/slides.md`
const REF = A.ref || `${SP}/ref-mau.jpg`
const VOICE = A.voice ? `"${A.voice}" from the brief's "Giọng văn mẫu"` : `the voice in the brief's "Giọng văn mẫu"`
const NOTES = A.notes ? `\nOwner notes for this run: ${A.notes}` : ''
const COMMON = `Product slug: ${slug}. Read the brief ${BRIEF} in full first (its owner rules for image posts and the run decisions), and re-read it before writing your final files. No ad or AI labels anywhere (owner adds them). Links: only what the brief says, word for word; when there is no link write [LINK]. Never post anything.${NOTES}`

const FIELDS = (names) => `Each slide, exactly:
## Slide N · <role>
Nền: <xanh | hong | cam | kem>   (plate colour)
Sản phẩm: <${names.join(' | ')} | nhom | không>   (a product cutout name; nhom = all cutouts side by side)
Tiêu đề: <≤ 5 words>
Phụ đề: <≤ 12 words>
Thẻ: <card title ≤ 4 words> | <card text ≤ 14 words>
Biểu tượng thẻ: <empty unless an icon truly adds meaning; never a face or a decorative plant>
Ý chính:
- <≤ 6 words> | <icon>
- <≤ 6 words> | <icon>
- <≤ 6 words> | <icon>
Khẩu hiệu: <≤ 10 words>
Chú thích: <optional small source note>
Icons (website 3D icons): apple, carrot, milk, juice, bottle, droplet, sprout, leafy, herb, honey, shield, check, star, sparkles, heart-pink, ruler, muscle, clock, sun-face, cloud, gift, cart, package, truck, label, receipt, ticket, house, bowl, rice.
After the slides: "## Caption" (one fenced block, short, in the brief's caption rule; no link, no markdown bold), "## Bình luận ghim" (one fenced block with the link or [LINK] and the current offers), "## Cần owner quyết".`

const FACTS_S = { type: 'object', properties: {
  facts: { type: 'string' }, cutouts: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, what: { type: 'string' } }, required: ['name', 'what'] } },
  age_flag: { type: 'string' }, notes: { type: 'string' } }, required: ['facts', 'cutouts'] }
const RESEARCH = { type: 'object', properties: {
  report: { type: 'string' }, patterns: { type: 'array', items: { type: 'string' } },
  requests: { type: 'number' }, credits_used: { type: 'number' }, seconds: { type: 'number' } }, required: ['report', 'patterns'] }
const COPY = { type: 'object', properties: {
  path: { type: 'string' }, titles: { type: 'array', items: { type: 'string' } }, caption_words: { type: 'number' },
  owner_questions: { type: 'array', items: { type: 'string' } } }, required: ['path', 'titles'] }
const REVIEW = { type: 'object', properties: {
  pass: { type: 'boolean' },
  findings: { type: 'array', items: { type: 'object', properties: { slide: { type: 'string' }, issue: { type: 'string' }, fix: { type: 'string' } }, required: ['issue', 'fix'] } } },
  required: ['pass', 'findings'] }
const ART = { type: 'object', properties: {
  credits_spent: { type: 'number' }, balance_before: { type: 'number' }, balance_after: { type: 'number' },
  plates: { type: 'array', items: { type: 'string' } }, notes: { type: 'string' } }, required: ['credits_spent', 'plates'] }
const DELIVER = { type: 'object', properties: {
  results_folder: { type: 'string' }, demo_html: { type: 'string' }, qa_pass: { type: 'boolean' },
  issues: { type: 'array', items: { type: 'string' } } }, required: ['results_folder', 'qa_pass', 'issues'] }

// 1 · Facts + clean cutouts
phase('Facts')
const facts = await agent(`${COMMON}
${A.haveFacts ? `${FACTS} and the cutouts in ${CUTS}/web-*.png already exist: do not redo them. Just list the cutouts (file name without "web-" and ".png", and what each shows) and return.` : `Make the product facts and the product cutouts for an image post.
1. ${FACTS}: from the product page in the brief (and the label in the shop's photos): exact name, brand and maker, origin, pack size and form, price and offers on the page today (no expiry invented), age on the label, ingredients and amounts as printed, the uses the manufacturer or shop states (quote them; later copy words them "hỗ trợ"), certifications printed, how to use and store. Mark each value with its source. Flag in age_flag if it can be given to children under 24 months (Nghị định 100/2014, 342/2025).
2. A clean packshot: the shop's images usually carry its watermark and claim overlays; find the manufacturer's own front packshot on a plain white background (official brand site, Korean retailers, press photos), no watermark and no other shop's brand. Save it in ${SP}/nghien-cuu/photos/ with its source URL noted in product-facts.md. If none is clean, crop the cleanest shop image and say so.
3. Cutouts in ${CUTS}/: run python -X utf8 "${S('edit/tach-nen-trang.py')}" <src> ${CUTS}/web-<name>.png [--crop W:H:X:Y] [--scale 2] [--body X0:Y0:X1:Y1:R] (free; --body keeps a box or pouch whole where white art touches its edge). Make web-hop.png (the main pack, front) and, if the packshot has them, web-bo.png (pack with its sachets/accessories as one set) or web-goi.png (one sachet). Never let AI draw the pack. Check each cutout on a dark background (ffmpeg overlay) for holes or fringes.`}
Return the facts path, the cutouts [{name, what}], the age flag and notes.`, { label: 'Agent 01 · Facts + cutouts', phase: 'Facts', agentType: 'phong-studio:nghien-cuu', schema: FACTS_S, model: 'sonnet' })
if (!facts || !(facts.cutouts || []).length) throw new Error('facts stage failed: no cutouts')
const names = facts.cutouts.map(c => c.name)

const researchChain = async () => {
  if (A.research === false) return null
  return agent(`${COMMON}
Run the fast Meta Ad Library pass for this image post, as your manual's "Fast Meta Ad Library pass (meta-ads-nhanh.py)" section says:
python -X utf8 "${S('research/meta-ads-nhanh.py')}" --slug ${slug} --terms "${A.terms || ''}" --n 12 --max-requests 8
(use --strict or exact-phrase terms if the first run is noisy; --reuse re-reads today's raw files for free). Then read swipe-sheet.png and the CSV and write sections 6 "Patterns" and 7 "Do-not-copy" of the meta-ad-library.md it made. Patterns must be about static image ads: product size and angle, 3D look, text placement, icons/mascots, offer display. Time the pass. Write only in ${SP}/nghien-cuu/.
Return the report path, 4-6 patterns, requests, credits used and seconds.`, { label: 'Agent 01 · Meta ads', phase: 'Research', agentType: 'phong-studio:nghien-cuu', schema: RESEARCH, model: 'sonnet' })
}

const artChain = async () => agent(`${COMMON}
Make 4 background plates with Nano Banana 2 (model nano_banana_2, 2K, 4:5) for this image post, within an owner-approved cap of ${A.credits} credits in total (retakes included). Check the Higgsfield balance first and stop without spending if it is below the cap; get_cost before each generation.
Same style and fitting method as the owner's approved plates${A.styleRef ? ` (read ${A.styleRef})` : ''}: a soft pastel sky with a few soft 3D clouds at the edges, small sparkles, a large glossy 3D round podium in the lower middle (top surface centred at about x=560, y=1000, about 690 px wide, empty), the area above y≈620 clean; no text, no characters, no products.
Plates (keep these file names; tint them to suit this product's pack colours, which you can see in ${CUTS}/ or the product page): nen-xanh (baby blue family), nen-hong (blush pink family), nen-cam (butter/peach family), nen-kem (cream family). Save to ${SP}/kich-ban/${plates}/ at exactly 1080x1350, with vi-tri.json ({"nen-xanh": {"podium_x","podium_y","podium_w"}, ...}, measured) and log.md. Check: no text, empty glossy podium, clouds at the edges only.`, { label: 'Agent 03 · Plates', phase: 'Art', agentType: 'phong-studio:san-xuat-hinh', schema: ART, model: 'sonnet' })

const copyChain = async () => {
  const research = await researchChain()
  phase('Copy')
  const copy = await agent(`${COMMON}
Write the image carousel copy into ${SLIDES} (create the folder): 7 slides for ${platform}, 1080x1350, in ${VOICE}. Facts and uses from ${FACTS} (uses always "hỗ trợ", as the manufacturer states, tied to a label ingredient). The layout is the owner's reference ${REF}; read it (take the style, never copy its text).
Product cutouts you can put on a slide: ${JSON.stringify(facts.cutouts)}.
${research ? `Meta ad patterns found this run (use what fits, copy nothing): ${JSON.stringify(research.patterns)}.` : ''}
Use your skills carousel-copy-vn (and its references/meta-ads.md: no Personal Attributes questions, no exaggerated health claims, card 1 must stand alone) and the humanizer. Native Vietnamese. No emoji, no hashtags.
${FIELDS(names)}
Return the path, the 7 titles, the caption word count and any owner questions.`, { label: 'Agent 02 · Slides', phase: 'Copy', agentType: 'phong-studio:noi-dung', schema: COPY })

  phase('Review')
  const review = await agent(`${COMMON}
Review ${SLIDES} as the one combined review before layout: (1) House rules in ${PLUGIN}/skills/quy-tac-nha/SKILL.md (claims: only "hỗ trợ" uses the manufacturer states, no disease or prevention claim, no promised result; children and age rules; links word for word; no labels), (2) Meta ad policy in ${PLUGIN}/skills/noi-dung/references/carousel/meta-ads.md, (3) native, human Vietnamese in ${VOICE} (no translated or AI-sounding lines, no em dash), (4) facts match ${FACTS}, (5) the field limits and format (Tiêu đề ≤5 words, Phụ đề ≤12, Thẻ "title | text", 3 Ý chính lines "text | icon", Sản phẩm one of ${names.join(', ')}, nhom or không; Khẩu hiệu ≤10; caption short per the brief). Read only; spend nothing.
pass = true only if nothing needs changing. Each finding: slide, issue, exact fix.`, { label: 'Review · rules + tiếng Việt', phase: 'Review', agentType: 'phong-studio:kiem-duyet', schema: REVIEW, model: 'sonnet' })
  if (review && review.findings && review.findings.length) {
    await agent(`${COMMON}
Fix every finding below in ${SLIDES}, keeping the format and limits. Change nothing else.
Findings: ${JSON.stringify(review.findings)}`, { label: 'Agent 02 · Fixes', phase: 'Review', agentType: 'phong-studio:noi-dung', model: 'sonnet' })
  }
  return { research, copy, review }
}

const [copyOut, art] = await parallel([copyChain, () => { phase('Art'); return artChain() }])
if (!copyOut || !copyOut.copy) throw new Error('copy stage failed')
if (!art || !(art.plates || []).length) throw new Error('art stage failed: no plates')

phase('Deliver')
const deliver = await agent(`${COMMON}
Lay out and deliver the image post. Run from the workspace folder:
python -X utf8 "${S('edit/giao-carousel.py')}" --slug ${slug} --platform ${platform} --label "${A.label}" --slides "${SLIDES}" --work carousel-${run} --images ${plates} --credits "${art.credits_spent}" --models "Nano Banana 2 (nền), ảnh gói của hãng, HyperFrames 0.8.177 (chữ)" --angle "Thông tin sản phẩm + công dụng theo nhà sản xuất" --gio "20:00-21:30 (giả thuyết, cần thử)" --ai "nền ảnh tạo bằng AI (Nano Banana), sản phẩm là ảnh thật của hãng"
It prints DELIVERED <folder>. Then do the visual QA yourself: read xem-nhanh.jpg and every slide JPG in that folder. Check: every Vietnamese diacritic right, no text clipped, cut or overlapping (headline ≤2 lines, card text inside the card, bar text inside its cell), the product stands on the podium, is big and is not covered by the card, no watermark or other brand, no face sticker or stray icon in the card corner, nothing important outside the central 1080x1080 except the footer. If a problem comes from text that is too long, shorten it in ${SLIDES} (same meaning, keep the voice) and re-run the command (a new folder is fine; delete the older folder of this run). Do not edit the scripts.
Finally build the demo page: python -X utf8 "${S('edit/xem-truoc-post.py')}" --slides "${SLIDES}" --jpg "<results folder>" --out "<results folder>/xem-truoc-post.html" --banner "Bản xem trước bài Facebook · chưa đăng · ${A.date}"
Return the results folder, the demo html path, qa_pass and any issues left.`, { label: 'Agent 04 · Layout + QA', phase: 'Deliver', agentType: 'phong-studio:dung', schema: DELIVER, model: 'sonnet' })

return { facts, research: copyOut.research, copy: copyOut.copy, review: copyOut.review, art, deliver }
