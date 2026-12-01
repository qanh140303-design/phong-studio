export const meta = {
  name: 'video-pipeline',
  description: 'The single affiliate video flow, one stage per run: research on the one platform the owner names, a teardown of its top 3 posts into one framework and options A/B/C, the script with one combined review and a quote, the master assets and a 9:16 rough cut within the approved credits, then one edit per chosen platform (1-4, at the same time) with final QA and delivery to results/<platform>/, and optional hook variants cut from a delivered edit',
  whenToUse: 'Driven by the affiliate-run skill. Stages: check, research, teardown, script, master, edit, variants. Args: {home, plugin (always: the workspace folder and the phong-studio plugin folder), stage, slug, date, notes, niche (research, teardown, edit; optional), platform, paidTools and posts (research), choice (script), approvedCredits, ugcPreset and music (master), platforms, label and deliverOnly (edit), platform, count and label (variants)}. Workspace layout: scripts/WORKSPACE.md',
  phases: [
    { title: 'Check', detail: 'readiness, the agent files, and where each product stands' },
    { title: 'Research', detail: 'Agent 01: product facts (skipped when they exist), the Meta Ad Library for Facebook, Instagram and Threads, and the top 3 posts on one platform (or the posts the owner sent), each with its own self-check' },
    { title: 'Teardown', detail: 'Agent 02: the top 3 posts torn down into one framework (updated from the category cache when fresh), a hook scorecard and options A, B, C' },
    { title: 'Script', detail: 'Agent 03: script.md, storyboard, quote and the music offer; then ONE combined review and fixes' },
    { title: 'Master', detail: 'Agent 03 within the approved credits, after a balance check: assets, long-input voice, the 9:16 rough cut as a HyperFrames project' },
    { title: 'Edit', detail: 'Agent 04 per platform at once: reach check, full edit (in a copy of the master project) or cut, automatic QA, final QA, fixes' },
    { title: 'Variants', detail: 'Hook variants of a delivered edit: Agent 02 writes N hooks, one combined review, Agent 03 records them, Agent 04 cuts N versions at once, automatic QA, final QA' },
    { title: 'Delivery', detail: 'Agent 04 per platform: the results folder with caption, tips and videos' },
  ],
}

// The single video flow (spec: GON-SPEC.md, 25/10/2026). One stage per run; between runs the conductor
// (the affiliate-run skill) asks the owner at the gates and pushes a phone notification. Guide: README.md next to this file.
// Replaces affiliate-pipeline.js (Lite) and platform-pipeline.js (4x4); self-contained, so those can be archived.
// phong-studio port (02/12/2026): no fixed folders. args.home = the workspace (PHONG_HOME, else the folder Claude Code runs in),
// args.plugin = the plugin folder (CLAUDE_PLUGIN_ROOT); workflow scripts can't read the environment, so the conductor passes both.
// Layout of the workspace: scripts/WORKSPACE.md. Agents: the room's agents in <plugin>/agents (AGENT_NS + name).

// Every result, refusals included, carries next_step, approvals_needed, attention and notify (the phone message).
function refuse(error) {
  return { error, next_step: 'fix the args and run again', approvals_needed: [], attention: [], notify: '' }
}

// ---------- arguments ----------
let A = args === undefined || args === null ? {} : args
if (typeof A === 'string') {
  try {
    A = JSON.parse(A)
  } catch (e) {
    return refuse('args must be an object such as {stage: "research", slug: "my-product", date: "2026-10-25", platform: "tiktok"}.')
  }
}
if (!A || typeof A !== 'object' || Array.isArray(A)) return refuse('args must be an object such as {stage: "research", slug: "my-product", platform: "tiktok"}.')

// ---------- folders: the workspace and the plugin ----------
const dirArg = (x) => (typeof x === 'string' ? x.trim().replace(/[\\/]+$/, '') : '')
const HOME = dirArg(A.home)
const PLUGIN = dirArg(A.plugin)
if (!HOME || !PLUGIN) {
  return refuse('Pass home (the workspace folder, absolute: PHONG_HOME or the folder Claude Code runs in) and plugin (the phong-studio plugin folder: CLAUDE_PLUGIN_ROOT) in args.')
}
const SEP = /\\/.test(HOME) || /^[A-Za-z]:/.test(HOME) ? '\\' : '/'
const BASE = HOME
const P = (...parts) => [HOME, ...parts].join(SEP) // a workspace path
const K = (...parts) => [PLUGIN, ...parts].join(SEP) // a plugin path

const STAGES = ['check', 'research', 'teardown', 'script', 'master', 'edit', 'variants']
const PLATFORMS = ['facebook', 'instagram', 'tiktok', 'threads']
const NAME = { facebook: 'Facebook', instagram: 'Instagram', tiktok: 'TikTok', threads: 'Threads' }
const PREFIX = { facebook: 'FB', instagram: 'IG', tiktok: 'TT', threads: 'TH' }
// results/<platform>/<code> <label> (<DD-MM-YYYY HHhMM>)/ (owner, 25/10)
const CODE = { facebook: 'fb', instagram: 'ig', tiktok: 'tt', threads: 'th' }
const CHOICES = ['A', 'B', 'C']
const twoFiles = (p) => p === 'tiktok' || p === 'instagram'

const stage = String(A.stage || 'check').trim().toLowerCase()
const slug = String(A.slug || '').trim()
const today = String(A.date || '').trim()
const notes = String(A.notes || '').trim()

if (!STAGES.includes(stage)) return refuse(`Unknown stage "${stage}". Use one of: ${STAGES.join(', ')}.`)
if ((stage !== 'check' || slug) && !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) {
  return refuse('Pass the product slug (lowercase letters, digits and hyphens) that matches san-pham/<slug>/brief.md in the workspace.')
}
if (today && !/^\d{4}-\d{2}-\d{2}$/.test(today)) return refuse(`date is today as YYYY-MM-DD (workflow scripts can't read the clock), not "${today}".`)

// paidTools: paid data tools the owner approved for research, besides ScrapeCreators (approved by default)
if (A.paidTools !== undefined && (!Array.isArray(A.paidTools) || A.paidTools.some((t) => typeof t !== 'string' || !t.trim()))) {
  return refuse('paidTools must be a list of tool names, e.g. ["apify"] (ScrapeCreators is approved by default, so it needs no entry).')
}
const paidTools = (A.paidTools || []).map((t) => t.trim()).filter((t, i, all) => !/^scrape ?creators$/i.test(t) && all.indexOf(t) === i)
// ugcPreset (master): the owner approved the optional Higgsfield UGC-preset ad priced in the script stage
if (A.ugcPreset !== undefined && typeof A.ugcPreset !== 'boolean') return refuse('ugcPreset must be true or false (true = also make the UGC-preset ad priced in the script stage, within approvedCredits).')
const ugcPreset = A.ugcPreset === true
// niche (owner, 25/10, optional): the product's category; research, teardown and the reach checks reuse
// _nganh-hang/<niche>/ for 30 days. Left out = nothing is reused or saved.
const SLUG_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/
if (A.niche !== undefined && A.niche !== null && A.niche !== '' && (typeof A.niche !== 'string' || !SLUG_RE.test(A.niche.trim()))) {
  return refuse('niche is the product category as a slug (lowercase letters, digits and hyphens, e.g. "do-an-dam-cho-be"): its folder in _nganh-hang/. Leave it out when there is no category to reuse.')
}
const niche = typeof A.niche === 'string' ? A.niche.trim() : ''

// research: the ONE platform the owner names (owner decision 1)
let pl = ''
if (stage === 'research') {
  if (A.platforms !== undefined) return refuse('research takes platform (the ONE platform to scrape), not platforms.')
  if (Array.isArray(A.platform) || /^all$/i.test(String(A.platform || '').trim())) {
    return refuse(`research scrapes only ONE platform: pass platform as one of ${PLATFORMS.join(', ')}.`)
  }
  pl = String(A.platform || '').trim().toLowerCase()
  if (!pl) return refuse(`The research stage needs platform: the one platform to scrape (${PLATFORMS.join(', ')}).`)
  if (!PLATFORMS.includes(pl)) return refuse(`Unknown platform "${pl}". Use one of: ${PLATFORMS.join(', ')}.`)
}

// posts (research, owner 25/10, optional): 1-3 links the owner sent; they fill the top 3 first, with no search for them.
const HOSTS = { facebook: /(^|\.)(facebook\.com|fb\.com|fb\.watch)$/, instagram: /(^|\.)instagram\.com$/, tiktok: /(^|\.)tiktok\.com$/, threads: /(^|\.)threads\.(net|com)$/ }
let posts = []
if (stage === 'research' && A.posts !== undefined && A.posts !== null) {
  if (!Array.isArray(A.posts) || !A.posts.length || A.posts.length > 3 || A.posts.some((u) => typeof u !== 'string' || !u.trim())) {
    return refuse('posts is a list of 1-3 post links the owner sent, e.g. ["https://www.tiktok.com/@shop/video/123"]. Leave it out to let research find the top 3.')
  }
  posts = A.posts.map((u) => u.trim())
  for (const u of posts) {
    const m = /^https?:\/\/([^/?#\s]+)/i.exec(u)
    const host = m ? m[1].toLowerCase().replace(/:\d+$/, '') : ''
    if (!host) return refuse(`posts: "${u}" isn't a link (it must start with http:// or https://).`)
    // A Meta Ad Library link counts for the three Meta platforms.
    const adLibLink = /(^|\.)facebook\.com$/.test(host) && /\/ads\/library/i.test(u) && pl !== 'tiktok'
    if (!HOSTS[pl].test(host) && !adLibLink) return refuse(`posts: ${u} isn't a ${NAME[pl]} link. Research scrapes only the ONE platform it names: send ${NAME[pl]} links, or run research for that link's platform.`)
  }
  if (new Set(posts).size !== posts.length) return refuse('posts lists the same link more than once: name each post once.')
}

// script: the option picked at gate 1
const choice = typeof A.choice === 'string' ? A.choice.trim().toUpperCase() : ''
if (stage === 'script' && !CHOICES.includes(choice)) {
  return refuse(`The script stage needs choice: "A", "B" or "C", one option from options.md${A.choice ? `, not ${JSON.stringify(A.choice)}` : ''}.`)
}

// master: the credits approved at gate 2
const hasCredits = A.approvedCredits !== undefined && A.approvedCredits !== null && A.approvedCredits !== ''
const credits = hasCredits ? Number(A.approvedCredits) : 0
const creditsOk = hasCredits && ['number', 'string'].includes(typeof A.approvedCredits) && Number.isFinite(credits) && credits >= 0
if (stage === 'master' && !creditsOk) {
  return refuse('The master stage needs approvedCredits: the Higgsfield credits the owner approved at gate 2 (a number; 0 = free only).')
}
// music (master, owner 25/10): every product gets its own track. "new" = the new track quoted at gate 2 (the default);
// "library" = the kho-nhac track the script stage offered, which the owner listened to and approved at gate 2.
const MUSIC_PICKS = ['new', 'library']
const musicPick = A.music === undefined || A.music === null || A.music === '' ? 'new' : typeof A.music === 'string' ? A.music.trim().toLowerCase() : ''
if (stage === 'master' && !MUSIC_PICKS.includes(musicPick)) {
  return refuse('music is "new" (a new track for this product, quoted at gate 2; the default) or "library" (the kho-nhac track the script stage offered, which the owner approved after listening).')
}

// edit: the platforms picked at gate 3 (the first one listed gets the full edit), the folder label, deliverOnly
let platforms = []
let label = slug
const deliverOnly = A.deliverOnly === true
if (stage === 'edit') {
  if (A.platform !== undefined && A.platforms === undefined) {
    return refuse('edit takes platforms: a list of 1-4 platforms, e.g. ["tiktok", "instagram"] (the first one gets the full edit), not platform.')
  }
  if (!Array.isArray(A.platforms) || !A.platforms.length) {
    return refuse(`The edit stage needs platforms: a list of 1-4 of ${PLATFORMS.join(', ')}, the first one getting the full edit, e.g. ["tiktok", "instagram"].`)
  }
  platforms = A.platforms.map((p) => String(p).trim().toLowerCase())
  const bad = platforms.filter((p) => !PLATFORMS.includes(p))
  if (bad.length) return refuse(`Unknown platform(s) in platforms: ${bad.join(', ')}. Use ${PLATFORMS.join(', ')}.`)
  const twice = platforms.filter((p, i) => platforms.indexOf(p) !== i)
  if (twice.length) return refuse(`platforms lists ${twice.join(', ')} more than once: name each platform once.`)
  if (A.label !== undefined && A.label !== null && A.label !== '') {
    label = typeof A.label === 'string' ? A.label.trim() : ''
    if (!label || label.length > 60 || /[\\\/:*?"<>|\u0000-\u001f]/.test(label) || /\.$/.test(label)) {
      return refuse('label names the results folders ("<code> <label> (<stamp>)"): 1-60 characters, none of \\ / : * ? " < > |, and not ending in a dot. Leave it out to use the slug.')
    }
  }
  if (A.deliverOnly !== undefined && typeof A.deliverOnly !== 'boolean') return refuse('deliverOnly must be true or false.')
}

// variants (owner 26/10/2026, "biến thể"): N new hooks, each cut from one platform's delivered edit
const VARIANT_MAX = 5
let vpl = ''
let vcount = 0
if (stage === 'variants') {
  if (A.platforms !== undefined) return refuse('variants takes platform: the ONE platform whose delivered edit the variants are cut from, not platforms.')
  vpl = typeof A.platform === 'string' ? A.platform.trim().toLowerCase() : ''
  if (!PLATFORMS.includes(vpl)) return refuse(`The variants stage needs platform: the ONE platform whose delivered edit the hook variants are cut from (${PLATFORMS.join(', ')}).`)
  const c = A.count === undefined || A.count === null || A.count === '' ? 3 : typeof A.count === 'boolean' ? NaN : Number(A.count)
  if (!Number.isInteger(c) || c < 1 || c > VARIANT_MAX) return refuse(`count is the number of hook variants: a whole number from 1 to ${VARIANT_MAX} (default 3).`)
  vcount = c
  if (A.label !== undefined && A.label !== null && A.label !== '') {
    label = typeof A.label === 'string' ? A.label.trim() : ''
    if (!label || label.length > 60 || /[\\\/:*?"<>|\u0000-\u001f]/.test(label) || /\.$/.test(label)) {
      return refuse('label names the results folders ("<code> <label> V<n> (<stamp>)"): 1-60 characters, none of \\ / : * ? " < > |, and not ending in a dot. Leave it out to use the slug.')
    }
  }
}
const VIDS = Array.from({ length: vcount }, (_, i) => `V${i + 1}`)

// ---------- result schemas ----------
const STR = { type: 'string' }
const STRS = { type: 'array', items: { type: 'string' } }
const NUM = { type: 'number' }
const BOOL = { type: 'boolean' }
const STATUS = { type: 'string', enum: ['done', 'blocked'] }
const RUN_STATUS = { type: 'string', enum: ['done', 'needs_approval', 'blocked'] }

const REVIEW = {
  type: 'object',
  properties: {
    pass: BOOL,
    summary: STR,
    issues: {
      type: 'array',
      items: {
        type: 'object',
        properties: { severity: { type: 'string', enum: ['blocker', 'fix', 'nit'] }, where: STR, problem: STR, fix: STR },
        required: ['severity', 'where', 'problem', 'fix'],
      },
    },
  },
  required: ['pass', 'summary', 'issues'],
}

const FILE_CHECK = {
  type: 'object',
  properties: { product_facts: BOOL },
  required: ['product_facts'],
}

const PRODUCT = {
  type: 'object',
  properties: {
    status: STATUS,
    blockers: STRS,
    facts: STR,
    product: {
      type: 'object',
      properties: { name: STR, price: STR, offer: STR, regulated: STR, photos: { type: 'integer' }, affiliate_link: STR },
      required: ['name', 'price', 'offer', 'regulated', 'photos', 'affiliate_link'],
    },
    gaps: STRS,
    notes: STR,
  },
  required: ['status', 'blockers', 'facts', 'product', 'gaps'],
}

const RESEARCH = {
  type: 'object',
  properties: {
    status: STATUS,
    blockers: STRS,
    sheet: STR,
    posts: {
      type: 'array',
      items: {
        type: 'object',
        properties: { id: STR, link: STR, account: STR, format: STR, match: STR, metrics: STR, hook: STR, why: STR, folder: STR },
        required: ['id', 'link', 'account', 'format', 'match', 'metrics', 'hook', 'why', 'folder'],
      },
    },
    // Facebook, Instagram and Threads only: the Meta Ad Library pass this run made or reused.
    meta_ad_library: STR,
    ads_found: NUM,
    gaps: STRS,
    notes: STR,
  },
  required: ['status', 'blockers', 'sheet', 'posts', 'gaps'],
}

const TEARDOWN = {
  type: 'object',
  properties: {
    status: STATUS,
    blockers: STRS,
    teardown: STR,
    options_file: STR,
    scraped_platform: STR,
    framework: STR,
    options: {
      type: 'array',
      items: {
        type: 'object',
        properties: { id: STR, angle: STR, hook: STR, screen_hook: STR, beats: STR, cta: STR, score: STR, why: STR },
        required: ['id', 'angle', 'hook', 'screen_hook', 'beats', 'cta', 'score'],
      },
    },
    recommended: STR,
    recommended_why: STR,
    decisions_needed: STRS,
    notes: STR,
  },
  required: ['status', 'blockers', 'teardown', 'options_file', 'scraped_platform', 'options', 'recommended', 'recommended_why', 'decisions_needed'],
}

const PLAN_COST = {
  type: 'object',
  properties: { credits: NUM, what: STR, other_cost: STR },
  required: ['credits', 'what'],
}

const SCRIPT = {
  type: 'object',
  properties: {
    status: STATUS,
    blockers: STRS,
    script: STR,
    production_bible: STR,
    length_s: NUM,
    link: STR,
    quote: {
      type: 'object',
      properties: {
        full: PLAN_COST,
        cheaper: PLAN_COST,
        free: PLAN_COST,
        retakes: NUM,
        balance: NUM,
        // Optional trial (owner 2026-10-25): a finished UGC ad from a Higgsfield preset; left out when not suitable.
        ugc_preset: {
          type: 'object',
          properties: { preset: STR, credits: NUM, makes: STR },
          required: ['preset', 'credits', 'makes'],
        },
      },
      required: ['full', 'cheaper', 'free', 'balance'],
    },
    // Owner 25/10: a new track per product; a kho-nhac track only as an offer the owner listens to at gate 2.
    music: {
      type: 'object',
      properties: { new_track: STR, new_cost: STR, library_file: STR, library_why: STR, library_used_by: STR },
      required: ['new_track', 'new_cost'],
    },
    approvals_needed: STRS,
    decisions_needed: STRS,
    notes: STR,
  },
  required: ['status', 'blockers', 'script', 'production_bible', 'length_s', 'link', 'quote', 'music', 'approvals_needed', 'decisions_needed'],
}

// The master's balance check (owner 25/10): another session can spend the credits between gate 2 and the master.
const BALANCE = {
  type: 'object',
  properties: { balance: NUM, spent_so_far: NUM, notes: STR },
  required: ['balance', 'spent_so_far'],
}

// Hook variants (owner 26/10/2026): Agent 02's new hooks, then Agent 03's voice for them.
const HOOKS = {
  type: 'object',
  properties: {
    status: STATUS,
    blockers: STRS,
    file: STR,
    hooks: {
      type: 'array',
      items: {
        type: 'object',
        properties: { id: STR, type: STR, spoken: STR, screen: STR, caption_first_line: STR, score: STR, why: STR },
        required: ['id', 'spoken', 'screen', 'caption_first_line', 'score'],
      },
    },
    notes: STR,
  },
  required: ['status', 'blockers', 'file', 'hooks'],
}

const HOOK_VOICE = {
  type: 'object',
  properties: { status: RUN_STATUS, blockers: STRS, script: STR, voice_files: STRS, characters: NUM, pending_quote: STR, decisions_needed: STRS, notes: STR },
  required: ['status', 'blockers', 'voice_files', 'characters', 'decisions_needed'],
}

const MASTER = {
  type: 'object',
  properties: {
    status: RUN_STATUS,
    blockers: STRS,
    rough_cut: STR,
    edit_package: STR,
    length_s: NUM,
    credits_spent: NUM,
    balance_before: NUM,
    balance_after: NUM,
    music: STR,
    // ugcPreset runs only: the finished UGC-preset ad
    ugc_preset_ad: STR,
    pending_quote: STR,
    decisions_needed: STRS,
    notes: STR,
  },
  required: ['status', 'blockers', 'rough_cut', 'edit_package', 'length_s', 'credits_spent', 'decisions_needed'],
}

const REACH = {
  type: 'object',
  properties: { status: STATUS, scraped: BOOL, file: STR, hashtags: STRS, times: STRS, notes: STR },
  required: ['status', 'scraped', 'file', 'hashtags', 'times'],
}

const EDIT = {
  type: 'object',
  properties: {
    status: RUN_STATUS,
    blockers: STRS,
    renders: STRS,
    caption: STR,
    music: STR,
    pending_quote: STR,
    decisions_needed: STRS,
    notes: STR,
  },
  required: ['status', 'blockers', 'renders', 'caption', 'music', 'decisions_needed'],
}

const DELIVERY = {
  type: 'object',
  properties: { status: STATUS, blockers: STRS, results_folder: STR, files: STRS, decisions_needed: STRS, notes: STR },
  required: ['status', 'blockers', 'results_folder', 'files', 'decisions_needed'],
}

const CHECKUP = {
  type: 'object',
  properties: {
    ready: BOOL,
    checks: {
      type: 'array',
      items: { type: 'object', properties: { item: STR, ok: BOOL, detail: STR }, required: ['item', 'ok', 'detail'] },
    },
    // One entry per <plugin>/agents/*.md file, plus a missing one for each agent type this script calls that has no file.
    agent_files: {
      type: 'array',
      items: {
        type: 'object',
        properties: { file: STR, exists: BOOL, starts_with_frontmatter: BOOL, lf_only: BOOL },
        required: ['file', 'exists', 'starts_with_frontmatter', 'lf_only'],
      },
    },
    products: {
      type: 'array',
      items: {
        type: 'object',
        properties: { slug: STR, product_facts: BOOL, scraped_platform: STR, next_stage: STR, outputs: STRS },
        required: ['slug', 'product_facts', 'scraped_platform', 'next_stage'],
      },
    },
    notes: STR,
  },
  required: ['ready', 'checks', 'agent_files', 'products'],
}

// The agent types this script calls: the room's agents (<plugin>/agents/<name>.md, called as AGENT_NS + name).
// The check stage verifies each file exists and is LF. Maker and checker are separate: every review runs on kiem-duyet.
const AGENT_NS = 'phong-studio:'
const ROOM = {
  research: 'nghien-cuu', // product facts, the top-3 research, the reach checks
  content: 'noi-dung', // teardown, options, hook variants
  script: 'bien-kich', // script.md, its fixes, the hook voice
  master: 'san-xuat-hinh', // the master assets within the approved credits and the rough cut
  edit: 'dung', // the edit, the cuts, the QA fixes, the variant cuts
  review: 'kiem-duyet', // the script review, the hook review, the video QA
  deliver: 'dang-bai', // the results folder: video, caption, tips, tracker row
}
const AGENT_TYPES = [...new Set(Object.values(ROOM))]
const T = (k) => AGENT_NS + ROOM[k]

// ---------- helpers ----------
// Model per step (spec table, GON-SPEC.md): Opus for the teardown, the script and the first platform's full edit;
// Haiku for the readiness check, the file check, the balance check and delivery; Sonnet for everything else
// (product facts, scraping, reviews, the master run, reach checks, final QA, and, owner 25/10, the work done from a
// list: the script fixes, the cuts for the other platforms and the QA fixes). An explicit opts.model wins.
const PL_NAMES = '(Facebook|Instagram|TikTok|Threads)'
const OPUS_STEPS = new RegExp(`^(Agent 02 · Teardown|Agent 03 · Script|Agent 04 · Edit ${PL_NAMES})$`)
const HAIKU_STEPS = new RegExp(`^(Readiness check|File check|Balance check|Agent 04 · Delivery ${PL_NAMES}( V[1-5])?)$`)
function withModel(opts) {
  const o = opts || {}
  const lbl = o.label || ''
  if (o.model) return o
  if (OPUS_STEPS.test(lbl)) return { model: 'opus', ...o }
  if (HAIKU_STEPS.test(lbl)) return { model: 'haiku', effort: 'low', ...o }
  return { model: 'sonnet', ...o }
}
const callAgent = (prompt, opts) => agent(prompt, withModel(opts))

// Run a room agent from <plugin>/agents/<name>.md; fall back to a plain agent if that definition is missing.
async function sub(type, prompt, opts) {
  const r = await callAgent(prompt, { ...opts, agentType: type })
  if (r !== null && r !== undefined) return r
  log(`${opts.label}: agent "${type}" gave no result, retrying as a plain agent.`)
  return callAgent(prompt, opts)
}
const toFix = (r) => (r && Array.isArray(r.issues) ? r.issues.filter((i) => i.severity !== 'nit') : [])
const nitsOf = (r) => (r && Array.isArray(r.issues) ? r.issues.filter((i) => i.severity === 'nit').map((i) => `${i.where}: ${i.problem}`) : [])
const bullets = (issues) => issues.map((i) => `- [${i.severity}] ${i.where}: ${i.problem} → ${i.fix}`).join('\n')
const summaryOf = (r) => (r ? r.summary : 'The review agent failed, so this step was not reviewed.')
const listOf = (r, key) => (r && Array.isArray(r[key]) ? r[key] : [])
const num = (x) => (Number.isFinite(Number(x)) ? Number(x) : 0)
const noLink = (s) => !String(s || '').trim() || /^(missing|\[link\]|none|n\/a)$/i.test(String(s).trim())

// Every stage returns through out(), so the conductor always finds the fields it needs for the gates.
const out = (o) => ({ stage, slug: slug || null, next_step: '', approvals_needed: [], attention: [], notify: '', ...o })

// Same issues, same file: a fixer restarted after a hang (watchdog STALL + resumeFromRunId) finds the earlier plan.
const hashOf = (s) => { let h = 5381; for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36) }
const checkpoint = (dir, issues) => {
  const f = `${dir}${SEP}fix-plan-${hashOf(bullets(issues))}`
  return `Checkpoint, so a fix interrupted by a hang is never redone from zero: keep your plan for these items in ${f}.md (each reviewer item quoted word for word, next to it the exact change, then todo or done) and any script you write to apply it as ${f}.py (it opens files with encoding='utf-8' and runs as python -X utf8), never in the scratchpad. Write the plan before your first edit and mark items done as you go. If ${f}.md already exists, an earlier attempt was interrupted: read it and the .py, check that each done item really is in the files, review every other planned change against the items above before applying it, drop any planned change that isn't for one of them (the reviewer's items always win), and finish from there. Apply independent edits 8-10 per message, never two edits that depend on each other in the same message; after a batch of copy edits (captions, voice lines), re-read the changed lines in context. A script that applies several edits must assert that each old text occurs exactly once, skip edits already applied, and print the diff, which you read. Both files are working notes: they stay in this output folder, no later step reads them as content, and they never go into results. Write your own notes in them in the terse caveman style; quoted reviewer items stay word for word.`
}

// Every review: batch the reads and lookups, then judge. Reviews still check everything.
const REVIEW_PACE =
  'Read the named files with all their chunks in one message. List every fact you will verify, run the independent lookups together in one message (or one script), then judge; follow up on anything a lookup leaves unconfirmed, missing or surprising. ' +
  'Pages on Facebook, Instagram, TikTok and Threads still load one at a time. Never open the same page twice: wait for it to load in the same call. ' +
  'Write the summary and each issue in a terse caveman style (short plain sentences, no filler, every fact kept); quoted audience copy stays word for word.'

// Writers check their own files against the coming review's checklist before they return.
// Each review's bullets are a constant shared by the review and its writer, so the two never drift.
// alone = no review follows (research and teardown: the owner chose two review rounds, the script review and the final QA).
const selfCheck = (checks, alone) =>
  `\nBefore you return: ${alone ? 'no independent review follows this step (the owner chose exactly two review rounds: the combined script review and the final video QA), so this check is the only one' : 'an independent review runs next, and its findings get fixed'}. Re-open what you wrote and go through each point below and the Done checklists in your manuals; fix every gap now, while your data, browser and tools are still open. Don't describe the check in your result.\n${checks}`

// skill = the agent's skill in the plugin (its SKILL.md is the operating manual, references/<platform>.md the platform
// manual); out = its folder inside san-pham/<slug>/ (shared run) and out/<platform>/ (a platform run).
const AGENTS = {
  research: { name: 'Agent 01 · Research', skill: 'nghien-cuu', out: 'nghien-cuu' },
  content: { name: 'Agent 02 · Content', skill: 'noi-dung', out: 'noi-dung' },
  video: { name: 'Agent 03 · Video Director', skill: 'bien-kich', out: 'kich-ban' },
  edit: { name: 'Agent 04 · Edit Video', skill: 'dung', out: 'dung' },
}
const manual = (sk) => K('skills', sk, 'SKILL.md')
// Platform manuals: nghien-cuu and dung keep references/platform-<p>.md, noi-dung its caption rules references/captions-<p>.md.
const platformManual = (sk, p) => K('skills', sk, 'references', `${sk === 'noi-dung' ? 'captions' : 'platform'}-${p}.md`)
const HOUSE = manual('quy-tac-nha') // the House rules shared by every agent

// ---------- paths (workspace layout: scripts/WORKSPACE.md) ----------
const SP = (...f) => P('san-pham', slug, ...f) // one product's folder
const brief = SP('brief.md')
const productFacts = SP('nghien-cuu', 'product-facts.md')
const photos = SP('nghien-cuu', 'photos')
const sheetOf = (p) => SP('nghien-cuu', p, 'competitor-sheet.md')
const top3Of = (p) => SP('nghien-cuu', p, 'top3')
// The Meta Ad Library pass runs inside the Facebook, Instagram or Threads research; TikTok has none.
const metaAdLib = SP('nghien-cuu', 'meta-ad-library.md')
const hasAdLib = (p) => p === 'facebook' || p === 'instagram' || p === 'threads'
const trackerOf = (p) => P('results', 'creative-tracker', `${p}.csv`)
const C = (...f) => SP('noi-dung', ...f)
const V = (...f) => SP('kich-ban', ...f)
const E = (p, ...f) => SP('dung', p, ...f)
const teardownMd = C('teardown.md')
const optionsMd = C('options.md')
const scriptMd = V('script.md')
const bible = V('production-bible.md')
const vibe = V('moodboard', 'vibe.md')
const roughCut = V('rough-cut.mp4')
const editPackage = V('edit-package.md')
const voiceGuide = P('giong-doc.md')
const musicStore = P('kho-nhac')
const videoCheck = K('scripts', 'edit', 'kiem-tra-video.sh')
// The stem check (owner, 25/10): exits 1 on FAIL. The stems are rendered from the same timeline (hf-ugc section 5).
const musicCheck = K('scripts', 'edit', 'kiem-tra-nhac.sh')
// A hook variant's own folder (owner 26/10/2026); v = 'V1'..'V5', or empty for the platform's main edit.
const D = (p, v, ...f) => (v ? E(p, 'variants', v.toLowerCase(), ...f) : E(p, ...f))
const stemsOf = (p, v) => ({ voice: D(p, v, 'stems', 'voice.wav'), music: D(p, v, 'stems', 'music.wav') })
const stemCmd = (p, v) => `bash "${musicCheck}" "${stemsOf(p, v).voice}" "${stemsOf(p, v).music}"`
const HUMANIZER = K('skills', 'humanizer', 'SKILL.md')
const LOI_NOI_VIET = K('skills', 'loi-noi-viet', 'SKILL.md')
// The studio's team skills now live inside the room's agent skills: <plugin>/skills/<agent>/references/<skill>/ (SPEC section 4).
const SKILL_HOME = {
  'scrapecreators-api': 'nghien-cuu', 'outlier-post-finder': 'nghien-cuu', 'transcript-intelligence': 'nghien-cuu',
  'ad-library-teardown': 'nghien-cuu', 'video-ad-analysis': 'nghien-cuu',
  'creative-mechanics': 'hook-viet', 'hook-tactics': 'hook-viet', 'hook-voice-patterns': 'hook-viet', 'hook-writing': 'hook-viet',
  'ugc-factory': 'bien-kich', 'video-spec-sheet': 'bien-kich', 'compliance-checker': 'kiem-duyet', 'hf-ugc': 'dung',
}
// skill(name) = <plugin>/skills/<agent>/references/<name>.md; ugc-factory keeps its folder in bien-kich (README.md), and its
// ugc-ad-structure framework sits in noi-dung too, where the teardown reads it.
const skill = (name, ...f) => {
  if (name === 'ugc-factory') return f[0] === 'frameworks' ? K('skills', 'noi-dung', 'references', f[f.length - 1]) : K('skills', 'bien-kich', 'references', 'ugc-factory', 'README.md')
  return K('skills', SKILL_HOME[name], 'references', `${name}.md`)
}
const trendSkill = (p) => (p === 'facebook' ? '' : K('skills', 'nghien-cuu', 'references', `trend-${p}.md`))
// The studio's viral notes ship with the plugin (nghien-cuu skill), one file per platform.
const viralNotes = (p) => K('skills', 'nghien-cuu', 'references', 'viral', `${p}.md`)
// The category cache (owner 25/10, optional): one folder per niche, reused by research, teardown and the reach checks.
const NICHE_DAYS = 30
const N = (...f) => P('_nganh-hang', niche, ...f)
const FRESH = `fresh means the date on its "Cập nhật: YYYY-MM-DD" line is at most ${NICHE_DAYS} days before today`
const stampLine = 'a "Cập nhật: YYYY-MM-DD" line with today\'s date'
// Which kho-nhac track went into which product (owner 25/10: a different track per product).
const musicUsed = P('kho-nhac', 'da-dung.csv')
// The master's HyperFrames project: Agent 03 builds the rough cut in it, Agent 04 continues in a copy (owner 25/10).
const masterHf = V('hf')
const templateUgc = K('templates', 'template-ugc')
// The automatic QA (owner 25/10): every scripted check, before any agent reads a frame.
const qaAuto = K('scripts', 'edit', 'qa-tu-dong.sh')
const qaCmd = (p, v) => `bash "${qaAuto}" ${p} ${slug}${v ? ` --variant ${v}` : ''}`

// ---------- the rules every task prompt carries ----------
// The two "always" rules (owner, 25/10), the House rules, the link rule and "nothing is posted".
const ALWAYS_VOICE = `Always 1 (owner rule, voice): every spoken script (voiceover, dialogue) goes through the humanizer (${HUMANIZER}) and then loi-noi-viet (${LOI_NOI_VIET}) before any voice is made, and is recorded in long inputs (a whole beat or the whole script per ElevenLabs v3 call, with the approved voice in ${voiceGuide}; loi-noi-viet section C), never line by line. ${scriptMd} is the single source for the voice lines, captions and on-screen text: a re-voice updates it first.`
const ALWAYS_MUSIC = `Always 2 (owner rule, music): every video has audible background music from a licensed source: the hyperframes-audio carve at 0.45, the bed 10-12 dB under the voice, lifts in the hook, the pauses and the end; then the stem check: bash ${musicCheck} <voice-stem.wav> <music-stem.wav> (the bed under speech 8-14 dB under the voice, with lifts in the pauses; it exits 1 on FAIL).`
const HOUSE_RULE = `House rules: the House rules in your manual (claims, regulated categories, disclosure, AI honesty and labels, children, data, money and publishing) are the ones in the quy-tac-nha skill (${HOUSE}), the same for every agent, always apply, and win over owner notes, defaults and any skill (FTC defaults in a skill included).`
const LINK_RULE = 'Link rule: use only the affiliate link the owner sent (in the brief or the owner notes), copied word for word. Never build, shorten or guess a link, and never build a partner or affiliate code. Until the owner sends one, write [LINK].'
const NEVER_POST = 'Nothing is posted: never publish, schedule or upload anything to any platform or account. The owner posts by hand.'
// Owner decision (26/10/2026): the owner adds the ad disclosure and the AI label when posting.
const NO_LABELS = 'Labels (owner decision, 26/10/2026): put no ad disclosure and no AI label in anything delivered for posting: no chip or text on the video, and no "#QuangCao", "Quảng cáo · Link tiếp thị liên kết" or "Nội dung có sử dụng AI" line in the caption, the pinned comment, the replies or the message templates. The owner adds them when posting. The tips file keeps one reminder line, under NHÃN QUẢNG CÁO + NHÃN AI, to switch on the platform\'s branded-content and AI settings. This wins over any older manual line about chips or label lines.'
const RULES = [ALWAYS_VOICE, ALWAYS_MUSIC, HOUSE_RULE, LINK_RULE, NEVER_POST, NO_LABELS].join('\n')

const VIDEO_SCOPE =
  'Your global frontend / web-design instructions (taste-skill, ui-ux-pro-max, Artlist images, website screenshots) are meant for websites. ' +
  'This is video work: follow your manuals.'

// p = '' for the shared product run (chung/), else the platform this run is for.
// opts.quick = a short step that needs only part of the manuals; opts.alsoWrite = one more file this run may write.
function role(key, p, opts) {
  const { quick, alsoWrite } = opts || {}
  const r = AGENTS[key]
  const lines = [
    `You are ${r.name} of the affiliate video team. Project folder: ${BASE}. This is the single video flow (video-pipeline): one research, one idea and one master video per product, then one edit per platform the owner picks.`,
  ]
  if (quick) {
    lines.push(`Your operating manual is ${manual(r.skill)} and your platform manual is ${platformManual(r.skill, p)}. This is a quick step: read their House rules and the parts this task needs, not the whole manuals.`)
  } else {
    lines.push(
      `Your operating manual is ${manual(r.skill)}. Read it in full before anything else and follow it, including its House rules and Done checklist. ` +
        `Your shared skills are in ${K('skills', r.skill, 'references')}; when a manual or this task names a skill, read that file by path. Install nothing.`,
    )
    if (p) {
      lines.push(
        `This run is for ${NAME[p]} ONLY. Your platform manual is ${platformManual(r.skill, p)}: read it in full too; where it differs from the main manual, it wins. ` +
          `Platform-only skills are in ${K('skills', r.skill, 'references')}.`,
      )
    }
  }
  if (p) {
    lines.push(`Paths in your manuals that say output/<slug>/ mean ${SP(r.out, p)}.`)
    lines.push(
      key === 'edit'
        ? `Write only inside ${SP(r.out, p)}, the results folder ${P('results', p)}, and your row in ${trackerOf(p)}${alsoWrite ? `, plus ${alsoWrite}` : ''}. Other platforms may be editing at the same time: never write in another platform's folders.`
        : `Write only inside ${SP(r.out, p)}${alsoWrite ? `, plus ${alsoWrite}` : ''}.`,
    )
  } else {
    lines.push(`This is the SHARED run for the product: it belongs to no platform. Paths in your manuals that say output/<slug>/ mean ${SP(r.out)}. Write only inside ${SP(r.out)}, outside its platform folders${alsoWrite ? `, plus ${alsoWrite}` : ''}.`)
  }
  // The owner asked (2026-10-19) that every agent read the .md files carefully and follow them.
  lines.push(
    `Read every .md file your task names (the brief ${brief}, the sheets, the skills) in full, not skimmed, and follow them. ` +
      'The owner updates the brief during a run, so read it again just before you write your final files; where it differs from these notes, the brief wins.',
  )
  lines.push(
    'You run inside an automated workflow and cannot ask the owner anything. When something needs the owner (information, a decision, money, an install or a login), ' +
      'skip that part, finish the rest where you can, and list it in your result.',
  )
  lines.push(`This run's project folder is ${BASE}. If your agent definition names another folder, use this one.`)
  lines.push(
    `Work in as few turns as you can without skipping anything: send independent tool calls together in one message (file reads, greps, searches, web fetches, quotes, ffprobe or ffmpeg runs, Edits to different places); after wc -l, request every chunk of a long file in the same message; load the tools and the skills your manuals name for this task in your first turns; in a browser, navigate, wait and extract in one browser_run_code_unsafe call that also checks for a login wall or captcha and returns the visible text your fields need. Only a step that needs an earlier result waits for it. ` +
      'Two exceptions: paid calls go one at a time (quote, check the running total, then make the call, in your manual\'s spend order), and pages on Facebook, Instagram, TikTok and Threads still load one at a time; command-line metric fetches follow your manual\'s stop-on-429 rule.',
  )
  lines.push(
    'Keep your result short: status, paths, blockers, decisions, approvals and cost, with free-text notes of at most 3 lines; the detail stays in your files. The limit is for notes only: it never shortens a field your task asks for, and your task\'s own result instructions come first.',
  )
  lines.push(
    `Machine facts (/phong-setup writes the current list to ${P('.phong', 'moi-truong.txt')}: read it before running tools, don't re-diagnose what it says, and where it differs from this line, the file wins): use Bash, not PowerShell, for listings and file searches, and keep find and grep inside the project folder (this doesn't limit web research or reading a file your task names elsewhere); run Python as "python -X utf8" and pass it Windows paths (cygpath -w); curl to api.elevenlabs.io needs --ssl-no-revoke, or use Python; Higgsfield: the MCP, never the CLI (no workspace is selected); the plugin's scripts are in ${K('scripts')} and its templates in ${K('templates')}.`,
  )
  lines.push('Files named fix-plan-*.md or fix-plan-*.py in an output folder are a fixer\'s working notes: only a fixer resuming its own checkpoint reads them; never treat them as content, and never copy them into results.')
  lines.push(`Product slug: ${slug}. Today: ${today || 'unknown, so check it with the date command'}.`)
  lines.push(RULES)
  if (key === 'video' || key === 'edit') lines.push(VIDEO_SCOPE)
  if (notes) lines.push(`Owner notes for this run (they override defaults, never the House rules):\n${notes}`)
  return lines.join('\n')
}

// One shared counter for writers, reviewers and fixers, so counts never disagree between them.
const COUNTER = K('scripts', 'content', 'kiem-tra-noi-dung.py')
const COUNT_WRITE = `Count with python -X utf8 ${COUNTER} (don't write your own counter): its script mode on script.md with --platform tiktok (the rough cut follows TikTok, the strictest safe zone), and its must mode for every mandatory line with --where set to exactly the places your manual requires for that line. Fix every FAIL before you return. Never shorten or reword a mandatory verbatim line (disclaimer, disclosure, "Bé mẫu minh họa", the offer) to clear one: split it across on-screen chunks instead.`
const COUNT_REVIEW = `run the same checker (python -X utf8 ${COUNTER}: script mode on script.md with --platform tiktok, must mode for each mandatory line) and report its numbers, but still read and judge every line yourself; recount anything that looks wrong, and report a disagreement instead of accepting it.`

// ---------- prompts: check ----------
const checkTask = () => `You check whether the affiliate video team at ${BASE} is ready for the video-pipeline flow. Change nothing, install nothing, spend nothing, and never print secrets or the account email. Read ${P('.phong', 'moi-truong.txt')} first; don't re-diagnose what it already says.
Report each item as ok or not ok, with a short detail:
- The four agent manuals (${['nghien-cuu', 'noi-dung', 'bien-kich', 'dung'].map(manual).join(', ')}) and ${HOUSE}; the 4 platform manuals (references/facebook.md, instagram.md, tiktok.md, threads.md) of nghien-cuu, noi-dung and dung (bien-kich has none on purpose: Agent 3 makes one platform-neutral master); ${LOI_NOI_VIET}; ${skill('hf-ugc', 'SKILL.md')}; ${voiceGuide}; ${P('results')} with its four platform folders.
- Tools: "yt-dlp --version", "ffmpeg -version", the Higgsfield MCP balance tool (plan and credits only), the pinned HyperFrames ("npx --no -- hyperframes@0.8.177 --version") and the toolkit folder ${K('templates', 'bo-cong-cu')}, the template ${templateUgc}, the checkers ${videoCheck}, ${musicCheck} and ${qaAuto}, whether ~/.elevenlabs-key exists (don't read it), and whether the ScrapeCreators key the scrapecreators-api skill names is set (don't print it).
- Agent files: for every file in ${K('agents')}${SEP}*.md, whether it starts with "---" and a line feed (LF) and contains no carriage return (CR, \\r) anywhere; and whether each agent type this flow calls has its file: ${AGENT_TYPES.map((t) => `${t}.md`).join(', ')}. Check them all with one command (for example a python -X utf8 -c one-liner that reads each file as bytes). Put one entry per file in agent_files, plus an entry with exists false for each of the named files that is missing. Report only, fix nothing; the flow calls the room's agents (plugin agents, as ${AGENT_NS}<name>), no longer the studio's research-*, affiliate-* and edit-video-* files.
${slug ? `- Product "${slug}": whether ${productFacts} exists; which of the four ${SP('nghien-cuu', '<platform>', 'competitor-sheet.md')} exists (that is the scraped platform) and its top3/ folder; ${teardownMd} and ${optionsMd}; ${scriptMd} and ${bible}; ${roughCut} and ${editPackage}; for each platform, renders in ${SP('dung', '<platform>', 'final')} and its delivery: a folder in ${P('results', '<platform>')} named "<fb|ig|tt|th> <label> (<DD-MM-YYYY HHhMM>)" whose stamp matches the delivery stamp in ${SP('dung', '<platform>', 'edit-log.md')} (the owner may have renamed folders, so match by the stamp, not the full name).` : `- No product was named: list every product folder in ${P('san-pham')} that has a brief.md (skip the folders whose names start with _: the examples and the shop context), with the same status for each; find each delivery the same way: a folder in ${P('results', '<platform>')} named "<fb|ig|tt|th> <label> (<DD-MM-YYYY HHhMM>)" whose stamp matches the delivery stamp in ${P('san-pham', '<slug>', 'dung', '<platform>', 'edit-log.md')}.`}
Set ready from the team items and agent files only: a product's status (an open edit, a delivery you can't match) never makes ready false; report it under that product in products, never as an item in checks.
For each product, set product_facts, scraped_platform ("none" if nothing was scraped) and next_stage, one of: "research", "teardown", "pick option", "script", "approve credits", "master", "approve rough cut + platforms", "edit", or "done: <results folders>".`

// ---------- prompts: research (the ONE platform) ----------
const fileCheckTask = () => `You check one file for the affiliate video team. Project folder: ${BASE}. Change nothing and read no other file.
Does ${productFacts} exist, and is it non-empty? Check with a single listing (Bash ls -l, or Glob); don't read the file. Return product_facts true or false.`

// Research has no review round (owner: exactly two, the combined script review and the final QA), so Agent 01's
// own tasks end with these self-checks.
const LINK_CHECKS = `- Every link opens (post, ad and source links): a dead one is replaced, or the item is dropped and the gap stated.
- Every metric and fact has its source and the date it was read.`

const FACTS_CHECKS = `${LINK_CHECKS}
- Price, offers with exact conditions and expiry, label facts and the regulated flag match the product page or the brief, each with a source and a date; for a regulated category, the current Vietnamese rules are recorded with sources.
- Real product photos are saved in photos/ and listed with their sources; any photo with claim overlays, before/after faces or other sellers' watermarks is flagged as not usable.`

// The approved paid data tools, in every research prompt.
const paidLine = () =>
  `Paid data tools: ScrapeCreators is approved by default for this run; ${paidTools.length ? `the owner also approved ${paidTools.join(', ')} for this run; stay within any limit in the owner notes` : 'no other paid tool is approved for this run, so use only the free routes for anything else'}.`

const factsTask = () => `${role('research')}

TASK: the product facts for the brief ${brief}, once per product. Do "Before every run" and the product part of your workflow only: the product facts with sources, the real product photos, and the brief's gaps you can source. Find no competitor posts in this run: a ${NAME[pl]} research run is scraping at the same time.
- Write ${productFacts} (section 0 of your output template, plus "Sources & coverage" for the product page), the photos into ${photos} (01.jpg, 02.jpg, … with their source URLs), and raw files into ${SP('nghien-cuu', 'data')}.
- Files from an earlier, interrupted run may already be there. Reuse what is still valid.
- If the brief has no product page URL, do no research: return status "blocked" and say so. A missing affiliate link isn't a blocker: set product.affiliate_link to "missing".
- If the product is in a regulated category, check the current Vietnamese rules for it (House rule 2) and record them with sources.
- ${paidLine()}${selfCheck(FACTS_CHECKS, true)}
For this check, open each source link once to confirm it opens.`

const ADLIB_CHECKS = `- ${metaAdLib} follows the template in your manual's Meta Ad Library section: searches and coverage (requests and credits used, blocks), the ads by placement with their library link, advertiser, start date and longevity, the patterns and a do-not-copy list; no reach claims from the Ad Library (it shows dates, not impressions).`

const researchChecks = () => `${LINK_CHECKS}
- The top 3 ${NAME[pl]} ${hasAdLib(pl) ? 'posts or ads' : 'posts'}, IDs ${PREFIX[pl]}1-${PREFIX[pl]}3, ${posts.length ? `the owner's ${posts.length} post(s) first in the owner's order${posts.length < 3 ? ', then the others' : ''}` : ''}${posts.length === 3 ? '' : `${posts.length ? ' ' : ''}ranked by proven reach (views, saves, shares and replies, or ad longevity and copies)`}, or a stated reason for fewer; each has the reason it made the top 3 written next to it${posts.length ? ' ("the owner\'s pick" for the owner\'s posts)' : ''}, and is easy to replicate (no real face or actor needed, no before/after, no other brand named) or flagged.${niche ? `\n- ${N('nganh.md')} lists this product and its top 3 links under today's date; no post used for an earlier product of the category was picked again, unless the owner sent it.` : ''}
- Each one has a working link, account, date, format, metrics with their source and date, the hook (its first 3 s), why it works and what to borrow, and a match level (exact product, competitor or similar product) with how it fits our product; any idea that depends on something our product doesn't have, or would borrow another product's claims or offers, is flagged.
- Each one has its folder in top3/: post.md (the link, and the metrics with their source and date), its transcript (or the reason there is none, for example no speech), and its first-3-s frames (yt-dlp, then ffmpeg fps=2 over 0-3 s).
- ${NAME[pl]}'s reach signals with sources: hashtags or topic tag, posting times, sounds where they apply, link placement; customer words verbatim, aggregated and anonymous.
- "Sources & coverage" is honest about blocks, and there is a do-not-copy list.${hasAdLib(pl) ? `\n${ADLIB_CHECKS}` : ''}`

// Facebook, Instagram and Threads: the Meta Ad Library pass runs inside the same research agent, before the top 3.
// Skipped when the owner sent all 3 posts; reused from the category cache when that is fresh (owner 25/10).
const adlibStep = () =>
  posts.length === 3
    ? `- Meta Ad Library: skipped, because the owner sent all 3 posts. Write no meta-ad-library.md; set meta_ad_library to "skipped: the owner sent the posts" and ads_found to 0.`
    : `- Meta Ad Library first (automatic for Facebook, Instagram and Threads)${niche ? `. Category ${niche}: if ${N('meta-ad-library.md')} is fresh (${FRESH}), copy it to ${metaAdLib} with a line saying it was reused from the category and its date, and search only for this product's own brand and exact product; otherwise make the full pass below, then copy the result to ${N('meta-ad-library.md')} with ${stampLine}` : ''}: follow the Meta Ad Library section of ${manual('nghien-cuu')} ("Meta Ad Library chung": its method and its template) with the skill ${skill('ad-library-teardown', 'SKILL.md')}. Use the scrapecreators-api skill first; open Ad Library in the browser only for gaps, never paste whole pages into context. Write ${metaAdLib}, with the raw JSON in ${SP('nghien-cuu', 'raw')}. If that file is already there from an earlier run, read it first and search only for what it doesn't cover. The stop rules apply (429, login walls, captchas): record what was blocked, never bypass. The top 3 may include ads from it: tag each as an ad, with its library link, start date and longevity (long-running is "likely profitable", never "proven").`

// The extra places a research run may write: the shared Meta Ad Library file, and the category folder.
const researchWrites = () => [hasAdLib(pl) && posts.length < 3 ? `${metaAdLib} and the raw folder beside it` : '', niche ? `the category folder ${N()}` : ''].filter(Boolean).join(', plus ')

// The owner's own posts (owner 25/10, optional): they fill the top 3 first, with no search or ranking for them.
const ownerPostsStep = () =>
  `- The owner sent ${posts.length === 1 ? 'this post' : `these ${posts.length} posts`} to use: ${posts.join(' · ')}. ${posts.length === 1 ? `It is ${PREFIX[pl]}1` : `They are ${PREFIX[pl]}1-${PREFIX[pl]}${posts.length} in this order`}: no search and no ranking for ${posts.length === 1 ? 'it' : 'them'}; the reason in the top 3 is "the owner's pick", and the match level, metrics, transcript and frames are filled in as for any post. If one doesn't open or isn't a video, say so in gaps and keep its slot. ${posts.length < 3 ? `Find the other ${3 - posts.length} by the rule below.` : 'Search for no other posts.'}`

const nicheResearchStep = () =>
  `- Category ${niche}: read ${N('nganh.md')} if it exists. Posts it lists were used for earlier products of this category: pick new ones (a post the owner sent is used anyway). After writing the sheet, add this product (slug, today's date) and its top 3 links to it, creating it if missing with the heading "# Ngành hàng: ${niche}" and ${stampLine}.`

const scrapeTask = (haveFacts) => `${role('research', pl, researchWrites() ? { alsoWrite: researchWrites() } : null)}

TASK: the ${NAME[pl]} research for the brief ${brief}. Scrape ${NAME[pl]} only: the owner named this one platform.
- ${haveFacts ? `Read the product facts in ${productFacts} and the photos in ${photos}.` : `The product facts are being written at the same time into ${productFacts}: read them if they are there when you need them; otherwise work from the brief and the product page, never write in ${SP('nghien-cuu')} outside ${SP('nghien-cuu', pl)}${hasAdLib(pl) ? ' (except meta-ad-library.md and its raw folder)' : ''}, and say so in notes.`}
- Skills by path: ${skill('scrapecreators-api', 'SKILL.md')} first, ${skill('outlier-post-finder', 'SKILL.md')} and ${skill('transcript-intelligence', 'SKILL.md')}. Skip comment-mining, competitor-profiling, trend-discovery and the other heavy research skills. Save the API's raw JSON in ${SP('nghien-cuu', pl, 'data')} and keep only the extracted fields in context; open ${NAME[pl]} pages in the browser only for gaps the API can't cover.
- ${paidLine()}
${hasAdLib(pl) ? `${adlibStep()}\n` : ''}${posts.length ? `${ownerPostsStep()}\n` : ''}${niche ? `${nicheResearchStep()}\n` : ''}${posts.length === 3 ? `- The top 3 are the owner's 3 posts, ${PREFIX[pl]}1-${PREFIX[pl]}3.` : `- Find the ${posts.length ? `other ${3 - posts.length} of the ` : ''}top 3 ${NAME[pl]} ${hasAdLib(pl) ? 'posts or ads' : 'posts'} (IDs ${PREFIX[pl]}${posts.length + 1}-${PREFIX[pl]}3), by the owner's pick rule: the strongest proof of reach, easy to replicate. One doesn't have to be about the exact product: a competitor or a similar product (same category, need or buyer) counts when its idea carries over. Write next to each the reason it made the top 3.`}
- For each one, make ${top3Of(pl)}${SEP}<ID>\\ with post.md (the link, account, date, and the metrics with their source and the date read), transcript.txt (or the reason there is none), and frames\\ with the first 3 s (download with yt-dlp, then ffmpeg -vf fps=2 over 0-3 s). Keep the downloads in the data folder, never in results.
- Write ${sheetOf(pl)} (the shared template with only the ${NAME[pl]} section filled in; section 0 points to the facts file), with ${NAME[pl]}'s reach signals and customer words. Reuse valid files from an earlier, interrupted run.
- The stop rules apply (HTTP 429, login walls, captchas, blocks): record what was blocked under "Sources & coverage". Never bypass them.
In the result, keep each post's fields to one short line (metrics like "120k views · 3.1k likes · 30-09-2026"); folder is its top3 path${hasAdLib(pl) ? '; meta_ad_library is the path of meta-ad-library.md and ads_found the number of ads in it' : ''}.${selfCheck(researchChecks(), true)}
For this check, re-read your files and open each link once to confirm it opens (one page at a time; the stop rules still apply); otherwise re-open a platform page only to fill a gap you found.`

// ---------- prompts: teardown (Agent 02, shared) ----------
const TEARDOWN_CHECKS = `- Each of the top 3 posts is broken into Hook (the first 3 s: fear, curiosity or a striking image, from its frames and transcript), Problem, Solution & Benefit (how the features are woven in) and CTA (offer or ask).
- One framework/template merged from the three, with timings, and a hook scorecard that scores each post's hook and each option's hook.
- Options A, B and C differ in angle or hook type; each has an angle, a spoken hook of at most 12 words, an on-screen hook of at most 7, a timed beat outline of 25-35 s, the CTA with the real offer, and a score.
- One recommended pick by the owner's rule, with one line on why.
- Every audience-facing line reads like native Vietnamese (the humanizer style); no wording copied from the competitors' captions.`

// The category cache (owner 25/10): a fresh framework is updated with the 3 new posts instead of rebuilt.
const nicheTeardownStep = () =>
  `- Category ${niche}: if ${N('framework.md')} is fresh (${FRESH}), read it first: the framework and hook scorecard from earlier products of this category. Tear the 3 new posts down as usual, then UPDATE that framework with what they add (keep what still holds, mark what changed) instead of building one from zero; the options come from the updated framework. If it is missing or stale, build the framework from the 3 posts. Either way, write the framework and the hook scorecard to ${N('framework.md')} too, with ${stampLine} and the products it now covers.`

const teardownTask = () => `${role('content', '', niche ? { alsoWrite: N('framework.md') } : null)}

TASK: the TEARDOWN for the brief ${brief}. Research scraped ONE platform: its sheet is whichever of these exists (normally exactly one): ${PLATFORMS.map(sheetOf).join(', ')}, with the top 3 posts in top3\\ beside it (link, metrics, transcript, first-3-s frames). Use that sheet and set scraped_platform to its platform. If none exists, return status "blocked": research must run first. Never invent research.
- If ${metaAdLib} exists (the Meta Ad Library pass of a Facebook, Instagram or Threads research), read it too: some of the top 3 may be ads, and its patterns and do-not-copy list apply.
- Read ${productFacts} and the photos in ${photos}, and these skills by path: ${skill('video-ad-analysis', 'SKILL.md')} (the teardown sheet), ${skill('ugc-factory', 'frameworks', 'ugc-ad-structure.md')} (the 5 beats), ${skill('creative-mechanics')}, ${skill('hook-tactics')}, ${skill('hook-voice-patterns')}, and ${skill('hook-writing')} (for the options only). Don't use copywriting-frameworks, creative-strategy-engine, ad-creative or content-angle-ranker.
- Write ${teardownMd}: for each of the 3 posts, Hook (the first 3 s: fear, curiosity or a striking image; look at its frames and read its transcript), Problem, Solution & Benefit (how the features are woven in) and CTA (offer or ask); then ONE framework/template merged from the three, with timings; then a hook scorecard.${niche ? `\n${nicheTeardownStep()}` : ''}
- Write ${optionsMd}: options A, B and C for our product, built on the framework: angle, spoken hook and on-screen hook, a timed beat outline of 25-35 s, the CTA with the real offer, and a score; then one recommended pick by the owner's rule (easy to make well with our real photos and budget: no real face or actor, no before/after, no other brand named; closest to the post with the strongest proof of reach; the brief's owner notes), with one line on why.
- These are short outlines: no delivery notes and no full script (Agent 03 writes script.md from the pick).
- Write every audience-facing line in the humanizer style as you go (${HUMANIZER}).
- If the product is in a regulated category, put the approved-claims question in decisions_needed.
In the result, each option has its id (A, B or C), angle, hook, screen_hook, beats (one line), cta, score and why; recommended is one letter, and framework is one line.${selfCheck(niche ? `${TEARDOWN_CHECKS}\n- ${N('framework.md')} holds the updated framework and hook scorecard, with today's "Cập nhật:" line and the products it covers.` : TEARDOWN_CHECKS, true)}`

// ---------- prompts: script (Agent 03, shared) + the ONE combined review ----------
const SCRIPT_CHECKS = `- Facts: every number, price, code, offer, condition, date and expiry matches the brief or the product facts exactly.
- Compliance (the compliance-checker skill, with the House rules winning over its FTC defaults): no cure or absolute claims; comparisons have proof; the disclaimer verbatim wherever the category requires it, on screen and in the voiceover; no ad disclosure and no AI label line anywhere in the copy (owner decision, 26/10/2026: the owner adds them when posting); an independent partner's voice; no AI person shown as a customer or given first-person results; the children rules and every owner decision in the brief.
- Link: only the owner's link, word for word, or [LINK]; never a built partner code.
- script.md is the single source: every voice line, the base caption and every on-screen text live there, and the storyboard points to it instead of copying it.
- The spoken lines passed the humanizer and then loi-noi-viet (sections A and B): native, spoken, emotional Vietnamese, one way of addressing the viewer, numbers written as words, a delivery note on every voice line; no wording copied from the competitors' captions.
- Hook: spoken at most 12 words, on screen at most 7; on-screen chunks at most 45 characters; the beats add up to 25-35 s and every line has a scene; it follows the picked option and the teardown framework.
- Voice plan: the approved voice in giong-doc.md, recorded in long inputs (loi-noi-viet section C), never line by line.
- Music plan: a NEW track for this product (owner rule: a different track for every product), named and quoted; a kho-nhac track only as an offer the owner listens to at gate 2 (music.library_file), never a track ${musicUsed} lists for an earlier product without that offer, and its licence.md covers this use; audible: carve 0.45, the bed 10-12 dB under the voice, lifts in the hook, the pauses and the end.
- The base caption is a fenced code block under a "Caption" heading in script.md (the automatic QA reads it there).
- Rough-cut plan: 9:16, 25-35 s, all text inside TikTok's safe zone, no platform chips.
- Quote: every paid item has its quote and parameters (Higgsfield MCP with get_cost: true), the totals add up, the balance is stated, and there are three plans: full, cheaper and free; a UGC-preset trial, if quoted, names the preset, its credits and what it makes; nothing has been generated yet.`

const scriptTask = () => `${role('video')}

TASK: the SCRIPT run for option ${choice}. Option ${choice} was picked at gate 1 in ${optionsMd}; the framework is in ${teardownMd}. Generate nothing in this run: no images, video, audio or voice tests.
- Skills by path: ${skill('ugc-factory', 'SKILL.md')}, ${skill('video-spec-sheet', 'SKILL.md')}, ${skill('compliance-checker', 'SKILL.md')}, the humanizer ${HUMANIZER} and loi-noi-viet ${LOI_NOI_VIET}. The script rules are the ones in ${platformManual('noi-dung', '<platform>')} for the platform research scraped (teardown.md names it). Don't use tiktok-script-writer.
- Write ${scriptMd}, the single source for every voice line, the base caption and every on-screen text: a timed table (time, scene, voice line with its delivery note, on-screen text), then the base caption (with no disclosure and no AI line: the owner adds them when posting) as a fenced code block under a "## Caption" heading (Agent 04 adapts it per platform; the automatic QA compares each platform's caption with it word for word). Every spoken line goes through the humanizer and then loi-noi-viet sections A and B before you finish.
- Write ${bible}: the storyboard (real product photos as the start frames, each shot with its source and prompt; it points to script.md for the words instead of copying them), casting with the approved voice in ${voiceGuide} and the long-input voice plan (loi-noi-viet section C), the music plan (below; with the carve rule), the rough-cut spec (9:16, 25-35 s, all text inside TikTok's safe zone, no platform chips; built as a HyperFrames project from the template ${templateUgc}, which Agent 04 continues), and the cost plan. Write the art direction in ${vibe}.
- Music (owner rule, 25/10): every product gets its own track, different from the earlier videos'. Read ${musicUsed} (which kho-nhac track went into which product) and each track's licence.md in ${musicStore}. Plan a NEW track for this video (mood, tempo, energy curve; ElevenLabs music with the owner's key, or Higgsfield generate_audio within the credits) and quote it in every plan (credits, or the ElevenLabs cost in other_cost): that is music.new_track and music.new_cost. Only if a kho-nhac track fits this video as well as a new one would (mood, tempo, energy, and its licence.md covers this use), also offer it: music.library_file (its full path), library_why (one line) and library_used_by (the products it went into, from da-dung.csv). The owner listens to it at gate 2 and decides; never plan a library track without offering it.
- Quote: quote every planned paid call with the Higgsfield MCP generate tool and get_cost: true, with exactly the parameters of the real call (quotes are free; the batch tools don't take get_cost, so quote each call on its own), plus the ElevenLabs characters. Read the MCP balance at the start and the end of this run and write both; a charge made by this run is a blocker. Give three plans with totals: full (with one retake allowance), cheaper, and free (HyperFrames motion graphics from the real product photos only, 0 credits). The brief's budget line or the owner notes cap the total; the balance caps everything.
- Higgsfield UGC preset (optional trial, owner 2026-10-25): if this video is a UGC-style ad (a person talking, unboxing or product demo), also price one finished ad from a Higgsfield preset (Marketing Studio / Ads Studio quote tools, read-only) and put it in quote.ugc_preset: the preset name, its credits, and what it makes (what it would replace in the hand edit, and the trade-offs, also written in production-bible.md). Otherwise leave quote.ugc_preset out. Never generate it in this run: the owner approves it at gate 2, and the master run makes it.
- List installs, paid voices and anything else that needs the owner in approvals_needed.
- If option ${choice} isn't in options.md, or the brief lacks a mandatory element, return status "blocked" with what's missing.
- ${COUNT_WRITE}
In the result, quote.full, quote.cheaper and quote.free each give credits and one line on what that plan makes; music gives the new track and its cost, plus the library offer only when there is one; link is the owner's link word for word, or [LINK].${selfCheck(SCRIPT_CHECKS)}`

const scriptReview = () => `You are the ONE combined review of the video script before any credits are spent: compliance and facts, AND native spoken Vietnamese, for an affiliate video team posting in the brief's market (default Vietnam). Project folder: ${BASE}. Don't edit any file and generate nothing. Make no Higgsfield, ElevenLabs or other paid-tool call at all, not even a quote or a balance read (owner, 25/10: a reviewer's quote probe with get_cost in the wrong place ran a real 1-credit job): check the quote by its arithmetic and by the call parameters written in production-bible.md.

Review ${scriptMd}, ${bible} and ${vibe} against the House rules in ${HOUSE} and ${manual('bien-kich')}, the brief ${brief}, the facts ${productFacts}, option ${choice} in ${optionsMd}, the framework in ${teardownMd}, and the do-not-copy list in the competitor sheet that teardown.md names. Do all of it in this one pass:
- Compliance: apply ${skill('compliance-checker', 'SKILL.md')}; where its FTC defaults differ from the House rules, the House rules win.
- Language: apply the humanizer ${HUMANIZER} and then loi-noi-viet ${LOI_NOI_VIET} (sections A-C) to every spoken line and every on-screen text.
- Counts: ${COUNT_REVIEW}
Check:
${SCRIPT_CHECKS}
Start each issue's "where" with [compliance], [language], [counts] or [quote], then the file. Severity: blocker = breaks a House rule or the law, states a wrong fact or a wrong cost, or would sound like an ad or TTS; fix = should change; nit = optional.
${REVIEW_PACE}`

const scriptFix = (issues) => `${role('video')}

TASK: the combined review checked your script for ${slug}. Apply every item below in place (script.md first, since it is the single source; then the storyboard and vibe.md), keep everything else as it is, and still generate nothing. If an item changes a paid call, re-quote it (get_cost: true) and update the three plan totals. If you disagree with an item, leave it and explain why in notes.
${bullets(issues)}
${checkpoint(V(), issues)}
${COUNT_WRITE}
Return the result for the updated files, with the quote and the music.`

// ---------- prompts: master (Agent 03, shared) ----------
// Before any paid call (owner 25/10): the balance must still cover what this product may spend.
const balanceTask = () => `You read two numbers for the affiliate video team and change nothing. Project folder: ${BASE}. Generate, quote and buy nothing, and never print secrets or the account email.
- balance: the current Higgsfield credit balance, from the Higgsfield MCP balance tool (read-only).
- spent_so_far: the credits this product's master already spent in earlier runs: the running total in the take log of ${bible} (0 when there is no take log or no paid take yet). Read only that part of the file.
Return both as numbers.`

const musicStep = () =>
  musicPick === 'library'
    ? `Music: the kho-nhac track the script stage offered in ${bible} (music.library_file), which the owner listened to and approved at gate 2. Use that track and no other. Add a row to ${musicUsed} (track,slug,date,note), creating the file with that header if it is missing.`
    : `Music: make the NEW track planned for this product in ${bible} (the owner approved its cost at gate 2; ElevenLabs music with the owner's key, or Higgsfield within the cap), never a track ${musicUsed} lists for an earlier product. Save it in ${musicStore}${SEP}<track-name>\\ with its licence.md (source, plan, date, where it may be used), and add a row to ${musicUsed} (track,slug,date,note), creating the file with that header if it is missing.`

const masterTask = () => `${role('video', '', { alsoWrite: `the music library ${musicStore} (this product's new track folder and its row in da-dung.csv)` })}

TASK: the MASTER run. The owner approved ${credits > 0 ? `up to ${credits} Higgsfield credits at gate 2: a hard cap for everything this run makes` : '0 credits: free only, so make no paid calls at all and build the master from the real product photos with HyperFrames motion graphics'}. Work from ${scriptMd} (the single source for the words) and ${bible}.
- Follow "Video run · production", "Voiceover" and "Hand-off to Agent 4" in your manual: moodboard stills and keyframes into ${V('keyframes')}, then clips into ${V('clips')}, within the cap; take QA.
- Quote every paid call first (get_cost: true) and keep a running total in the take log. If the next call would pass the cap, don't make it: return status "needs_approval" with that quote in pending_quote. Read the MCP balance before your first paid call and after the last, and give balance_before, credits_spent and balance_after. If the balance before is lower than what the cap still allows (the cap minus what the take log shows already spent), make no paid call at all: another session may have spent the credits, so return status "needs_approval" with pending_quote "balance <balance> is below the <amount> credits still approved".
- Voice: first run every spoken line through the humanizer and then loi-noi-viet (if a line changes, update script.md first), then record it with ElevenLabs v3 and the approved voice in ${voiceGuide}, in long inputs (loi-noi-viet section C: a whole beat or the whole script per call, never line by line), into ${V('voice')}; re-take a flat take.
- ${musicStep()}
- Rough cut, built once (owner 25/10): make it a HyperFrames project in ${masterHf}: copy the template ${templateUgc} there and read ${skill('hf-ugc', 'SKILL.md')} first (the pinned HyperFrames 0.8.177 CLI and the render rule). Lay the kept takes, the on-screen text from script.md, the voice and the music on its timeline, and render it to ${roughCut}: 9:16, 25-35 s, all text inside TikTok's safe zone, no platform chips (Agent 04 adds them), audible music by the music rule above. Render the voice and music stems from the same timeline into ${V('stems')} and run the stem check on them. Agent 04 continues in a copy of this project for the first platform instead of rebuilding the timeline, so keep it clean and easy to continue: one track per kind (video, voice, music, SFX), named clips, no dead layers. It is platform-neutral: the owner approves it at gate 3, then picks the platforms.
- ${ugcPreset ? `UGC preset (the owner approved it with ugcPreset): also make the finished ad from the Higgsfield preset priced in the script stage (production-bible.md), with the real product photos, into ${V('ugc-preset')}. It counts against the same cap: quote it first, and if it would pass the cap, return "needs_approval" with that quote. It is a trial to compare with the hand edit, so it never replaces the rough cut.` : 'Don\'t make the UGC-preset ad: the owner didn\'t approve it for this run (ugcPreset is off).'}
- Write ${editPackage}: the HyperFrames project ${masterHf} and how it is laid out, every asset with its path, the voice files, the music track with its source and licence (the one the owner approved for this product), the timings, and what the rough cut holds, so Agent 04 can continue from it.
- If assets exist from an earlier run, redo only what's missing and what the owner notes ask for.
In the result, rough_cut is the full path of rough-cut.mp4, length_s its length, and music the track with its licence${ugcPreset ? '; ugc_preset_ad is the full path of the UGC-preset ad' : ''}.`

// The master's HyperFrames project, for the first platform's edit (owner 25/10: built once, continued by Agent 04).
const fromMasterLine = (p) =>
  `Start from the master's HyperFrames project ${masterHf} (Agent 03 built the rough cut in it): copy it into ${E(p, 'hf')} and continue in your copy; never change the master's files. Add the captions, the SFX, ${NAME[p]}'s chips and safe zones and the final mix on the same timeline; don't rebuild what is there. Only if that project is missing or doesn't render, rebuild from the edit package with the template ${templateUgc}, and say why in edit-log.md.`

// ---------- prompts: edit (Agent 04, per platform) ----------
// first = the platform a cut was made from (cuts only): its QA also checks what must survive the cut.
// The automatic QA (owner 25/10) runs every scripted check; the agents judge only what a script can't.
const autoQaLine = (p, v) =>
  `- The automatic QA ${qaCmd(p, v)} exits 0 (it changes nothing). It checks the file set, ${NAME[p]}'s specs (size, fps, H.264 and AAC, length), loudness and true peak, black bars, the music stem check ${stemCmd(p, v)} (the bed under speech 8-14 dB under the voice, lifts in the pauses; exit 1 = FAIL), the voice present throughout (no silent stretch over 3 s), the no-music render${p === 'instagram' ? ', that the cover exists' : ''}, and caption.md (its ${NAME[p]} counts, ${v ? `the "Caption ${v}" block of script.md` : "script.md's caption"} word for word, every link in the brief word for word). What it reports OK needs no second check by hand.`

const EDIT_CHECKS = (p, first, v) =>
  [
    autoQaLine(p, v),
    `- Its frame grid (the GRID line), read: captions and platform chips inside ${NAME[p]}'s safe zones, no clipped text, the real product correct, the hook in frame 1, the mandatory overlays (the disclaimer if regulated, lines the brief requires) visible where required, and no disclosure or AI chip anywhere on the video. Grab a single frame with ffmpeg (into a temporary folder outside the project) only to look closer at something the grid shows.`,
    `- Every on-screen text spelled exactly as in ${scriptMd}.`,
    ...(v ? [`- Variant ${v}: the hook (its voice line, the on-screen hook and its caption chunk) is exactly ${v}'s in the "## Variants" section of script.md, and everything after the hook is the same as in the delivered ${NAME[p]} video (shots, lines, captions, the music track and the mix).`] : []),
    ...(first ? [`- The cut from the ${NAME[first]} edit keeps every mandatory line (the disclaimer if regulated, the lines the brief requires) and the CTA with the offer, word for word as in script.md, on screen and in the voice.`] : []),
    `- Music: the track the owner approved for this product (named in ${editPackage} and in ${D(p, v, 'edit-log.md')} with its licence), audible by ear: carve 0.45, lifts in the hook, the pauses and the end.`,
    ...(twoFiles(p) ? [`- ${p}-khong-nhac.mp4 has the voice and SFX but no music.`] : []),
    ...(p === 'instagram' ? ['- instagram-bia.jpg works as the cover the platform manual asks for.'] : []),
    '- The voice sounds human and emotional, its pauses kept; nothing flat, rushed or robotic.',
    `- ${D(p, v, 'caption.md')} is ${v ? `the "Caption ${v}" block of script.md` : 'the base caption from script.md'}, only laid out for ${NAME[p]}'s rules in ${platformManual('noi-dung', p)} (line breaks, the first-line cut, hashtags or topic tag, link placement), with no disclosure and no AI line: caption.md never changes, adds or drops a word of script.md (the khop check); only the owner's link word for word, or [LINK].`,
  ].join('\n')

// The stems and the automatic QA, in every edit and cut.
const stemLine = (p, v) =>
  `Render the voice and music stems from the same timeline (hf-ugc section 5) to ${stemsOf(p, v).voice} and ${stemsOf(p, v).music}. When the renders and caption.md are done, run the automatic QA ${qaCmd(p, v)} (it runs the stem check ${stemCmd(p, v)} among its checks): it exits 1 on any FAIL, so fix and re-run it until it exits 0, and write the stem-check numbers in edit-log.md.`

const renderLine = (p, v) =>
  `Render ${D(p, v, 'final', `${p}.mp4`)}${twoFiles(p) ? ` and ${D(p, v, 'final', `${p}-khong-nhac.mp4`)} (voice and SFX, no music, for an in-app trending sound)` : ''}${p === 'instagram' ? `, and the cover ${D(p, v, 'final', 'instagram-bia.jpg')}` : ''}.`

const captionLine = (p, v) =>
  `Write ${D(p, v, 'caption.md')}: ${v ? `the "Caption ${v}" block of script.md (the base caption with ${v}'s first line)` : 'the base caption from script.md'}, word for word, laid out for ${NAME[p]}'s rules in ${platformManual('noi-dung', p)} (line breaks, the first-line cut, hashtags or topic tag, link placement), with only the owner's link (or [LINK]) and no disclosure or AI line (the owner adds them when posting). Never change, add or drop a word of script.md: if ${NAME[p]}'s length limit can't hold it, list that in decisions_needed (script.md is fixed first). Put the caption in a fenced code block under a "Caption" heading: the automatic QA checks its counts (python -X utf8 ${COUNTER} caption) and compares it with script.md word for word (the khop mode${v ? `, against the "Caption ${v}" block` : ''}); fix every FAIL.${p === 'threads' ? ' Threads: the main post first, then the replies, each labelled.' : ''}`

const editTask = (p, rest) => `${role('edit', p)}

TASK: the full EDIT for ${NAME[p]}, from the master. ${NAME[p]} is the first platform the owner picked, so you make the full HyperFrames edit${rest.length ? `; the ${rest.map((x) => NAME[x]).join(' and ')} version${rest.length > 1 ? 's are' : ' is'} cut from yours right after, so keep your project in ${E(p, 'hf')} clean and easy to re-cut` : ''}.
- Inputs: the rough cut the owner approved at gate 3 (${roughCut}), the edit package ${editPackage} (assets in keyframes, clips and voice beside it), and ${scriptMd}, the single source for the voice lines, captions and on-screen text. Where the rough cut and the edit package disagree, the edit package wins: write the mismatch in edit-log.md.
- ${fromMasterLine(p)}
- Skills: read ${skill('hf-ugc', 'SKILL.md')} first, then hyperframes-audio (the carve), media-use (sound effects only) and video-spec-sheet. Don't use embedded-captions or music-to-video.
- Add what the rough cut leaves out on purpose: ${NAME[p]}'s chips, safe zones, caption style and length, from your platform manual.
- Music: the track in the rough cut and the edit package, which the owner approved for this product at gate 2, mixed by the music rule above. Never switch to another track (owner rule: a different track for every product); if it can't work, put that in decisions_needed. Spend no credits.
- Keep the voice human: the emotional pauses stay; trim only dead air and stumbles. A flat line goes in decisions_needed for Agent 03 (a re-voice updates script.md first); never hide it.
- ${renderLine(p)} Build the project in ${E(p, 'hf')}. Write ${E(p, 'edit-log.md')} with the music source and licence and the stem-check numbers.
- ${stemLine(p)}
- ${captionLine(p)}
- Do your own final QA, but don't create the results folder: an independent QA runs next, then delivery.
- If a project or renders exist from an earlier run, redo only what's missing and what the owner notes ask for.
In the result, renders lists the render paths, caption is the caption.md path, and music names the track and its licence.${selfCheck(EDIT_CHECKS(p))}`

const cutTask = (p, first) => `${role('edit', p)}

TASK: the ${NAME[p]} CUT, from the ${NAME[first]} edit. ${NAME[first]}'s full edit from the master is done: project ${E(first, 'hf')}, renders in ${E(first, 'final')}, notes in ${E(first, 'edit-log.md')}. Cut the ${NAME[p]} version from it instead of editing from zero.
- Copy its HyperFrames project into ${E(p, 'hf')} and work only on your copy; never change ${NAME[first]}'s files.
- Change only what ${NAME[p]}'s platform manual needs: length, safe zones, chips, caption style, cover and the file set. The shots, the voice, the music track and the mix stay unless your platform manual needs a change; the music rule above still holds. Use ${skill('hf-ugc', 'SKILL.md')} for HyperFrames, and no credits: if a change would need a paid call, return "needs_approval" with its quote.
- ${scriptMd} stays the single source for the voice lines, captions and on-screen text.
- Every mandatory line (the disclaimer if regulated, the lines the brief requires) and the CTA with the offer survive the cut, word for word as in script.md, on screen and in the voice.
- ${renderLine(p)} Write ${E(p, 'edit-log.md')}: what you changed from the ${NAME[first]} edit, the music source and licence, and the stem-check numbers.
- ${stemLine(p)}
- ${captionLine(p)}
- Do your own final QA, but don't create the results folder: an independent QA runs next, then delivery.
In the result, renders lists the render paths, caption is the caption.md path, and music names the track and its licence.${selfCheck(EDIT_CHECKS(p, first))}`

// For a platform the research didn't scrape (spec): a quick hashtag and posting-time check, marked unverified.
// With a category (owner 25/10): a fresh reach-<platform>.md in the category folder replaces the lookups.
const reachTask = (p) => `${role('edit', p, niche ? { quick: true, alsoWrite: N(`reach-${p}.md`) } : { quick: true })}

TASK: the quick hashtag and posting-time check for ${NAME[p]}. Write ${E(p, 'reach-check.md')}${niche ? ` and the category's ${N(`reach-${p}.md`)}` : ''} and nothing else.
- If ${sheetOf(p)} exists, the research scraped ${NAME[p]}: copy its reach signals (hashtags or topic tag, posting times, sounds where they apply, link placement) with their sources, mark them "verified (scraped)", set scraped to true, and stop there${niche ? ` (after writing the same signals to ${N(`reach-${p}.md`)} with ${stampLine})` : ''}.
${niche ? `- Else, if ${N(`reach-${p}.md`)} is fresh (${FRESH}), copy its hashtags or topic tag and posting times with their sources and marks (verified or UNVERIFIED as they are there), add "from the category ${niche}, <its date>", make no lookups, set scraped to false, and stop there.\n` : ''}- Otherwise ${NAME[p]} wasn't scraped: read ${trendSkill(p) ? trendSkill(p) : '(Facebook has no trend skill, so skip that part)'} and ${viralNotes(p)}, make at most a few quick lookups, and write the hashtags or topic tag and 2-3 posting times, each marked "UNVERIFIED: not scraped for this product". Set scraped to false.${niche ? ` Then write the same to ${N(`reach-${p}.md`)} with ${stampLine}.` : ''}
In the result, hashtags and times are the lists you wrote.`

// first = the platform this one was cut from, or '' for the full edit.
const videoQA = (p, first, v) => `You are the final QA for the ${NAME[p]} affiliate video${v ? `, hook variant ${v} cut from the delivered ${NAME[p]} edit` : first ? `, cut from the ${NAME[first]} edit` : ''}. Project folder: ${BASE}. Don't edit, generate or render anything, and make no Higgsfield, ElevenLabs or other paid-tool call.

Check every file in ${D(p, v, 'final')}, the stems in ${D(p, v, 'stems')} and ${D(p, v, 'caption.md')} against "Final QA" in ${manual('dung')}, the specs in ${platformManual('dung', p)}, the script ${scriptMd} (the single source for the words), the edit log ${D(p, v, 'edit-log.md')} and the brief ${brief}, with the House rules in ${HOUSE}.
First run the automatic QA yourself: ${qaCmd(p, v)} (it changes nothing). Each FAIL line is a blocker: quote it in the issue. Don't redo by hand what it reports OK (ffprobe, ebur128, the stem check, the caption counts, the word-for-word caption match, the links); spend your time on what it can't judge, starting with its frame grid.
Check:
${EDIT_CHECKS(p, first, v)}
Severity: blocker = must be fixed before delivery; fix = should change; nit = optional.
${REVIEW_PACE}`

const qaFix = (p, issues, v) => `${role('edit', p)}

TASK: the final QA checked the ${NAME[p]} renders${v ? ` of hook variant ${v}` : ''} in ${D(p, v, 'final')} for ${slug}. Fix these items with free local work only (HyperFrames edits, re-renders, ffmpeg) and spend no credits. Don't deliver yet.
${bullets(issues)}
${checkpoint(D(p, v), issues)}
After the fixes, re-render the stems if the mix changed and run the automatic QA ${qaCmd(p, v)}: it must exit 0 before you return.
In decisions_needed, list only the items you couldn't fix for free (they need credits, a re-voice from Agent 03, or an owner choice); leave it empty when everything is fixed.`

// The delivery layout (owner, 25/10). Header order matters: the owner reads the tips file top to bottom.
const TIPS_HEADERS = [
  'CẦN LÀM TRƯỚC KHI ĐĂNG',
  'FILE ĐỂ ĐĂNG',
  'LINK + BÌNH LUẬN GHIM / REPLY 1',
  'MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN',
  'GIỜ ĐĂNG',
  'HASHTAG / CHỦ ĐỀ',
  'NHÃN QUẢNG CÁO + NHÃN AI',
  'NHẠC',
  'ẢNH BÌA',
  'THEO DÕI SỐ LIỆU (24 giờ / 7 ngày)',
  'KHÁC',
]
const postingVideos = (p) => [`${p} <stamp>.mp4`, ...(twoFiles(p) ? [`${p}-khong-nhac <stamp>.mp4`] : [])]
// The creative tracker's columns (results/creative-tracker/<platform>.csv): Agent 04 fills the first part, the owner the results.
const TRACKER_COLUMNS = ['date', 'slug', 'platform', 'post_url', 'angle', 'hook_id', 'hook_text', 'format', 'length_s', 'models', 'credits', 'cost_usd', 'affiliate_link', 'views_24h', 'views_7d', 'likes', 'comments', 'shares', 'saves', 'link_clicks', 'orders', 'commission', 'notes']

const deliverTask = (p, v) => `${role('edit', p)}

TASK: deliver the ${NAME[p]} video${v ? ` (hook variant ${v})` : ''}. The renders in ${D(p, v, 'final')} are ready. Follow "Delivery" in your manual and your platform manual, with this exact layout (owner, 25/10), which wins over any older layout:
- Read the clock now (date +"%d-%m-%Y %Hh%M"): that is <stamp>. Create the folder ${P('results', p)}${SEP}${CODE[p]} ${label}${v ? ` ${v}` : ''} (<stamp>) (if that name exists, add " (2)" at the end).
- "1 caption ${p} <stamp>.txt" (UTF-8): ONLY the text pasted into the ${NAME[p]} post box, copied exactly from ${D(p, v, 'caption.md')}${p === 'threads' ? ' (the main post only; the replies go in the tips file)' : ''}. Nothing else in it.
- "2 tips-trick ${p} <stamp>.txt" (UTF-8), with these headers in this order, each on its own line and each filled in ("không có" when it doesn't apply):
${TIPS_HEADERS.map((h) => `  ${h}`).join('\n')}
  Under them: the [LINK] warning first in CẦN LÀM TRƯỚC KHI ĐĂNG if the owner hasn't sent a link; which file to post (and when to use the no-music one); the owner's link word for word (or [LINK]) and the pinned comment${p === 'threads' ? ' and reply 1' : ''}; 3-5 short replies for comments and messages in native Vietnamese; the posting times and the hashtags or topic tag from ${E(p, 'reach-check.md')}, keeping its UNVERIFIED marks (if that file is missing: from ${sheetOf(p)} if it exists, else from ${viralNotes(p)}, marked UNVERIFIED); under NHÃN QUẢNG CÁO + NHÃN AI one reminder line only: switch on the platform's branded-content or paid-partnership setting and its AI setting when posting, because the video and the caption carry no label (owner, 26/10/2026); the music track and its licence from ${D(p, v, 'edit-log.md')}${twoFiles(p) ? ' and the trending-sound tip for the no-music file' : ''}; the cover; what to note at 24 hours and at 7 days; anything else.
- ${postingVideos(p).map((f) => `"${f}"`).join(' and ')}: copies of ${twoFiles(p) ? `${p}.mp4 and ${p}-khong-nhac.mp4` : `${p}.mp4`} from ${D(p, v, 'final')} (AAC audio, for posting).${p === 'instagram' ? `\n- "instagram-bia <stamp>.jpg": a copy of ${D(p, v, 'final', 'instagram-bia.jpg')}.` : ''}
- "xem VS Code\\<name> (xem VS Code).mp4" for every .mp4 above (<name> is its file name without .mp4): ffmpeg -i "<the mp4>" -c:v copy -c:a libmp3lame -q:a 2 "<the copy>", the same video stream with MP3 audio, because VS Code can't play AAC.
- Check with ffprobe that the posting videos have AAC audio and the xem VS Code copies MP3.
- Append your row to ${trackerOf(p)}, under its header (create the file with this header if it is missing): ${TRACKER_COLUMNS.join(',')}. Fill date (written like the rows above it), slug, platform, angle, hook_id (${v ? `${v}, the hook variant` : 'the option picked in script.md'}), hook_text, format, length_s, models, credits, cost_usd, affiliate_link (the owner's link word for word, or [LINK]) and notes (the results folder); leave post_url and the results columns (views_24h to commission) empty for the owner. One row; never change other rows. Never publish anything.
In the result, results_folder is the full path of the new folder, and files lists every file in it, the xem VS Code copies included.`

// The delivered files, against the layout. A gap goes in attention; the conductor tells the owner.
function missingFiles(p, files) {
  const names = files.map((f) => String(f).split(/[\\/]/).pop())
  const want = [
    [/^1 caption /, `1 caption ${p} <stamp>.txt`],
    [/^2 tips-trick /, `2 tips-trick ${p} <stamp>.txt`],
    [new RegExp(`^${p} .*\\.mp4$`), `${p} <stamp>.mp4`],
    ...(twoFiles(p) ? [[new RegExp(`^${p}-khong-nhac .*\\.mp4$`), `${p}-khong-nhac <stamp>.mp4`]] : []),
    ...(p === 'instagram' ? [[/^instagram-bia .*\.jpg$/, 'instagram-bia <stamp>.jpg']] : []),
  ]
  const gaps = want.filter(([re]) => !names.some((n) => re.test(n) && !/\(xem VS Code\)/.test(n))).map(([, what]) => `the delivery has no "${what}"`)
  const copies = names.filter((n) => /\(xem VS Code\)\.mp4$/.test(n)).length
  if (copies < postingVideos(p).length) gaps.push(`the delivery has ${copies} of ${postingVideos(p).length} "xem VS Code" copies`)
  return gaps
}

// ---------- prompts: hook variants (owner 26/10/2026, "biến thể") ----------
// One delivered edit, N new hooks: the body, the music and the mix stay; only the first seconds change.
const variantsMd = C('variants.md')
const hookVoiceDir = V('voice', 'variants')
const VOICE_CHARS = 250 // ElevenLabs characters per hook, retakes included

const hookChecks = () => `- ${vcount} hooks, ${VIDS.join(', ')}, each a different hook type from the teardown's hook scorecard (fear, curiosity, a striking image, a question with a number, and so on), none repeating the hook in script.md or another variant.
- Each has a spoken hook of at most 12 words and an on-screen hook of at most 7, said in about the same time as the current hook (within 0.5 s at the voice's measured pace in giong-doc.md), and it leads naturally into the line that follows the hook in script.md, which stays unchanged.
- Each scores at least 18 of 24 on the hook scorecard, with the score written.
- Each has a new first line for the caption; the rest of the base caption stays word for word.
- Native spoken Vietnamese (the humanizer, then loi-noi-viet sections A and B); facts only from the brief and the product facts; no claim the script doesn't already make; no ad or AI label line; the children rules and every owner decision in the brief.`

const hooksTask = () => `${role('content')}

TASK: ${vcount} hook variants for the delivered ${NAME[vpl]} video of ${slug} (owner 26/10/2026: test which hook works best while the rest of the video stays the same). Read ${scriptMd} (the current hook and the line after it), ${teardownMd} (the hook scorecard and the three posts' hooks), ${optionsMd}, the brief ${brief} and ${productFacts}. Use ${skill('hook-tactics')}, ${skill('hook-voice-patterns')} and ${skill('hook-writing')}.
- Write ${variantsMd}: for each of ${VIDS.join(', ')}: the hook type, the spoken hook with a delivery note, the on-screen hook, the new caption first line, the scorecard total, and one line on why it could beat the current hook.
- Run every spoken hook through the humanizer (${HUMANIZER}) and then loi-noi-viet (${LOI_NOI_VIET}) sections A and B as you write.
- If variants.md exists from an earlier run, keep the hooks that still pass and fix or add only what is missing.
In the result, hooks lists each variant with id (V1, V2, ...), type, spoken, screen, caption_first_line and score; file is the variants.md path.${selfCheck(hookChecks())}`

const hooksReview = () => `You are the ONE combined review of ${vcount} new hooks before any voice is recorded: compliance and facts, AND native spoken Vietnamese. Project folder: ${BASE}. Don't edit any file and generate nothing. Make no Higgsfield, ElevenLabs or other paid-tool call.

Review ${variantsMd} against the House rules in ${HOUSE}, the brief ${brief}, the facts ${productFacts}, ${scriptMd} (the hook these replace and the line that follows it) and the hook scorecard in ${teardownMd}. Apply ${skill('compliance-checker', 'SKILL.md')} (where its FTC defaults differ from the House rules, the House rules win), the humanizer ${HUMANIZER} and loi-noi-viet ${LOI_NOI_VIET}.
Check:
${hookChecks()}
Start each issue's "where" with [compliance], [language] or [counts], then the hook id. Severity: blocker = breaks a House rule or the law, states a wrong fact, or would sound like an ad or TTS; fix = should change; nit = optional.
${REVIEW_PACE}`

const hooksFix = (issues) => `${role('content')}

TASK: the combined review checked the hook variants in ${variantsMd}. Apply every item below in place and keep everything else as it is. If you disagree with an item, leave it and explain why in notes.
${bullets(issues)}
${checkpoint(C(), issues)}
Return the result for the updated variants.md.`

const hookVoiceTask = () => `${role('video')}

TASK: record the ${vcount} hook variants for ${slug} (owner 26/10/2026). The owner approved up to ${VOICE_CHARS * vcount} ElevenLabs characters for this, retakes included, and no Higgsfield credits, so make no Higgsfield call. If the voice would need more characters, return status "needs_approval" with the count in pending_quote.
- Add a "## Variants" section to ${scriptMd}, the single source: for each of ${VIDS.join(', ')} from ${variantsMd}, the spoken hook with its delivery note, the on-screen hook, its length at the voice's measured pace, and the whole caption for that variant as a fenced code block under a "### Caption V<n>" heading (the base caption with its first line replaced by the variant's; every other word as in the base caption). Change nothing else in script.md, and add a change-log line.
- Voice: run each spoken hook through the humanizer and then loi-noi-viet, then record all ${vcount} in one long-input ElevenLabs v3 call (loi-noi-viet section C) with the approved voice in ${voiceGuide} and the same settings as the master's voice (see ${editPackage} and ${V('voice')}), so each new hook sounds like the rest of the video. Cut them at the pauses into ${hookVoiceDir}${SEP}v1.wav, v2.wav and so on; re-take a flat one within the cap.
- Write the characters used and the files in the take log of ${bible}.
In the result, voice_files lists the files in order (V1 first) and characters gives the ElevenLabs characters used.`

const variantTask = (v) => `${role('edit', vpl)}

TASK: the ${NAME[vpl]} hook variant ${v}. The ${NAME[vpl]} video is delivered: project ${E(vpl, 'hf')}, renders in ${E(vpl, 'final')}, notes in ${E(vpl, 'edit-log.md')}. Make variant ${v} from it: only the hook changes.
- Copy that HyperFrames project into ${D(vpl, v, 'hf')} and work only on your copy; never change the delivered files.
- Replace the hook: the voice with ${hookVoiceDir}${SEP}${v.toLowerCase()}.wav, and the on-screen hook and the hook's caption chunk with ${v}'s lines in the "## Variants" section of ${scriptMd}. Retime only the hook: if the new line is longer or shorter, move everything after it by the difference. Every other shot, line, caption, the music track and the mix stay as they are; re-check the hook lift on the music gain lane. Use ${skill('hf-ugc', 'SKILL.md')} for HyperFrames, and spend no credits.
- ${renderLine(vpl, v)} Write ${D(vpl, v, 'edit-log.md')}: what changed from the delivered edit, and the stem-check numbers.
- ${stemLine(vpl, v)}
- ${captionLine(vpl, v)}
- Do your own final QA, but don't create the results folder: an independent QA runs next, then delivery.
- If this variant's project or renders exist from an earlier run, redo only what's missing.
In the result, renders lists the render paths, caption is the caption.md path, and music names the track and its licence.${selfCheck(EDIT_CHECKS(vpl, '', v))}`

// ---------- stages ----------
if (stage === 'check') {
  phase('Check')
  const r = await callAgent(checkTask(), { schema: CHECKUP, label: 'Readiness check', phase: 'Check' })
  if (!r) return out({ error: 'The check agent failed.', next_step: 'retry', notify: 'Check failed: the readiness agent gave no result.' })
  // A product's own status belongs under products; if the agent lists it in checks anyway, it never counts against readiness.
  const teamChecks = listOf(r, 'checks').filter((c) => !/^product\b/i.test(String(c.item || '').trim()))
  const failing = teamChecks.filter((c) => !c.ok).map((c) => `${c.item}: ${c.detail}`)
  const products = listOf(r, 'products')
  // Agent files: each type this script calls must exist, start with "---" + LF, and hold no CR.
  const files = listOf(r, 'agent_files')
  const base = (f) => String(f.file || '').split(/[\\/]/).pop().replace(/\.md$/i, '')
  const missingTypes = AGENT_TYPES.filter((t) => !files.some((f) => base(f) === t && f.exists))
  const badFiles = files.filter((f) => f.exists && (!f.starts_with_frontmatter || !f.lf_only))
  const agentAttention = [
    ...missingTypes.map((t) => `Agent file missing: agents/${t}.md in the plugin (the flow calls ${AGENT_NS}${t}).`),
    ...badFiles.map((f) => `Agent file ${base(f)}.md: ${[!f.starts_with_frontmatter ? 'doesn\'t start with "---" + LF' : '', !f.lf_only ? 'has CR (CRLF) line endings' : ''].filter(Boolean).join(' and ')}${AGENT_TYPES.includes(base(f)) ? ' (the flow calls it)' : ' (the flow doesn\'t call it)'}.`),
  ]
  return out({
    // Readiness is the team's tools and files only; a product's own status (an open edit, an old delivery) never blocks it.
    ready: teamChecks.length > 0 && !failing.length && !missingTypes.length && !badFiles.some((f) => AGENT_TYPES.includes(base(f))),
    checks: listOf(r, 'checks'),
    agent_files: files,
    agent_types: AGENT_TYPES,
    products,
    next_step: slug && products.length === 1 ? products[0].next_stage : 'see products',
    attention: [...failing, ...agentAttention],
    notes: r.notes || '',
    next: 'Tell the owner what is not ready, then run each product\'s next_stage.',
  })
}

if (stage === 'research') {
  phase('Research')
  // Product facts only when the file doesn't exist yet (spec): a cheap check first, since the script can't read files.
  // No review round here (owner: exactly two, the script review and the final QA): each Agent 01 task ends with its self-check.
  const fc = await callAgent(fileCheckTask(), { schema: FILE_CHECK, label: 'File check', phase: 'Research' })
  const haveFacts = Boolean(fc && fc.product_facts === true)
  log(haveFacts ? 'Product facts exist, so that step is skipped.' : `No product facts yet: Agent 01 writes them while ${NAME[pl]} is scraped.`)
  if (hasAdLib(pl)) log(posts.length === 3 ? `${NAME[pl]}: the owner sent all 3 posts, so the Meta Ad Library pass is skipped.` : `${NAME[pl]}: the Meta Ad Library pass runs first inside the research.`)
  if (posts.length) log(`The owner sent ${posts.length} post(s): they fill the top 3 first.`)
  if (niche) log(`Category ${niche}: the research reuses and updates ${N()}.`)
  const [facts, scraped] = await parallel([
    async () => (haveFacts ? null : sub(T('research'), factsTask(), { schema: PRODUCT, label: 'Agent 01 · Product facts', phase: 'Research' })),
    () => sub(T('research'), scrapeTask(haveFacts), { schema: RESEARCH, label: `Agent 01 · Research ${NAME[pl]}`, phase: 'Research' }),
  ])
  const r = scraped
  if (!r) return out({ platform: pl, error: 'The Research agent failed. Re-run the same stage to retry.', next_step: 'retry', notify: `Blocker: ${NAME[pl]} research failed.` })
  if (r.status === 'blocked') return out({ platform: pl, blocked_at: 'research', next_step: 'blocked', attention: listOf(r, 'blockers'), notify: `Blocker: ${NAME[pl]} research is blocked.` })
  if (!haveFacts && !facts) return out({ platform: pl, sheet: r.sheet, error: 'The product facts agent failed; the sheet is kept. Re-run research to retry.', next_step: 'retry', notify: 'Blocker: the product facts run failed.' })
  if (facts && facts.status === 'blocked') return out({ platform: pl, sheet: r.sheet, blocked_at: 'product facts', next_step: 'blocked', attention: listOf(facts, 'blockers'), notify: 'Blocker: the product facts are blocked.' })
  const attention = []
  const product = (facts && facts.product) || null
  if (product && noLink(product.affiliate_link)) attention.push('No affiliate link in the brief: captions will use [LINK] until the owner sends one.')
  const found = listOf(r, 'posts')
  log(`Research ${NAME[pl]}: ${found.length} of the top 3 found.`)
  if (found.length < 3) attention.push(`Only ${found.length} of the top 3 ${NAME[pl]} posts were found: see gaps.`)
  attention.push(...listOf(facts, 'gaps'), ...listOf(r, 'gaps'))
  return out({
    platform: pl,
    next_step: 'teardown',
    product_facts: haveFacts ? 'existed (skipped)' : 'made in this run',
    product,
    sheet: r.sheet,
    top3: top3Of(pl),
    posts: found,
    meta_ad_library: hasAdLib(pl) ? r.meta_ad_library || (posts.length === 3 ? 'skipped: the owner sent the posts' : metaAdLib) : null,
    ads_found: hasAdLib(pl) ? num(r.ads_found) : null,
    owner_posts: posts,
    niche: niche || null,
    paid_tools: ['ScrapeCreators', ...paidTools],
    attention,
    next: `No owner gate here: run stage "teardown" now${niche ? ` with niche "${niche}"` : ''}.`,
  })
}

if (stage === 'teardown') {
  phase('Teardown')
  const t = await sub(T('content'), teardownTask(), { schema: TEARDOWN, label: 'Agent 02 · Teardown', phase: 'Teardown' })
  if (!t) return out({ error: 'The Content agent failed. Re-run the same stage to retry.', next_step: 'retry', notify: 'Blocker: the teardown failed.' })
  if (t.status === 'blocked') return out({ blocked_at: 'teardown', next_step: 'blocked', attention: listOf(t, 'blockers'), notify: 'Blocker: the teardown is blocked.' })
  const rec = String(t.recommended || '').trim().toUpperCase().replace(/^OPTION\s*/, '')
  const attention = [...listOf(t, 'decisions_needed')]
  if (!CHOICES.includes(rec)) attention.push(`The recommended pick "${t.recommended}" isn't A, B or C: pick one by the owner's rule.`)
  if (!PLATFORMS.includes(String(t.scraped_platform || '').toLowerCase())) attention.push(`The scraped platform "${t.scraped_platform}" isn't one of ${PLATFORMS.join(', ')}.`)
  if (listOf(t, 'options').length !== 3) attention.push(`${listOf(t, 'options').length} options came back instead of 3.`)
  return out({
    next_step: 'pick option',
    gate: 'gate 1: pick the option (if the owner doesn\'t reply in about 30 min, Claude picks by the owner\'s rule)',
    auto_pick_after_min: 30,
    teardown: t.teardown,
    options_file: t.options_file,
    scraped_platform: t.scraped_platform,
    niche: niche || null,
    framework: t.framework || '',
    options: listOf(t, 'options'),
    recommended: CHOICES.includes(rec) ? rec : '',
    recommended_why: t.recommended_why,
    approvals_needed: [`Pick option A, B or C${CHOICES.includes(rec) ? ` (recommended: ${rec})` : ''}.`],
    attention,
    notify: `Gate 1: options A, B, C are ready${CHOICES.includes(rec) ? `; recommended ${rec}` : ''}. No reply in ~30 min: Claude picks by your rule.`,
    next: `Show the owner the 3 options (angle, hook, score) and the recommended pick, and push the phone notification. If there is no reply in about 30 minutes, pick ${CHOICES.includes(rec) ? rec : 'one'} by the owner's rule. Then run stage "script" with choice.`,
  })
}

if (stage === 'script') {
  phase('Script')
  let s = await sub(T('script'), scriptTask(), { schema: SCRIPT, label: 'Agent 03 · Script', phase: 'Script' })
  if (!s) return out({ choice, error: 'The Video Director failed. Re-run the same stage to retry.', next_step: 'retry', notify: 'Blocker: the script run failed.' })
  if (s.status === 'blocked') return out({ choice, blocked_at: 'script', next_step: 'blocked', attention: listOf(s, 'blockers'), notify: 'Blocker: the script is blocked.' })
  // Review round 1 of 2 (spec): ONE combined review (rules + native Vietnamese) before any credits are spent, then the fixes.
  log('Script written. Running the one combined review: compliance, language, counts and the quote.')
  const rev = await sub(T('review'), scriptReview(), { schema: REVIEW, label: 'Script review', phase: 'Script' })
  const issues = toFix(rev)
  const attention = []
  if (!rev) attention.push('The combined review failed, so the script was not independently checked.')
  if (issues.length) {
    log(`Combined review: ${issues.length} item(s) to fix. Sending them back to Agent 03.`)
    const fixed = await sub(T('script'), scriptFix(issues), { schema: SCRIPT, label: 'Agent 03 · script fixes', phase: 'Script' })
    if (fixed) s = fixed
    else attention.push(`The script fixer failed, so ${issues.length} review item(s) are still open.`)
  }
  if (noLink(s.link)) attention.push('No affiliate link yet: the caption uses [LINK] until the owner sends one.')
  attention.push(...listOf(s, 'decisions_needed'))
  const q = s.quote || {}
  const plan = (x) => ({ credits: num(x && x.credits), what: (x && x.what) || '', other_cost: (x && x.other_cost) || '' })
  // The optional UGC-preset trial counts only when a real preset is named.
  const u = q.ugc_preset
  const ugc = u && String(u.preset || '').trim() && !/not suitable|^none$|^n\/a$/i.test(String(u.preset).trim()) ? { preset: String(u.preset).trim(), credits: num(u.credits), makes: u.makes || '' } : null
  const quote = { full: plan(q.full), cheaper: plan(q.cheaper), free: plan(q.free), retakes: num(q.retakes), balance: num(q.balance), ugc_preset: ugc }
  if (quote.full.credits > quote.balance) attention.push(`The full plan (${quote.full.credits} credits) is more than the balance (${quote.balance}).`)
  // Music (owner 25/10): a new track per product; a kho-nhac track counts only when a real file is offered.
  const mu = s.music || {}
  const libFile = String(mu.library_file || '').trim()
  const library = libFile && !/^(none|n\/a|no|-|missing|không)$/i.test(libFile) ? { file: libFile, why: mu.library_why || '', used_by: mu.library_used_by || '' } : null
  const music = { new_track: mu.new_track || '', new_cost: mu.new_cost || '', library }
  if (!music.new_track) attention.push('The script stage planned no new track for this product: every product gets its own track.')
  const approvals = [
    `Approve the credits: full ${quote.full.credits}, cheaper ${quote.cheaper.credits}, or free (0).`,
    `Music: a new track for this product (${music.new_track || 'see production-bible.md'}; ${music.new_cost || 'cost in the plans'})${library ? `, or the kho-nhac track ${library.file} (${library.why}${library.used_by ? `; used before by ${library.used_by}` : ''}): listen to it first; run master with music: "library" to use it` : ''}.`,
    ...(ugc ? [`Optional UGC-preset trial: ${ugc.preset}, ${ugc.credits} credits, makes ${ugc.makes}. To make it, run master with ugcPreset: true; it stays within approvedCredits.`] : []),
    ...listOf(s, 'approvals_needed'),
  ]
  // Nothing to approve only when it is all free and no old track is offered (a library track always waits for the owner's ear).
  const musicFree = /^\s*(0\b|free|miễn phí)/i.test(String(music.new_cost))
  const free = quote.full.credits <= 0 && musicFree && !ugc && !library && !listOf(s, 'approvals_needed').length
  return out({
    choice,
    next_step: free ? 'master (free, nothing to approve)' : 'approve credits',
    gate: free ? null : 'gate 2: approve the credits (always wait for the owner)',
    script: s.script,
    production_bible: s.production_bible,
    length_s: num(s.length_s),
    quote,
    music,
    approvals_needed: free ? [] : approvals,
    review: summaryOf(rev),
    fixed: issues.length,
    nits: nitsOf(rev),
    attention,
    notify: free ? '' : `Gate 2: script ready. Quote: full ${quote.full.credits} / cheaper ${quote.cheaper.credits} / free 0 credits${ugc ? ` (+ optional UGC preset ${ugc.credits})` : ''}${library ? '; an old track is offered: listen first' : ''}. Approve one.`,
    next: free
      ? 'Nothing to approve: run stage "master" with approvedCredits 0 (music "new").'
      : `Show the owner the quote (full, cheaper, free${ugc ? ', and the optional UGC preset' : ''}), the music (the new track and its cost${library ? `, and the offered kho-nhac track: send ${library.file} to the owner to listen to before they decide` : ''}) and any approvals_needed, push the phone notification, and wait for the owner. Then run stage "master" with approvedCredits${library ? ', music "new" or "library"' : ''}${ugc ? ' (and ugcPreset: true if the owner wants the UGC-preset ad)' : ''}.`,
  })
}

if (stage === 'master') {
  phase('Master')
  const pre = []
  // Balance check (owner 25/10): another session may have spent the credits since gate 2. A Haiku read first, so a
  // short balance stops the run before the master agent starts; the master agent checks again before its first paid call.
  if (credits > 0) {
    const bc = await callAgent(balanceTask(), { schema: BALANCE, label: 'Balance check', phase: 'Master' })
    if (bc && Number.isFinite(Number(bc.balance))) {
      const bal = num(bc.balance)
      const spentBefore = num(bc.spent_so_far)
      const need = Math.max(0, credits - spentBefore)
      log(`Balance ${bal}; ${spentBefore} already spent on this master; ${need} of the ${credits} approved credits still to go.`)
      if (bal < need) {
        return out({
          credits_cap: credits,
          balance: bal,
          spent_so_far: spentBefore,
          credits_needed: need,
          music_pick: musicPick,
          next_step: 'approve credits',
          approvals_needed: [`The Higgsfield balance is ${bal}, below the ${need} credits still approved (cap ${credits}). Approve a lower cap (at most ${bal}), the free plan (0), or top up yourself, then re-run "master".`],
          attention: ['Nothing was spent: the balance check stopped the run before any paid call. Another session may have used the credits since gate 2.'],
          notify: `Blocker: Higgsfield balance ${bal} < ${need} credits still approved. Nothing spent. Approve a lower cap or free, or top up.`,
          next: 'Tell the owner, push the phone notification and wait. Re-run "master" with the new approvedCredits; Claude never buys top-ups.',
        })
      }
    } else pre.push('The balance check failed, so the master agent checks the balance itself before its first paid call.')
  }
  const m = await sub(T('master'), masterTask(), { schema: MASTER, label: 'Agent 03 · Master', phase: 'Master' })
  if (!m) return out({ credits_cap: credits, error: 'The Video Director failed. Re-run the same stage; finished stills, clips and voice files are kept.', next_step: 'retry', attention: pre, notify: 'Blocker: the master run failed.' })
  const spent = num(m.credits_spent)
  const attention = [...pre, ...listOf(m, 'decisions_needed')]
  if (spent > credits) attention.push(`Over the cap: ${spent} credits spent, ${credits} approved. Tell the owner.`)
  const base = { credits_cap: credits, credits_spent: spent, balance_before: m.balance_before, balance_after: m.balance_after, ugc_preset: ugcPreset, music_pick: musicPick }
  if (m.status === 'needs_approval') {
    return out({
      ...base,
      next_step: 'approve more credits',
      pending_quote: m.pending_quote || '',
      approvals_needed: [`More credits for the master: ${m.pending_quote || 'see the take log'}.`],
      attention,
      notify: `The master needs more credits: ${m.pending_quote || 'see the take log'}.`,
      next: 'Show the pending quote and wait for the owner. Re-run "master" with the new approvedCredits; finished work is kept.',
    })
  }
  if (m.status === 'blocked') {
    return out({ ...base, blocked_at: 'master', next_step: 'blocked', attention: [...listOf(m, 'blockers'), ...attention], notify: 'Blocker: the master run is blocked.', next: 'Resolve the blockers, then re-run "master".' })
  }
  const len = num(m.length_s)
  if (len && (len < 25 || len > 35)) attention.push(`The rough cut is ${len} s, outside 25-35 s.`)
  const ugcAd = ugcPreset ? String(m.ugc_preset_ad || '').trim() : ''
  if (ugcPreset && !ugcAd) attention.push('ugcPreset was on, but no UGC-preset ad came back: see the take log.')
  return out({
    ...base,
    next_step: 'approve rough cut + platforms',
    gate: 'gate 3: approve the rough cut and pick the platforms (always wait for the owner)',
    rough_cut: m.rough_cut,
    edit_package: m.edit_package,
    length_s: len,
    music: m.music || '',
    ugc_preset_ad: ugcAd || null,
    approvals_needed: [
      `Watch the rough cut ${m.rough_cut} and approve it, or send changes.`,
      `Pick the platforms (1-4 of ${PLATFORMS.join(', ')}); the first one listed gets the full edit, the others are cut from it.`,
      ...(ugcAd ? [`Watch the UGC-preset ad ${ugcAd} too, to compare it with the rough cut.`] : []),
    ],
    attention,
    notify: `Gate 3: the rough cut is ready (${spent} credits spent). Approve it and pick the platforms.`,
    next: 'Show the owner the rough cut, push the phone notification, and wait. Then run stage "edit" with platforms (and label if the owner names one, and niche if the product has a category).',
  })
}

if (stage === 'edit') {
  const [first, ...rest] = platforms
  const reachSummary = (x) => (x ? { scraped: Boolean(x.scraped), file: x.file, hashtags: listOf(x, 'hashtags'), times: listOf(x, 'times') } : null)

  async function deliver(p, base) {
    const b = base || { platform: p, attention: [] }
    const d = await sub(T('deliver'), deliverTask(p), { schema: DELIVERY, label: `Agent 04 · Delivery ${NAME[p]}`, phase: 'Delivery' })
    if (!d || d.status !== 'done') {
      return { ...b, next_step: 'blocked', blockers: d ? listOf(d, 'blockers') : ['The delivery agent failed.'], next: `Re-run "edit" with platforms ["${p}"] and deliverOnly: true to retry the delivery; the renders are kept.` }
    }
    const files = listOf(d, 'files')
    return { ...b, next_step: 'done', results_folder: d.results_folder, files, attention: [...b.attention, ...missingFiles(p, files), ...listOf(d, 'decisions_needed')] }
  }

  // An edit or cut that didn't finish: why, and what the owner or the conductor does next. null = it finished.
  function stopOf(p, ed, reach) {
    const b = { platform: p, reach: reachSummary(reach), attention: [] }
    if (!ed) return { ...b, next_step: 'retry', blockers: [`The ${NAME[p]} edit agent failed.`], next: `Re-run "edit" for ${p}; the assets and any HyperFrames project are kept.` }
    if (ed.status === 'needs_approval') {
      return { ...b, next_step: 'approve credits', pending_quote: ed.pending_quote || '', attention: listOf(ed, 'decisions_needed'), next: `Show the quote and ask the owner, then re-run "edit" for ${p} with notes naming the approved amount.` }
    }
    if (ed.status === 'blocked') return { ...b, next_step: 'blocked', blockers: listOf(ed, 'blockers'), next: `Resolve the blockers, then re-run "edit" for ${p}.` }
    return null
  }

  // Review round 2 of 2 (spec): one final QA per platform, then the fixes, then delivery.
  // cutFrom = the platform a cut was made from ('' for the full edit), so its QA checks what must survive the cut.
  async function finishPlatform(p, ed, reach, cutFrom) {
    const b = { platform: p, music: ed.music || '', caption: ed.caption || '', reach: reachSummary(reach), attention: [...listOf(ed, 'decisions_needed')] }
    if (!reach) b.attention.push('The reach check failed: the tips mark the hashtags and posting times as unverified.')
    else if (!reach.scraped) b.attention.push('Not scraped: the hashtags and posting times are a quick check, marked unverified.')
    const qa = await sub(T('review'), videoQA(p, cutFrom), { schema: REVIEW, label: `Video QA ${NAME[p]}`, phase: 'Edit' })
    const issues = toFix(qa)
    b.qa = qa ? { pass: qa.pass, summary: qa.summary, issues: qa.issues } : 'The QA agent failed, so the renders were not independently checked.'
    if (!qa) b.attention.push('The final QA failed, so the renders were not independently checked.')
    if (issues.length) {
      log(`Video QA ${NAME[p]}: ${issues.length} item(s) to fix. Sending the free fixes back to Agent 04.`)
      const fx = await sub(T('edit'), qaFix(p, issues), { schema: EDIT, label: `Agent 04 · QA fixes ${NAME[p]}`, phase: 'Edit' })
      const open = fx ? listOf(fx, 'decisions_needed') : ['The fix agent failed; the QA issues are still open.']
      if (!fx || fx.status !== 'done' || open.length) {
        return {
          ...b,
          next_step: 'owner decides',
          open_issues: open,
          pending_quote: (fx && fx.pending_quote) || '',
          next: `Ask the owner: approve credits or a re-voice to fix, deliver as is, or stop. Re-run "edit" for ${p} with notes, or with deliverOnly: true to deliver as is.`,
        }
      }
    }
    return deliver(p, b)
  }

  let results
  if (deliverOnly) {
    phase('Delivery')
    log(`Delivering the existing renders for ${platforms.map((p) => NAME[p]).join(', ')}.`)
    const ds = await parallel(platforms.map((p) => () => deliver(p)))
    results = platforms.map((p, i) => ds[i] || { platform: p, next_step: 'retry', blockers: ['This delivery failed; re-run it.'], attention: [] })
  } else {
    phase('Edit')
    log(`${NAME[first]} gets the full edit from the master${rest.length ? `; ${rest.map((p) => NAME[p]).join(', ')} are cut from it` : ''}. Reach checks run at the same time.`)
    // At once: the first platform's full edit, and every platform's quick reach check.
    const [ed, ...reaches] = await parallel([
      () => sub(T('edit'), editTask(first, rest), { schema: EDIT, label: `Agent 04 · Edit ${NAME[first]}`, phase: 'Edit' }),
      ...platforms.map((p) => () => sub(T('research'), reachTask(p), { schema: REACH, label: `Agent 04 · Reach check ${NAME[p]}`, phase: 'Edit', effort: 'low' })),
    ])
    const reachOf = (p) => reaches[platforms.indexOf(p)]
    const firstStop = stopOf(first, ed, reachOf(first))
    if (firstStop) {
      results = [
        firstStop,
        ...rest.map((p) => ({ platform: p, next_step: 'blocked', reach: reachSummary(reachOf(p)), blockers: [`Waits for the ${NAME[first]} edit, which it is cut from.`], attention: [] })),
      ]
    } else {
      // At once: QA, fixes and delivery for the first; the cut, QA, fixes and delivery for each of the others.
      const runs = await parallel([
        () => finishPlatform(first, ed, reachOf(first), ''),
        ...rest.map((p) => async () => {
          const cut = await sub(T('edit'), cutTask(p, first), { schema: EDIT, label: `Agent 04 · Cut ${NAME[p]}`, phase: 'Edit' })
          return stopOf(p, cut, reachOf(p)) || finishPlatform(p, cut, reachOf(p), first)
        }),
      ])
      results = platforms.map((p, i) => runs[i] || { platform: p, next_step: 'retry', blockers: ['This platform run failed; re-run edit for it.'], attention: [] })
    }
  }

  const done = results.filter((r) => r.next_step === 'done')
  const waiting = results.filter((r) => r.next_step === 'owner decides' || r.next_step === 'approve credits')
  const stuck = results.filter((r) => r.next_step !== 'done' && !waiting.includes(r))
  const approvals = waiting.flatMap((r) => (r.pending_quote ? [`${NAME[r.platform]}: ${r.pending_quote}`] : listOf(r, 'open_issues').map((i) => `${NAME[r.platform]}: ${i}`)))
  const attention = [
    ...results.flatMap((r) => listOf(r, 'attention').map((a) => `${NAME[r.platform]}: ${a}`)),
    ...stuck.flatMap((r) => listOf(r, 'blockers').map((x) => `${NAME[r.platform]}: ${x}`)),
  ]
  const notify = [
    done.length ? `Delivered ${done.map((r) => NAME[r.platform]).join(', ')}: ${done.map((r) => r.results_folder).join(' · ')}` : '',
    waiting.length ? `Needs you: ${waiting.map((r) => NAME[r.platform]).join(', ')}` : '',
    stuck.length ? `Blocked: ${stuck.map((r) => NAME[r.platform]).join(', ')}` : '',
  ].filter(Boolean).join('. ')
  return out({
    platforms,
    label,
    deliver_only: deliverOnly,
    results,
    next_step: done.length === results.length ? 'done' : waiting.length ? 'owner decides' : 'blocked',
    approvals_needed: approvals,
    attention,
    notify,
    next:
      done.length === results.length
        ? 'Tell the owner where the results are and push the phone notification. They post by hand and add the ad disclosure and the AI label themselves (the platform settings).'
        : 'Push the phone notification, report each platform\'s next, and re-run "edit" for the platforms that didn\'t finish (deliverOnly: true when only the delivery is left).',
  })
}

if (stage === 'variants') {
  phase('Variants')
  log(`${vcount} hook variant(s) of the delivered ${NAME[vpl]} edit: new hooks, one combined review, one voice session, then ${vcount} cut(s) at once.`)
  const base = { platform: vpl, count: vcount, label }
  let h = await sub(T('content'), hooksTask(), { schema: HOOKS, label: 'Agent 02 · Hooks', phase: 'Variants' })
  if (!h) return out({ ...base, error: 'The hooks agent failed. Re-run the same stage to retry.', next_step: 'retry', notify: 'Blocker: the hook variants failed.' })
  if (h.status === 'blocked') return out({ ...base, blocked_at: 'hooks', next_step: 'blocked', attention: listOf(h, 'blockers'), notify: 'Blocker: the hook variants are blocked.' })
  // New copy gets the combined review before any voice is spent; each variant's final QA is the second round.
  const rev = await sub(T('review'), hooksReview(), { schema: REVIEW, label: 'Hook review', phase: 'Variants' })
  const issues = toFix(rev)
  const attention = []
  if (!rev) attention.push('The hook review failed, so the new hooks were not independently checked.')
  if (issues.length) {
    log(`Hook review: ${issues.length} item(s) to fix. Sending them back to Agent 02.`)
    const fx = await sub(T('content'), hooksFix(issues), { schema: HOOKS, label: 'Agent 02 · hook fixes', phase: 'Variants' })
    if (fx) h = fx
    else attention.push(`The hook fixer failed, so ${issues.length} review item(s) are still open.`)
  }
  const hooks = listOf(h, 'hooks')
  if (hooks.length < vcount) attention.push(`${hooks.length} hook(s) came back instead of ${vcount}.`)
  const vo = await sub(T('script'), hookVoiceTask(), { schema: HOOK_VOICE, label: 'Agent 03 · Hook voice', phase: 'Variants' })
  if (!vo) return out({ ...base, hooks, error: 'The hook voice run failed. Re-run the same stage; the hooks are kept in variants.md.', next_step: 'retry', attention, notify: 'Blocker: the hook voice failed.' })
  if (vo.status === 'needs_approval') {
    return out({
      ...base,
      hooks,
      next_step: 'approve voice',
      pending_quote: vo.pending_quote || '',
      approvals_needed: [`More ElevenLabs characters for the hook voice: ${vo.pending_quote || 'see the take log'}.`],
      attention,
      notify: `The hook voice needs more ElevenLabs characters: ${vo.pending_quote || 'see the take log'}.`,
      next: 'Ask the owner, then re-run "variants" with notes naming the approved amount; the hooks are kept.',
    })
  }
  if (vo.status === 'blocked') return out({ ...base, hooks, blocked_at: 'hook voice', next_step: 'blocked', attention: [...listOf(vo, 'blockers'), ...attention], notify: 'Blocker: the hook voice is blocked.' })
  const voiceFiles = listOf(vo, 'voice_files')
  if (voiceFiles.length < vcount) attention.push(`${voiceFiles.length} hook voice file(s) came back for ${vcount} variant(s).`)

  // At once, per variant: the cut from the delivered edit, the final QA, the fixes, the delivery.
  const runs = await parallel(VIDS.map((v) => async () => {
    const b = { variant: v, platform: vpl, attention: [] }
    const ed = await sub(T('edit'), variantTask(v), { schema: EDIT, label: `Agent 04 · Variant ${v} ${NAME[vpl]}`, phase: 'Variants' })
    if (!ed) return { ...b, next_step: 'retry', blockers: [`The ${v} cut failed; re-run variants (finished work is kept).`] }
    if (ed.status === 'needs_approval') return { ...b, next_step: 'approve credits', pending_quote: ed.pending_quote || '', attention: listOf(ed, 'decisions_needed') }
    if (ed.status === 'blocked') return { ...b, next_step: 'blocked', blockers: listOf(ed, 'blockers') }
    b.music = ed.music || ''
    b.caption = ed.caption || ''
    b.attention.push(...listOf(ed, 'decisions_needed'))
    const qa = await sub(T('review'), videoQA(vpl, '', v), { schema: REVIEW, label: `Variant QA ${v} ${NAME[vpl]}`, phase: 'Variants' })
    const found = toFix(qa)
    b.qa = qa ? { pass: qa.pass, summary: qa.summary, issues: qa.issues } : 'The QA agent failed, so this variant was not independently checked.'
    if (!qa) b.attention.push('The final QA failed, so this variant was not independently checked.')
    if (found.length) {
      const fx = await sub(T('edit'), qaFix(vpl, found, v), { schema: EDIT, label: `Agent 04 · QA fixes ${NAME[vpl]} ${v}`, phase: 'Variants' })
      const open = fx ? listOf(fx, 'decisions_needed') : ['The fix agent failed; the QA issues are still open.']
      if (!fx || fx.status !== 'done' || open.length) return { ...b, next_step: 'owner decides', open_issues: open, pending_quote: (fx && fx.pending_quote) || '' }
    }
    const d = await sub(T('deliver'), deliverTask(vpl, v), { schema: DELIVERY, label: `Agent 04 · Delivery ${NAME[vpl]} ${v}`, phase: 'Delivery' })
    if (!d || d.status !== 'done') return { ...b, next_step: 'blocked', blockers: d ? listOf(d, 'blockers') : ['The delivery agent failed.'] }
    const files = listOf(d, 'files')
    return { ...b, next_step: 'done', results_folder: d.results_folder, files, attention: [...b.attention, ...missingFiles(vpl, files), ...listOf(d, 'decisions_needed')] }
  }))
  const results = VIDS.map((v, i) => runs[i] || { variant: v, platform: vpl, next_step: 'retry', blockers: ['This variant run failed; re-run variants.'], attention: [] })
  const done = results.filter((r) => r.next_step === 'done')
  const waiting = results.filter((r) => r.next_step === 'owner decides' || r.next_step === 'approve credits')
  const stuck = results.filter((r) => r.next_step !== 'done' && !waiting.includes(r))
  return out({
    ...base,
    hooks,
    hook_review: summaryOf(rev),
    fixed: issues.length,
    voice_characters: num(vo.characters),
    results,
    next_step: done.length === results.length ? 'done' : waiting.length ? 'owner decides' : 'blocked',
    approvals_needed: waiting.flatMap((r) => (r.pending_quote ? [`${r.variant}: ${r.pending_quote}`] : listOf(r, 'open_issues').map((x) => `${r.variant}: ${x}`))),
    attention: [
      ...attention,
      ...results.flatMap((r) => listOf(r, 'attention').map((a) => `${r.variant}: ${a}`)),
      ...stuck.flatMap((r) => listOf(r, 'blockers').map((x) => `${r.variant}: ${x}`)),
    ],
    notify: [
      done.length ? `Delivered ${done.length} ${NAME[vpl]} hook variant(s): ${done.map((r) => r.variant).join(', ')}` : '',
      waiting.length ? `Needs you: ${waiting.map((r) => r.variant).join(', ')}` : '',
      stuck.length ? `Blocked: ${stuck.map((r) => r.variant).join(', ')}` : '',
    ].filter(Boolean).join('. '),
    next:
      done.length === results.length
        ? 'Tell the owner where the variant folders are and push the phone notification. Suggest posting the variants on different days, or as ads side by side, to see which hook wins; the 24 h and 7 day numbers go in the tracker rows.'
        : 'Push the phone notification, report each variant\'s next step, and re-run "variants" once resolved (finished work is kept).',
  })
}
