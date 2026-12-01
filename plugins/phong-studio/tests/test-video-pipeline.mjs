// Checks video-pipeline.js with fake agents: no real agents, no credits, no files touched.
// Usage: node tests/test-video-pipeline.mjs [--verbose] [path-to-workflow.js]   (default: ../scripts/pipeline/video-pipeline.js)
// phong-studio port (02/12/2026): every case gets {home, plugin} (fake folders, see HOME and PLUGIN), the paths follow the
// workspace layout in scripts/WORKSPACE.md, and the agents are the room's (<plugin>/agents/<name>.md, called as phong-studio:<name>).
import { existsSync, readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import vm from 'node:vm'

const verbose = process.argv.includes('--verbose')
const fileArg = process.argv.slice(2).find((a) => !a.startsWith('--'))
const file = fileArg || join(dirname(fileURLToPath(import.meta.url)), '..', 'scripts', 'pipeline', 'video-pipeline.js')
// Fake folders passed to every case (no file is touched): the workspace and the plugin.
const HOME = 'D:\\phong-home'
const PLUGIN = 'D:\\phong-studio\\plugins\\phong-studio'
const NS = 'phong-studio:'
const bare = (t) => String(t).replace(/^phong-studio:/, '')
const src = readFileSync(file, 'utf8').replace(/\r\n/g, '\n')

const failures = []
const warnings = new Set()
const fail = (msg) => failures.push(msg)
let runs = 0

// ---------- 1. meta ----------
let meta = null
const metaText = src.match(/^export const meta = (\{[\s\S]*?\n\})\n/m)
if (!metaText) {
  fail('The file must start with "export const meta = { ... }", with the closing brace on its own line.')
} else {
  try {
    meta = vm.runInNewContext(`(${metaText[1]})`, Object.create(null))
  } catch (e) {
    fail(`meta must contain plain values only (no variables, function calls or \${...}): ${e.message}`)
  }
}
if (meta && meta.name !== 'video-pipeline') fail(`meta.name must be "video-pipeline", not "${meta && meta.name}".`)
if (meta && !meta.description) fail('meta needs a description.')
const metaPhases = new Set(((meta && meta.phases) || []).map((p) => p.title))
const usedPhases = new Set()

// ---------- 2. calls the workflow runtime forbids ----------
for (const [re, what] of [
  [/Date\.now\(/, 'Date.now()'],
  [/Math\.random\(/, 'Math.random()'],
  [/new Date\(\s*\)/, 'new Date()'],
  [/\brequire\(|\bimport\s*\(|from 'node:/, 'Node.js modules'],
]) {
  if (re.test(src.replace(/^export const meta[\s\S]*?\n\}\n/m, ''))) fail(`${what} isn't allowed in workflow scripts.`)
}

// ---------- 3. compile ----------
let run = null
try {
  const body = src.replace(/^export const meta/m, 'const meta')
  // Wrapper is on line 1, so error line numbers match the file.
  run = new vm.Script(`(async function (args, agent, parallel, pipeline, phase, log, budget, workflow) {${body}\n})`, {
    filename: file,
  }).runInThisContext()
} catch (e) {
  fail(`Syntax error: ${e.message}\n    ${(e.stack || '').split('\n').slice(0, 3).join('\n    ')}`)
}

// ---------- 4. schemas ----------
function schemaProblems(s, path) {
  if (!s || typeof s !== 'object') return [`${path} is not an object`]
  const out = []
  if (s.type === 'object') {
    const props = s.properties || {}
    for (const k of s.required || []) if (!(k in props)) out.push(`${path}: "${k}" is required but missing from properties`)
    for (const [k, v] of Object.entries(props)) out.push(...schemaProblems(v, `${path}.${k}`))
  } else if (s.type === 'array') {
    out.push(...(s.items ? schemaProblems(s.items, `${path}[]`) : [`${path}: array without items`]))
  }
  return out
}

// ---------- 5. fake agents ----------
// Modes: clean = all good; issues = every review finds a blocker and fixes leave open items;
// blocked / needs_approval = agents stop; fail = agents die.
function fake(s, mode, key) {
  if (s.enum) {
    if (key === 'status') {
      if (mode === 'blocked' && s.enum.includes('blocked')) return 'blocked'
      if (mode === 'needs_approval' && s.enum.includes('needs_approval')) return 'needs_approval'
      return s.enum.includes('done') ? 'done' : s.enum[0]
    }
    if (key === 'severity') return mode === 'issues' ? 'blocker' : s.enum[s.enum.length - 1]
    return s.enum[0]
  }
  switch (s.type) {
    case 'object': {
      const o = {}
      for (const [k, v] of Object.entries(s.properties || {})) o[k] = fake(v, mode, k)
      if ('pass' in o) o.pass = mode !== 'issues'
      if ('issues' in o && mode !== 'issues') o.issues = []
      if ('decisions_needed' in o && mode !== 'issues') o.decisions_needed = []
      return o
    }
    case 'array':
      return [fake(s.items || { type: 'string' }, mode, key)]
    case 'string':
      return `fake-${key || 'text'}`
    case 'integer':
      return 3
    case 'number':
      return 12.5
    case 'boolean':
      return true
    default:
      return null
  }
}

// hooks.respond(label, opts) may return a canned result (undefined = the normal fake; null = the agent dies);
// hooks.slow is a label regex: those agents take a few ms, and their start and end go in events.
async function runCase(args, mode, hooks = {}) {
  const calls = []
  const problems = []
  const events = []
  const agent = async (prompt, opts = {}) => {
    const label = opts.label || '(no label)'
    const call = { label, agentType: opts.agentType, model: opts.model, effort: opts.effort, phase: opts.phase, prompt }
    calls.push(call)
    if (typeof prompt !== 'string' || prompt.trim().length < 40) problems.push(`${label}: prompt is empty or too short`)
    const bad = typeof prompt === 'string' && prompt.match(/.{0,30}(undefined|NaN|\[object Object\]|null\\|\\null).{0,30}/)
    if (bad) problems.push(`${label}: prompt contains "${bad[1]}" near "${bad[0].trim()}"`)
    if (typeof prompt === 'string' && /`/.test(prompt)) problems.push(`${label}: prompt contains a backtick`)
    if (opts.phase) {
      usedPhases.add(opts.phase)
      if (metaPhases.size && !metaPhases.has(opts.phase)) warnings.add(`agent "${label}" uses phase "${opts.phase}", which isn't in meta.phases`)
    }
    if (opts.agentType !== undefined && (typeof opts.agentType !== 'string' || !opts.agentType)) problems.push(`${label}: agentType must be a non-empty string`)
    if (opts.effort && !['low', 'medium', 'high', 'xhigh', 'max'].includes(opts.effort)) problems.push(`${label}: unknown effort "${opts.effort}"`)
    if (opts.schema) {
      if (opts.schema.type !== 'object') problems.push(`${label}: the schema root must be {type: 'object', ...}`)
      problems.push(...schemaProblems(opts.schema, `${label} schema`))
    }
    if (mode === 'fail') return null
    if (hooks.slow && hooks.slow.test(label)) {
      events.push(`start ${label}`)
      await new Promise((resolve) => setTimeout(resolve, 5))
      events.push(`end ${label}`)
    }
    const canned = hooks.respond ? hooks.respond(label, opts) : undefined
    if (canned !== undefined) return canned
    // The master's balance check: plenty of credits, unless a test's respond hook says otherwise.
    if (label === 'Balance check') return { balance: 1000, spent_so_far: 0, notes: '' }
    return opts.schema ? fake(opts.schema, mode, null) : 'fake text result'
  }
  const parallel = async (thunks) => Promise.all(thunks.map((t) => Promise.resolve().then(t).catch(() => null)))
  const pipeline = async (items, ...stages) =>
    Promise.all(
      items.map(async (item, i) => {
        try {
          let v = item
          for (const st of stages) v = await st(v, item, i)
          return v
        } catch {
          return null
        }
      }),
    )
  const phase = (t) => {
    usedPhases.add(t)
    if (metaPhases.size && !metaPhases.has(t)) warnings.add(`phase("${t}") isn't in meta.phases`)
  }
  const budget = { total: null, spent: () => 0, remaining: () => Infinity }
  const workflow = async () => {
    throw new Error('video-pipeline must not start nested workflows')
  }
  // The conductor always passes the workspace and plugin folders; a case that sets them itself keeps its own.
  if (args && typeof args === 'object' && !Array.isArray(args)) args = { home: HOME, plugin: PLUGIN, ...args }
  try {
    const result = await run(args, agent, parallel, pipeline, phase, () => {}, budget, workflow)
    return { calls, problems, result, events }
  } catch (error) {
    return { calls, problems, error, events }
  }
}

const D = '2026-10-25'
const S = 'test-product'
const show = (c) => `${c.label}|${c.agentType || '-'}|${c.model || '-'}`
const sameSet = (a, b) => JSON.stringify([...a].sort()) === JSON.stringify([...b].sort())
const outcome = (r) => {
  if (r.error) return 'CRASH'
  const x = r.result
  if (!x || typeof x !== 'object') return `returned ${JSON.stringify(x)}`
  if (x.error) return `error: ${x.error.slice(0, 60)}`
  if (x.blocked_at) return `blocked at ${x.blocked_at}`
  return x.next_step || 'ok'
}
// The fields the conductor reads on every result, so it can push a phone notification at the gates.
function conductorFields(tag, x) {
  if (!x || typeof x !== 'object') return fail(`${tag}: no result object`)
  if (typeof x.next_step !== 'string' || !x.next_step) fail(`${tag}: next_step is missing`)
  if (!Array.isArray(x.approvals_needed)) fail(`${tag}: approvals_needed is not a list`)
  if (!Array.isArray(x.attention)) fail(`${tag}: attention is not a list`)
  if (typeof x.notify !== 'string') fail(`${tag}: notify is not a string`)
  if ((x.error || x.blocked_at || x.next_step === 'blocked') && !x.notify && !x.error) fail(`${tag}: a blocker without a notify line`)
}
const section = (title) => console.log(`\n---------- ${title} ----------`)

if (run) {
  // ---------- 6. every stage in every outcome ----------
  section('stages × outcomes')
  const CASES = [
    ['check, all products', { stage: 'check', date: D }],
    ['check, one product', { stage: 'check', slug: S, date: D }],
    ['research tiktok', { stage: 'research', slug: S, date: D, platform: 'tiktok' }],
    ['research, loose case', { stage: 'Research', slug: S, date: D, platform: 'Threads' }],
    ['teardown', { stage: 'teardown', slug: S, date: D }],
    ['script B', { stage: 'script', slug: S, date: D, choice: 'b' }],
    ['master, 20 credits', { stage: 'master', slug: S, date: D, approvedCredits: 20, notes: 'Cheaper plan.' }],
    ['master, free only', { stage: 'master', slug: S, date: D, approvedCredits: '0' }],
    ['edit tiktok', { stage: 'edit', slug: S, date: D, platforms: ['tiktok'] }],
    ['edit 4 platforms', { stage: 'edit', slug: S, date: D, platforms: ['TikTok', 'facebook', 'instagram', 'threads'], label: 'Kem chống nắng' }],
    ['edit 2 platforms, deliver only', { stage: 'edit', slug: S, date: D, platforms: ['instagram', 'threads'], deliverOnly: true }],
    ['variants tiktok, 2 hooks', { stage: 'variants', slug: S, date: D, platform: 'tiktok', count: 2, label: 'test 3' }],
  ]
  const MODES = ['clean', 'issues', 'blocked', 'needs_approval', 'fail']
  for (const [name, args] of CASES) {
    for (const mode of MODES) {
      runs++
      const r = await runCase(args, mode)
      const tag = `${name} [${mode}]`
      if (r.error) fail(`${tag}: crashed: ${(r.error.stack || String(r.error)).split('\n').slice(0, 3).join(' | ')}`)
      else conductorFields(tag, r.result)
      r.problems.forEach((p) => fail(`${tag}: ${p}`))
      console.log(`${tag.padEnd(48)} ${String(r.calls.length).padStart(2)} agent(s)  ${outcome(r)}`)
      if (verbose) console.log(`${' '.repeat(6)}${r.calls.map((c) => c.label).join(' → ')}`)
    }
  }

  // ---------- 7. argument validation, every stage ----------
  section('argument validation')
  const GUARDS = [
    ['args as broken JSON', '{stage: research', /args must be an object/],
    ['no workspace folder (home)', { stage: 'check', home: '' }, /Pass home \(the workspace folder/],
    ['no plugin folder', { stage: 'teardown', slug: S, plugin: '   ' }, /and plugin \(the phong-studio plugin folder/],
    ['args as a list', ['research'], /args must be an object/],
    ['unknown stage', { stage: 'publish', slug: S }, /Unknown stage "publish"/],
    ['old 4x4 stage name', { stage: 'produce', slug: S }, /Unknown stage "produce"/],
    ['check with a bad slug', { stage: 'check', slug: 'Bad Slug' }, /slug/],
    ['bad date', { stage: 'teardown', slug: S, date: '25/10/2026' }, /date is today as YYYY-MM-DD/],
    ['research without a slug', { stage: 'research', date: D, platform: 'tiktok' }, /slug/],
    ['research with a bad slug', { stage: 'research', slug: 'My Product!', platform: 'tiktok' }, /slug/],
    ['research without a platform', { stage: 'research', slug: S }, /needs platform/],
    ['research with a bad platform', { stage: 'research', slug: S, platform: 'youtube' }, /Unknown platform "youtube"/],
    ['research with platform "all"', { stage: 'research', slug: S, platform: 'all' }, /only ONE platform/],
    ['research with a list', { stage: 'research', slug: S, platform: ['tiktok', 'threads'] }, /only ONE platform/],
    ['research with platforms', { stage: 'research', slug: S, platforms: ['tiktok'] }, /not platforms/],
    ['research with paidTools as a string', { stage: 'research', slug: S, platform: 'tiktok', paidTools: 'apify' }, /paidTools must be a list of tool names/],
    ['research with a number in paidTools', { stage: 'research', slug: S, platform: 'tiktok', paidTools: ['apify', 3] }, /paidTools must be a list of tool names/],
    ['research with a blank paid tool', { stage: 'research', slug: S, platform: 'tiktok', paidTools: ['  '] }, /paidTools must be a list of tool names/],
    ['teardown without a slug', { stage: 'teardown', date: D }, /slug/],
    ['script without a choice', { stage: 'script', slug: S }, /needs choice/],
    ['script with choice D', { stage: 'script', slug: S, choice: 'D' }, /needs choice.*not "D"/],
    ['script with a 4x4 option ID', { stage: 'script', slug: S, choice: 'TT1-A' }, /needs choice/],
    ['script with a number', { stage: 'script', slug: S, choice: 1 }, /needs choice/],
    ['master without approvedCredits', { stage: 'master', slug: S }, /needs approvedCredits/],
    ['master with negative credits', { stage: 'master', slug: S, approvedCredits: -5 }, /needs approvedCredits/],
    ['master with text as credits', { stage: 'master', slug: S, approvedCredits: 'lots' }, /needs approvedCredits/],
    ['master with true as credits', { stage: 'master', slug: S, approvedCredits: true }, /needs approvedCredits/],
    ['master with empty credits', { stage: 'master', slug: S, approvedCredits: '' }, /needs approvedCredits/],
    ['master with ugcPreset "yes"', { stage: 'master', slug: S, approvedCredits: 10, ugcPreset: 'yes' }, /ugcPreset must be true or false/],
    ['master with ugcPreset 1', { stage: 'master', slug: S, approvedCredits: 10, ugcPreset: 1 }, /ugcPreset must be true or false/],
    ['edit without platforms', { stage: 'edit', slug: S }, /needs platforms/],
    ['edit with platform (singular)', { stage: 'edit', slug: S, platform: 'tiktok' }, /takes platforms/],
    ['edit with an empty list', { stage: 'edit', slug: S, platforms: [] }, /needs platforms/],
    ['edit with a string', { stage: 'edit', slug: S, platforms: 'tiktok' }, /needs platforms/],
    ['edit with a bad platform', { stage: 'edit', slug: S, platforms: ['tiktok', 'youtube'] }, /Unknown platform\(s\) in platforms: youtube/],
    ['edit with a platform twice', { stage: 'edit', slug: S, platforms: ['tiktok', 'TikTok'] }, /more than once/],
    ['edit with a slash in the label', { stage: 'edit', slug: S, platforms: ['tiktok'], label: 'a/b' }, /label names the results folders/],
    ['edit with a blank label', { stage: 'edit', slug: S, platforms: ['tiktok'], label: '   ' }, /label names the results folders/],
    ['edit with a long label', { stage: 'edit', slug: S, platforms: ['tiktok'], label: 'x'.repeat(61) }, /label names the results folders/],
    ['edit with deliverOnly "yes"', { stage: 'edit', slug: S, platforms: ['tiktok'], deliverOnly: 'yes' }, /deliverOnly must be true or false/],
    ['research with posts as a string', { stage: 'research', slug: S, platform: 'tiktok', posts: 'https://www.tiktok.com/@a/video/1' }, /posts is a list of 1-3 post links/],
    ['research with an empty posts list', { stage: 'research', slug: S, platform: 'tiktok', posts: [] }, /posts is a list of 1-3 post links/],
    ['research with 4 posts', { stage: 'research', slug: S, platform: 'tiktok', posts: ['https://www.tiktok.com/@a/video/1', 'https://www.tiktok.com/@a/video/2', 'https://www.tiktok.com/@a/video/3', 'https://www.tiktok.com/@a/video/4'] }, /posts is a list of 1-3 post links/],
    ['research with a post that is no link', { stage: 'research', slug: S, platform: 'tiktok', posts: ['tiktok.com/@a/video/1'] }, /isn't a link/],
    ['research with a post on another platform', { stage: 'research', slug: S, platform: 'tiktok', posts: ['https://www.instagram.com/reel/abc/'] }, /isn't a TikTok link\. Research scrapes only the ONE platform/],
    ['research tiktok with an Ad Library link', { stage: 'research', slug: S, platform: 'tiktok', posts: ['https://www.facebook.com/ads/library/?id=1'] }, /isn't a TikTok link/],
    ['research with a post twice', { stage: 'research', slug: S, platform: 'tiktok', posts: ['https://www.tiktok.com/@a/video/1', 'https://www.tiktok.com/@a/video/1'] }, /same link more than once/],
    ['a bad niche', { stage: 'research', slug: S, platform: 'tiktok', niche: 'Đồ ăn dặm' }, /niche is the product category as a slug/],
    ['a niche that is no string', { stage: 'teardown', slug: S, niche: 5 }, /niche is the product category as a slug/],
    ['master with music "old"', { stage: 'master', slug: S, approvedCredits: 10, music: 'old' }, /music is "new" .* or "library"/],
    ['master with music true', { stage: 'master', slug: S, approvedCredits: 10, music: true }, /music is "new" .* or "library"/],
    ['variants without a platform', { stage: 'variants', slug: S, count: 3 }, /variants stage needs platform/],
    ['variants with a bad platform', { stage: 'variants', slug: S, platform: 'youtube' }, /variants stage needs platform/],
    ['variants with platforms', { stage: 'variants', slug: S, platforms: ['tiktok'] }, /not platforms/],
    ['variants with count 0', { stage: 'variants', slug: S, platform: 'tiktok', count: 0 }, /count is the number of hook variants: a whole number from 1 to 5/],
    ['variants with count 6', { stage: 'variants', slug: S, platform: 'tiktok', count: 6 }, /count is the number of hook variants/],
    ['variants with count 2.5', { stage: 'variants', slug: S, platform: 'tiktok', count: 2.5 }, /count is the number of hook variants/],
    ['variants with count "many"', { stage: 'variants', slug: S, platform: 'tiktok', count: 'many' }, /count is the number of hook variants/],
    ['variants with count true', { stage: 'variants', slug: S, platform: 'tiktok', count: true }, /count is the number of hook variants/],
    ['variants with a slash in the label', { stage: 'variants', slug: S, platform: 'tiktok', label: 'a/b' }, /label names the results folders/],
  ]
  for (const [name, args, want] of GUARDS) {
    runs++
    const r = await runCase(args, 'clean')
    let verdict = 'refused, as it should be'
    if (r.error) verdict = `crashed: ${r.error.message}`
    else if (r.calls.length) verdict = `started ${r.calls.length} agent(s); it must stop before any agent runs`
    else if (!r.result || !r.result.error) verdict = 'returned no error message'
    else if (!want.test(r.result.error)) verdict = `the message doesn't say what's wrong: ${r.result.error}`
    else conductorFields(name, r.result)
    if (verdict !== 'refused, as it should be') fail(`${name}: ${verdict}`)
    console.log(`${name.padEnd(48)} ${verdict}`)
  }

  // ---------- 8. agents, types and models per stage ----------
  section('agents, types and models per stage')
  const EDIT3 = ['tiktok', 'instagram', 'threads']
  const PL = { tiktok: 'TikTok', instagram: 'Instagram', threads: 'Threads', facebook: 'Facebook' }
  const editSet = (pls, issues) => {
    const [first, ...rest] = pls
    return [
      `Agent 04 · Edit ${PL[first]}|${NS}dung|opus`,
      ...pls.map((p) => `Agent 04 · Reach check ${PL[p]}|${NS}nghien-cuu|sonnet`),
      ...rest.map((p) => `Agent 04 · Cut ${PL[p]}|${NS}dung|sonnet`),
      ...pls.map((p) => `Video QA ${PL[p]}|${NS}kiem-duyet|sonnet`),
      ...pls.map((p) => (issues ? `Agent 04 · QA fixes ${PL[p]}|${NS}dung|sonnet` : `Agent 04 · Delivery ${PL[p]}|${NS}dang-bai|haiku`)),
    ]
  }
  const EXPECT = [
    ['check', { stage: 'check', date: D }, 'clean', ['Readiness check|-|haiku']],
    ['research tiktok (facts exist, no review)', { stage: 'research', slug: S, date: D, platform: 'tiktok' }, 'clean', ['File check|-|haiku', `Agent 01 · Research TikTok|${NS}nghien-cuu|sonnet`]],
    ['research tiktok, issues mode (no review)', { stage: 'research', slug: S, date: D, platform: 'tiktok' }, 'issues', ['File check|-|haiku', `Agent 01 · Research TikTok|${NS}nghien-cuu|sonnet`]],
    ['research facebook (adlib inside)', { stage: 'research', slug: S, date: D, platform: 'facebook' }, 'clean', ['File check|-|haiku', `Agent 01 · Research Facebook|${NS}nghien-cuu|sonnet`]],
    ['teardown', { stage: 'teardown', slug: S, date: D }, 'clean', [`Agent 02 · Teardown|${NS}noi-dung|opus`]],
    ['teardown, issues mode (no review)', { stage: 'teardown', slug: S, date: D }, 'issues', [`Agent 02 · Teardown|${NS}noi-dung|opus`]],
    ['script', { stage: 'script', slug: S, date: D, choice: 'A' }, 'clean', [`Agent 03 · Script|${NS}bien-kich|opus`, `Script review|${NS}kiem-duyet|sonnet`]],
    ['script, review finds issues', { stage: 'script', slug: S, date: D, choice: 'A' }, 'issues', [`Agent 03 · Script|${NS}bien-kich|opus`, `Script review|${NS}kiem-duyet|sonnet`, `Agent 03 · script fixes|${NS}bien-kich|sonnet`]],
    ['master', { stage: 'master', slug: S, date: D, approvedCredits: 20 }, 'clean', ['Balance check|-|haiku', `Agent 03 · Master|${NS}san-xuat-hinh|sonnet`]],
    ['master, free only (no balance check)', { stage: 'master', slug: S, date: D, approvedCredits: 0 }, 'clean', [`Agent 03 · Master|${NS}san-xuat-hinh|sonnet`]],
    ['edit tiktok', { stage: 'edit', slug: S, date: D, platforms: ['tiktok'] }, 'clean', editSet(['tiktok'], false)],
    ['edit tiktok + instagram + threads', { stage: 'edit', slug: S, date: D, platforms: EDIT3 }, 'clean', editSet(EDIT3, false)],
    ['edit 3 platforms, QA finds issues', { stage: 'edit', slug: S, date: D, platforms: EDIT3 }, 'issues', editSet(EDIT3, true)],
    ['edit, deliver only', { stage: 'edit', slug: S, date: D, platforms: ['facebook', 'threads'], deliverOnly: true }, 'clean', [`Agent 04 · Delivery Facebook|${NS}dang-bai|haiku`, `Agent 04 · Delivery Threads|${NS}dang-bai|haiku`]],
    ['variants, 2 hooks', { stage: 'variants', slug: S, date: D, platform: 'tiktok', count: 2 }, 'clean', [
      `Agent 02 · Hooks|${NS}noi-dung|sonnet`, `Hook review|${NS}kiem-duyet|sonnet`, `Agent 03 · Hook voice|${NS}bien-kich|sonnet`,
      ...['V1', 'V2'].flatMap((v) => [`Agent 04 · Variant ${v} TikTok|${NS}dung|sonnet`, `Variant QA ${v} TikTok|${NS}kiem-duyet|sonnet`, `Agent 04 · Delivery TikTok ${v}|${NS}dang-bai|haiku`]),
    ]],
    ['variants, review and QA find issues', { stage: 'variants', slug: S, date: D, platform: 'instagram', count: 1 }, 'issues', [
      `Agent 02 · Hooks|${NS}noi-dung|sonnet`, `Hook review|${NS}kiem-duyet|sonnet`, `Agent 02 · hook fixes|${NS}noi-dung|sonnet`, `Agent 03 · Hook voice|${NS}bien-kich|sonnet`,
      `Agent 04 · Variant V1 Instagram|${NS}dung|sonnet`, `Variant QA V1 Instagram|${NS}kiem-duyet|sonnet`, `Agent 04 · QA fixes Instagram V1|${NS}dung|sonnet`,
    ]],
    ['variants, default count 3', { stage: 'variants', slug: S, date: D, platform: 'threads' }, 'clean', [
      `Agent 02 · Hooks|${NS}noi-dung|sonnet`, `Hook review|${NS}kiem-duyet|sonnet`, `Agent 03 · Hook voice|${NS}bien-kich|sonnet`,
      ...['V1', 'V2', 'V3'].flatMap((v) => [`Agent 04 · Variant ${v} Threads|${NS}dung|sonnet`, `Variant QA ${v} Threads|${NS}kiem-duyet|sonnet`, `Agent 04 · Delivery Threads ${v}|${NS}dang-bai|haiku`]),
    ]],
  ]
  for (const [name, args, mode, want] of EXPECT) {
    runs++
    const r = await runCase(args, mode)
    if (r.error) {
      fail(`${name}: crashed: ${r.error.message}`)
      continue
    }
    const got = r.calls.map(show)
    if (!sameSet(got, want)) fail(`${name}: agents\n      got:  ${[...got].sort().join(', ')}\n      want: ${[...want].sort().join(', ')}`)
    console.log(`${name.padEnd(48)} ${String(got.length).padStart(2)} agent(s)${sameSet(got, want) ? '' : '  MISMATCH'}`)
  }

  // ---------- 9. models per step ----------
  section('models per step')
  const all = []
  for (const [, args] of CASES) for (const mode of ['clean', 'issues']) all.push(...(await runCase(args, mode)).calls)
  const byModel = {}
  for (const c of all) {
    runs++
    if (!['opus', 'sonnet', 'haiku'].includes(c.model)) fail(`${c.label}: model is "${c.model}", not opus, sonnet or haiku`)
    if (c.model === 'haiku' && c.effort !== 'low') fail(`${c.label}: a Haiku step must run at effort low`)
    ;(byModel[c.model] = byModel[c.model] || new Set()).add(c.label.replace(/ (Facebook|Instagram|TikTok|Threads)$/, ' <platform>'))
  }
  // The spec table: which steps run on which model.
  const MODEL_OF = [
    [/^Readiness check$|^File check$|^Balance check$|^Agent 04 · Delivery /, 'haiku'],
    [/^Agent 02 · Teardown$|^Agent 03 · Script$|^Agent 04 · Edit /, 'opus'],
    [/^Agent 01 · |^Script review$|^Agent 03 · script fixes$|^Agent 03 · Master$|^Agent 04 · (Cut|QA fixes|Reach check) |^Video QA |^Agent 02 · (Hooks|hook fixes)$|^Hook review$|^Agent 03 · Hook voice$|^Agent 04 · Variant |^Variant QA /, 'sonnet'],
  ]
  for (const c of all) {
    const rule = MODEL_OF.find(([re]) => re.test(c.label))
    if (!rule) fail(`${c.label}: no model rule in the test for this step`)
    else if (rule[1] !== c.model) fail(`${c.label}: runs on ${c.model}, the spec says ${rule[1]}`)
  }
  for (const m of ['opus', 'sonnet', 'haiku']) console.log(`${m.padEnd(7)} ${[...(byModel[m] || [])].sort().join(' · ')}`)

  // ---------- 10. research: the product-facts skip ----------
  section('research: product facts skipped when they exist')
  const RA = { stage: 'research', slug: S, date: D, platform: 'tiktok' }
  const FACTS = 'Agent 01 · Product facts'
  for (const [name, fileCheck, wantFacts] of [
    ['facts file exists', { product_facts: true }, false],
    ['facts file missing', { product_facts: false }, true],
    ['file check agent dies', null, true],
  ]) {
    runs++
    const r = await runCase(RA, 'clean', { respond: (l) => (l === 'File check' ? fileCheck : undefined), slow: /^Agent 01 · / })
    if (r.error) {
      fail(`facts skip, ${name}: crashed: ${r.error.message}`)
      continue
    }
    r.problems.forEach((p) => fail(`facts skip, ${name}: ${p}`))
    const ran = r.calls.some((c) => c.label === FACTS)
    if (ran !== wantFacts) fail(`facts skip, ${name}: the product facts agent ${ran ? 'ran' : 'did not run'}`)
    if (r.calls[0].label !== 'File check') fail(`facts skip, ${name}: the file check must run first`)
    const fc = r.calls.find((c) => c.label === 'File check')
    if (!/product-facts\.md/.test(fc.prompt) || !/Change nothing/.test(fc.prompt)) fail(`facts skip, ${name}: the file check prompt doesn't name the facts file or says it may change things`)
    const scrape = r.calls.find((c) => c.label === 'Agent 01 · Research TikTok')
    const facts = r.calls.find((c) => c.label === FACTS)
    if (r.calls.length !== (wantFacts ? 3 : 2)) fail(`facts skip, ${name}: ${r.calls.length} agents (${r.calls.map((c) => c.label).join(', ')})`)
    if (wantFacts) {
      const firstEnd = r.events.findIndex((e) => e.startsWith('end '))
      if (r.events.slice(0, firstEnd).filter((e) => e.startsWith('start ')).length < 2) fail(`facts skip, ${name}: facts and scraping ran one after the other (${r.events.join(' → ')})`)
      if (!/being written at the same time/.test(scrape.prompt)) fail(`facts skip, ${name}: the scrape prompt doesn't say the facts are being written at the same time`)
      if (!facts || facts.agentType !== `${NS}nghien-cuu`) fail(`facts skip, ${name}: the facts run isn't ${NS}nghien-cuu`)
      if (r.result.product_facts !== 'made in this run') fail(`facts skip, ${name}: result.product_facts is ${JSON.stringify(r.result.product_facts)}`)
    } else {
      if (/being written at the same time/.test(scrape.prompt)) fail(`facts skip, ${name}: the scrape prompt says the facts are being written`)
      if (r.result.product_facts !== 'existed (skipped)') fail(`facts skip, ${name}: result.product_facts is ${JSON.stringify(r.result.product_facts)}`)
    }
    console.log(`${name.padEnd(48)} product facts ${ran ? 'run' : 'skipped'} · ${r.calls.length} agents`)
  }

  // ---------- 10b. research: no review round, so Agent 01's own tasks end with the self-check ----------
  section('research: self-checks instead of a review')
  {
    const SELF = [
      [/Every link opens/, 'every link opens'],
      [/Every metric and fact has its source and the date it was read/, 'every metric has its source and date'],
      [/its transcript \(or the reason there is none/, 'each top-3 post has its transcript, or why none'],
      [/its first-3-s frames/, 'each top-3 post has its first-3-s frames'],
      [/the reason it made the top 3/, 'the reason each post made the top 3'],
      [/no independent review follows this step/, 'says no review follows'],
    ]
    for (const p of ['tiktok', 'facebook', 'instagram', 'threads']) {
      runs++
      const r = await runCase({ stage: 'research', slug: S, date: D, platform: p }, 'issues', { respond: (l) => (l === 'File check' ? { product_facts: false } : undefined) })
      if (r.calls.some((c) => /review|fixes/i.test(c.label))) fail(`research ${p}: a review or fix agent ran: ${r.calls.map((c) => c.label).join(', ')}`)
      const scrape = r.calls.find((c) => c.label === `Agent 01 · Research ${PL[p]}`).prompt
      const facts = r.calls.find((c) => c.label === FACTS).prompt
      for (const [re, what] of SELF) if (!re.test(scrape.slice(scrape.indexOf('Before you return:')))) fail(`research ${p}: the scrape self-check lacks: ${what}`)
      for (const [re, what] of [SELF[0], SELF[1], SELF[5]]) if (!re.test(facts.slice(facts.indexOf('Before you return:')))) fail(`research ${p}: the facts self-check lacks: ${what}`)
      if (['review', 'fixed', 'nits'].some((k) => k in r.result)) fail(`research ${p}: the result still has review fields`)
      console.log(`${`research ${p}`.padEnd(48)} ${r.calls.map((c) => c.label).join(' + ')}`)
    }
  }

  // ---------- 10c. research: the Meta Ad Library runs for Facebook, Instagram and Threads, not TikTok ----------
  section('research: Meta Ad Library')
  for (const p of ['facebook', 'instagram', 'threads', 'tiktok']) {
    runs++
    const want = p !== 'tiktok'
    const r = await runCase({ stage: 'research', slug: S, date: D, platform: p }, 'clean')
    const pr = r.calls.find((c) => c.label === `Agent 01 · Research ${PL[p]}`).prompt
    const checks = [
      [/Meta Ad Library first \(automatic for Facebook, Instagram and Threads\)/.test(pr), 'the Ad Library step'],
      [/references\\ad-library-teardown\.md/.test(pr), 'the ad-library-teardown skill'],
      [/Meta Ad Library chung/.test(pr), "the manual's Meta Ad Library section"],
      [pr.includes('san-pham\\test-product\\nghien-cuu\\meta-ad-library.md'), 'meta-ad-library.md'],
      [/The top 3 may include ads/.test(pr), 'ads may be in the top 3'],
      [/Write only inside .*nghien-cuu\\[a-z]+, plus .*meta-ad-library\.md and the raw folder beside it\./.test(pr), 'the write scope for meta-ad-library.md'],
    ]
    for (const [has, what] of checks) if (has !== want) fail(`adlib ${p}: the prompt ${has ? 'has' : 'lacks'} ${what}`)
    if (r.calls.length !== 2) fail(`adlib ${p}: ${r.calls.length} agents; the Ad Library pass runs inside the research agent`)
    const x = r.result
    if (want ? !/meta-ad-library\.md$/.test(x.meta_ad_library || '') && x.meta_ad_library !== 'fake-meta_ad_library' : x.meta_ad_library !== null) fail(`adlib ${p}: result.meta_ad_library is ${JSON.stringify(x.meta_ad_library)}`)
    if (want ? typeof x.ads_found !== 'number' : x.ads_found !== null) fail(`adlib ${p}: result.ads_found is ${JSON.stringify(x.ads_found)}`)
    console.log(`${`research ${p}`.padEnd(48)} Meta Ad Library ${want ? 'runs' : 'skipped'}`)
  }
  // The result falls back to the known path when the agent leaves meta_ad_library out.
  {
    runs++
    const r = await runCase({ stage: 'research', slug: S, date: D, platform: 'threads' }, 'clean', {
      respond: (l) => (l === 'Agent 01 · Research Threads' ? { status: 'done', blockers: [], sheet: 'S', posts: [], gaps: [] } : undefined),
    })
    if (!/test-product\\nghien-cuu\\meta-ad-library\.md$/.test(r.result.meta_ad_library)) fail(`adlib fallback: result.meta_ad_library is ${JSON.stringify(r.result.meta_ad_library)}`)
  }

  // ---------- 10d. research: paidTools ----------
  section('research: paidTools')
  for (const [name, tools, want, notWant] of [
    ['default', undefined, /ScrapeCreators is approved by default for this run; no other paid tool is approved/, /also approved/],
    ['one more tool', ['apify'], /ScrapeCreators is approved by default for this run; the owner also approved apify for this run; stay within any limit in the owner notes/, /no other paid tool/],
    ['ScrapeCreators listed again', ['ScrapeCreators', 'apify', 'apify'], /the owner also approved apify for this run;/, /approved ScrapeCreators|apify, apify/],
  ]) {
    runs++
    const r = await runCase({ stage: 'research', slug: S, date: D, platform: 'instagram', paidTools: tools }, 'clean', { respond: (l) => (l === 'File check' ? { product_facts: false } : undefined) })
    for (const lbl of ['Agent 01 · Research Instagram', FACTS]) {
      const pr = r.calls.find((c) => c.label === lbl).prompt
      if (!want.test(pr)) fail(`paidTools ${name}: ${lbl} lacks ${want}`)
      if (notWant.test(pr)) fail(`paidTools ${name}: ${lbl} has ${notWant}`)
    }
    if (!Array.isArray(r.result.paid_tools) || r.result.paid_tools[0] !== 'ScrapeCreators') fail(`paidTools ${name}: result.paid_tools is ${JSON.stringify(r.result.paid_tools)}`)
    console.log(`${`paidTools ${name}`.padEnd(48)} ${JSON.stringify(r.result.paid_tools)}`)
  }

  // ---------- 11. script: ONE combined review, then fixes, before credits ----------
  section('script: one combined review plus fixes')
  for (const mode of ['clean', 'issues']) {
    runs++
    const r = await runCase({ stage: 'script', slug: S, date: D, choice: 'C' }, mode)
    const reviews = r.calls.filter((c) => /review|QA|re-check|check$/i.test(c.label))
    const fixes = r.calls.filter((c) => /fixes/.test(c.label))
    if (reviews.length !== 1 || reviews[0].label !== 'Script review') fail(`script [${mode}]: ${reviews.length} review(s) (${reviews.map((c) => c.label).join(', ')}); exactly one combined review must run`)
    if (fixes.length !== (mode === 'issues' ? 1 : 0)) fail(`script [${mode}]: ${fixes.length} fix run(s)`)
    const order = r.calls.map((c) => c.label)
    if (mode === 'issues' && !(order.indexOf('Agent 03 · Script') < order.indexOf('Script review') && order.indexOf('Script review') < order.indexOf('Agent 03 · script fixes'))) fail(`script [${mode}]: the order must be script → review → fixes, got ${order.join(' → ')}`)
    const rp = reviews[0] ? reviews[0].prompt : ''
    for (const [need, what] of [
      [/kiem-tra-noi-dung\.py/, 'runs kiem-tra-noi-dung.py'],
      [/compliance-checker/, 'applies compliance-checker'],
      [/FTC defaults differ from the House rules, the House rules win/, 'lets the House rules win over FTC defaults'],
      [/humanizer/, 'applies the humanizer'],
      [/loi-noi-viet/, 'applies loi-noi-viet'],
      [/ONE combined review/, 'says it is the one combined review'],
      [/before any credits are spent/, 'runs before credits'],
      [/Don't edit any file and generate nothing/, 'changes nothing'],
    ]) {
      if (!need.test(rp)) fail(`script review: the prompt never ${what}`)
    }
    if (mode === 'issues') {
      const fp = fixes[0].prompt
      if (!/fix-plan-\w+\.md/.test(fp)) fail('script fixes: no checkpoint file')
      if (!/re-quote it/.test(fp)) fail('script fixes: no re-quote rule')
      if (!/script\.md first/.test(fp)) fail('script fixes: script.md (the single source) is not fixed first')
      if (r.result.fixed !== 1) fail(`script fixes: result.fixed is ${r.result.fixed}`)
    }
    console.log(`${`script [${mode}]`.padEnd(48)} ${order.join(' → ')}`)
  }

  // ---------- 12. edit: platforms at once; the first does the full edit, the others cut from it ----------
  section('edit: platforms in parallel')
  {
    runs++
    const r = await runCase({ stage: 'edit', slug: S, date: D, platforms: EDIT3 }, 'clean', { slow: /./ })
    const at = (what) => r.events.indexOf(what)
    const firstEdit = 'Agent 04 · Edit TikTok'
    const checks = [
      [at('start Agent 04 · Reach check Instagram') < at(`end ${firstEdit}`), 'the reach checks run beside the first edit'],
      [at('start Agent 04 · Reach check TikTok') < at(`end ${firstEdit}`), "the first platform's reach check runs beside its edit"],
      [at('start Agent 04 · Cut Instagram') > at(`end ${firstEdit}`), 'a cut starts only after the full edit ends'],
      [at('start Agent 04 · Cut Threads') > at(`end ${firstEdit}`), 'a cut starts only after the full edit ends'],
      [at('start Agent 04 · Cut Threads') < at('end Agent 04 · Cut Instagram') && at('start Agent 04 · Cut Instagram') < at('end Agent 04 · Cut Threads'), 'the cuts run at the same time'],
      [at('start Video QA TikTok') < at('end Agent 04 · Cut Instagram'), "the first platform's QA runs beside the cuts"],
      [at('start Agent 04 · Delivery Instagram') > at('end Video QA Instagram'), 'delivery comes after its QA'],
      [at('start Agent 04 · Delivery TikTok') < at('end Agent 04 · Delivery Threads'), 'the deliveries overlap'],
    ]
    for (const [ok, what] of checks) if (!ok) fail(`edit parallel: ${what} (${r.events.join(' → ')})`)
    const edit = r.calls.find((c) => c.label === firstEdit)
    const cut = r.calls.find((c) => c.label === 'Agent 04 · Cut Instagram')
    if (!/the full EDIT for TikTok, from the master/.test(edit.prompt) || !/rough-cut\.mp4/.test(edit.prompt)) fail('edit parallel: the first edit is not told to edit in full from the master rough cut')
    if (!/Instagram and Threads versions are cut from yours/.test(edit.prompt)) fail('edit parallel: the first edit is not told the others are cut from it')
    if (!cut.prompt.includes('test-product\\dung\\tiktok\\hf') || !/never change TikTok's files/.test(cut.prompt)) fail("edit parallel: the cut doesn't start from the TikTok project, or may change it")
    for (const [lbl, need] of [
      [firstEdit, /dung\\references\\hf-ugc\.md/],
      [firstEdit, /Don't use embedded-captions or music-to-video/],
      [firstEdit, /template-ugc/],
      [firstEdit, /tiktok-khong-nhac\.mp4/],
      ['Agent 04 · Cut Instagram', /instagram-bia\.jpg/],
      ['Agent 04 · Cut Threads', /main post first, then the replies/],
    ]) {
      const c = r.calls.find((x) => x.label === lbl)
      if (!need.test(c.prompt)) fail(`edit prompts: ${lbl} lacks ${need}`)
    }
    if (r.result.next_step !== 'done' || r.result.results.length !== 3 || !r.result.results.every((x) => x.next_step === 'done')) fail(`edit parallel: result ${JSON.stringify(r.result.results.map((x) => x.next_step))}`)
    console.log(`${'3 platforms, timing'.padEnd(48)} ${checks.filter(([ok]) => ok).length}/${checks.length} ordering checks`)

    // The stem check (kiem-tra-nhac.sh, exit 1 on FAIL) in every edit, cut and QA prompt; what a cut must keep; caption.md word for word.
    runs++
    const stemRe = (p) => new RegExp(`bash "[^"]*scripts\\\\edit\\\\kiem-tra-nhac\\.sh" "[^"]*test-product\\\\dung\\\\${p}\\\\stems\\\\voice\\.wav" "[^"]*\\\\stems\\\\music\\.wav"`)
    const SURVIVE = /keeps every mandatory line .* and the CTA with the offer, word for word as in script\.md|mandatory line .* and the CTA with the offer survive the cut, word for word/
    const WORD = /caption\.md never changes, adds or drops a word of script\.md/
    let n = 0
    for (const c of r.calls.filter((x) => /^Agent 04 · (Edit|Cut) |^Video QA /.test(x.label))) {
      n++
      const p = c.label.split(' ').pop().toLowerCase()
      const isCut = /Cut /.test(c.label) || (/^Video QA /.test(c.label) && p !== 'tiktok')
      if (!stemRe(p).test(c.prompt)) fail(`${c.label}: no kiem-tra-nhac.sh stem check on its own stems`)
      if (!/exit(s)? 1|exit 1/.test(c.prompt)) fail(`${c.label}: doesn't say the stem check exits 1 on FAIL`)
      if (/measure it the same way with ffmpeg|if the script has no stem check yet/.test(c.prompt)) fail(`${c.label}: still has the old ffmpeg fallback`)
      if (SURVIVE.test(c.prompt) !== isCut) fail(`${c.label}: the cut-survival check is ${isCut ? 'missing' : 'there, though this is no cut'}`)
      if (!WORD.test(c.prompt)) fail(`${c.label}: caption.md isn't held to script.md word for word`)
      if (/^Video QA /.test(c.label) && !/First run the automatic QA yourself/.test(c.prompt)) fail(`${c.label}: the QA doesn't run the automatic QA (with the stem check) itself`)
      if (!c.prompt.includes(`qa-tu-dong.sh" ${p} test-product`)) fail(`${c.label}: no automatic QA (qa-tu-dong.sh) for its own platform`)
      if (/^Video QA /.test(c.label) && isCut && !/cut from the TikTok edit/.test(c.prompt)) fail(`${c.label}: the QA isn't told it checks a cut`)
    }
    console.log(`${'stem check, cut survival, caption word for word'.padEnd(48)} ${n} edit/cut/QA prompts`)
  }
  // The first edit stops: the others can't be cut, and say why.
  for (const [name, canned, want] of [
    ['first edit blocked', { status: 'blocked', blockers: ['no edit package'], renders: [], caption: '', music: '', decisions_needed: [] }, 'blocked'],
    ['first edit needs credits', { status: 'needs_approval', blockers: [], renders: [], caption: '', music: '', pending_quote: '8 credits for a track', decisions_needed: [] }, 'approve credits'],
    ['first edit agent dies', null, 'retry'],
  ]) {
    runs++
    const r = await runCase({ stage: 'edit', slug: S, date: D, platforms: EDIT3 }, 'clean', { respond: (l) => (l === 'Agent 04 · Edit TikTok' ? canned : undefined) })
    const x = r.result
    if (r.error) {
      fail(`${name}: crashed: ${r.error.message}`)
      continue
    }
    if (r.calls.some((c) => /^Agent 04 · (Cut|Delivery)|^Video QA/.test(c.label))) fail(`${name}: a cut, QA or delivery ran after the first edit stopped`)
    if (x.results[0].next_step !== want) fail(`${name}: the first platform's next_step is ${x.results[0].next_step}, want ${want}`)
    if (!x.results.slice(1).every((y) => y.next_step === 'blocked' && /Waits for the TikTok edit/.test(y.blockers[0]))) fail(`${name}: the other platforms don't say they wait for the TikTok edit`)
    if (want === 'approve credits' && !x.approvals_needed.some((a) => /8 credits/.test(a))) fail(`${name}: the music quote is not in approvals_needed`)
    conductorFields(name, x)
    if (!x.notify) fail(`${name}: no notify line`)
    console.log(`${name.padEnd(48)} ${x.next_step} · ${x.results.map((y) => `${y.platform}: ${y.next_step}`).join(', ')}`)
  }

  // ---------- 13. edit: deliverOnly ----------
  section('edit: deliverOnly')
  {
    runs++
    const r = await runCase({ stage: 'edit', slug: S, date: D, platforms: ['tiktok', 'instagram', 'facebook'], deliverOnly: true, label: 'Kem chống nắng' }, 'clean', { slow: /Delivery/ })
    const labels = r.calls.map((c) => c.label)
    if (labels.some((l) => !/^Agent 04 · Delivery /.test(l))) fail(`deliverOnly: other agents ran: ${labels.join(', ')}`)
    if (labels.length !== 3) fail(`deliverOnly: ${labels.length} deliveries for 3 platforms`)
    const firstEnd = r.events.findIndex((e) => e.startsWith('end '))
    if (r.events.slice(0, firstEnd).filter((e) => e.startsWith('start ')).length < 3) fail(`deliverOnly: the deliveries ran one after the other (${r.events.join(' → ')})`)
    if (r.result.deliver_only !== true || r.result.label !== 'Kem chống nắng') fail('deliverOnly: the result lacks deliver_only or the label')
    // The exact results layout of the spec, per platform.
    const HEADERS = ['CẦN LÀM TRƯỚC KHI ĐĂNG', 'FILE ĐỂ ĐĂNG', 'LINK + BÌNH LUẬN GHIM / REPLY 1', 'MẪU TRẢ LỜI BÌNH LUẬN / TIN NHẮN', 'GIỜ ĐĂNG', 'HASHTAG / CHỦ ĐỀ', 'NHÃN QUẢNG CÁO + NHÃN AI', 'NHẠC', 'ẢNH BÌA', 'THEO DÕI SỐ LIỆU (24 giờ / 7 ngày)', 'KHÁC']
    for (const [p, code] of [['tiktok', 'tt'], ['instagram', 'ig'], ['facebook', 'fb']]) {
      const c = r.calls.find((x) => x.label === `Agent 04 · Delivery ${PL[p]}`)
      const pr = c.prompt
      const pos = HEADERS.map((h) => pr.indexOf(`\n  ${h}\n`))
      if (pos.some((i) => i < 0)) fail(`delivery ${p}: missing header(s): ${HEADERS.filter((h, i) => pos[i] < 0).join(', ')}`)
      else if (pos.some((v, i) => i && v < pos[i - 1])) fail(`delivery ${p}: the headers are out of order`)
      const need = [
        `results\\${p}\\${code} Kem chống nắng (<stamp>)`,
        `"1 caption ${p} <stamp>.txt"`,
        'ONLY the text pasted into',
        `"2 tips-trick ${p} <stamp>.txt"`,
        `"${p} <stamp>.mp4"`,
        'AAC audio, for posting',
        '"xem VS Code\\<name> (xem VS Code).mp4"',
        '-c:v copy -c:a libmp3lame -q:a 2',
        'reach-check.md',
        'Nothing is posted',
        // The tracker row: the old script's wording, the CSV's own columns, and the write scope that allows it.
        `Append your row to ${HOME}\\results\\creative-tracker\\${p}.csv`,
        'date,slug,platform,post_url,angle,hook_id,hook_text,format,length_s,models,credits,cost_usd,affiliate_link,views_24h,views_7d,likes,comments,shares,saves,link_clicks,orders,commission,notes',
        'leave post_url and the results columns (views_24h to commission) empty for the owner',
        'affiliate_link (the owner\'s link word for word, or [LINK])',
        `and your row in ${HOME}\\results\\creative-tracker\\${p}.csv`,
      ]
      for (const n of need) if (!pr.includes(n)) fail(`delivery ${p}: the prompt lacks ${JSON.stringify(n)}`)
      const khong = pr.includes(`"${p}-khong-nhac <stamp>.mp4"`)
      if (khong !== (p !== 'facebook')) fail(`delivery ${p}: the no-music file is ${khong ? 'asked for' : 'missing'}`)
      if (pr.includes('"instagram-bia <stamp>.jpg"') !== (p === 'instagram')) fail(`delivery ${p}: the cover rule is wrong`)
    }
    console.log(`${'3 platforms, deliver only'.padEnd(48)} ${labels.length} deliveries at once, layout checked`)
  }
  // A delivery that skips a file of the layout shows up in attention.
  {
    runs++
    const good = { status: 'done', blockers: [], results_folder: 'R\\tt x (25-10-2026 14h30)', decisions_needed: [], files: ['1 caption tiktok 25-10-2026 14h30.txt', '2 tips-trick tiktok 25-10-2026 14h30.txt', 'tiktok 25-10-2026 14h30.mp4', 'tiktok-khong-nhac 25-10-2026 14h30.mp4', 'xem VS Code\\tiktok 25-10-2026 14h30 (xem VS Code).mp4', 'xem VS Code\\tiktok-khong-nhac 25-10-2026 14h30 (xem VS Code).mp4'] }
    const short = { ...good, files: good.files.filter((f) => !/khong-nhac/.test(f)) }
    const ok = await runCase({ stage: 'edit', slug: S, date: D, platforms: ['tiktok'], deliverOnly: true }, 'clean', { respond: (l) => (/Delivery/.test(l) ? good : undefined) })
    const bad = await runCase({ stage: 'edit', slug: S, date: D, platforms: ['tiktok'], deliverOnly: true }, 'clean', { respond: (l) => (/Delivery/.test(l) ? short : undefined) })
    if (ok.result.attention.length) fail(`delivery file check: a complete delivery still has attention: ${ok.result.attention.join(' | ')}`)
    if (!bad.result.attention.some((a) => /tiktok-khong-nhac <stamp>\.mp4/.test(a)) || !bad.result.attention.some((a) => /1 of 2 "xem VS Code" copies/.test(a))) fail(`delivery file check: missing files are not flagged: ${bad.result.attention.join(' | ')}`)
    if (!/^Delivered TikTok: R\\tt x/.test(ok.result.notify)) fail(`delivery: notify is ${JSON.stringify(ok.result.notify)}`)
    console.log(`${'delivered files against the layout'.padEnd(48)} complete: no flags · missing: ${bad.result.attention.length} flag(s)`)
  }

  // ---------- 14. the result fields the conductor needs at each gate ----------
  section('result fields at the gates')
  const GATES = [
    ['research → teardown', { stage: 'research', slug: S, date: D, platform: 'tiktok' }, {}, (x) => [
      [x.next_step === 'teardown', 'next_step is teardown'],
      [Array.isArray(x.posts) && x.posts.length >= 1, 'posts are returned'],
      [x.top3 && /test-product\\nghien-cuu\\tiktok\\top3$/.test(x.top3), 'the top3 folder is returned'],
    ]],
    ['teardown → gate 1', { stage: 'teardown', slug: S, date: D }, {
      'Agent 02 · Teardown': { status: 'done', blockers: [], teardown: 'T', options_file: 'O', scraped_platform: 'tiktok', framework: 'F', recommended: 'option b', recommended_why: 'w', decisions_needed: [], options: ['A', 'B', 'C'].map((id) => ({ id, angle: 'a', hook: 'h', screen_hook: 's', beats: 'b', cta: 'c', score: '8' })) },
    }, (x) => [
      [x.next_step === 'pick option', 'next_step is pick option'],
      [/gate 1/.test(x.gate) && x.auto_pick_after_min === 30, 'gate 1 with the 30-min auto-pick'],
      [x.options.length === 3 && x.recommended === 'B', 'three options and the recommended pick'],
      [x.approvals_needed.length === 1 && /recommended: B/.test(x.approvals_needed[0]), 'the pick is in approvals_needed'],
      [/^Gate 1/.test(x.notify), 'a gate 1 notify line'],
      [x.attention.length === 0, 'no attention for a clean teardown'],
    ]],
    ['script → gate 2', { stage: 'script', slug: S, date: D, choice: 'B' }, {
      'Agent 03 · Script': { status: 'done', blockers: [], script: 'S', production_bible: 'B', length_s: 30, link: 'https://s.shopee.vn/abc', approvals_needed: [], decisions_needed: [], quote: { full: { credits: 40, what: 'f' }, cheaper: { credits: 18, what: 'c' }, free: { credits: 0, what: 'z' }, balance: 120, retakes: 6 } },
    }, (x) => [
      [x.next_step === 'approve credits' && /gate 2/.test(x.gate), 'gate 2: approve credits'],
      [x.quote.full.credits === 40 && x.quote.cheaper.credits === 18 && x.quote.free.credits === 0, 'the quote: full, cheaper, free'],
      [/full 40, cheaper 18, or free \(0\)/.test(x.approvals_needed[0]), 'the quote is in approvals_needed'],
      [/^Gate 2/.test(x.notify), 'a gate 2 notify line'],
      [!x.attention.some((a) => /\[LINK\]/.test(a)), 'no [LINK] warning when the owner sent a link'],
      [x.quote.ugc_preset === null && !x.approvals_needed.some((a) => /UGC/.test(a)), 'no UGC-preset approval when none was quoted'],
    ]],
    ['script with a UGC-preset quote', { stage: 'script', slug: S, date: D, choice: 'B' }, {
      'Agent 03 · Script': { status: 'done', blockers: [], script: 'S', production_bible: 'B', length_s: 30, link: 'https://s.shopee.vn/abc', approvals_needed: [], decisions_needed: [], quote: { full: { credits: 0, what: 'f' }, cheaper: { credits: 0, what: 'c' }, free: { credits: 0, what: 'z' }, balance: 120, ugc_preset: { preset: 'UGC Unboxing', credits: 25, makes: 'a 20 s unboxing ad' } } },
    }, (x) => [
      [x.quote.ugc_preset && x.quote.ugc_preset.preset === 'UGC Unboxing' && x.quote.ugc_preset.credits === 25, 'quote.ugc_preset is returned'],
      [x.approvals_needed.some((a) => /Optional UGC-preset trial: UGC Unboxing, 25 credits, makes a 20 s unboxing ad\. To make it, run master with ugcPreset: true/.test(a)), 'the UGC preset is in approvals_needed'],
      [x.next_step === 'approve credits', 'a UGC-preset quote keeps gate 2 even when the full plan is free'],
      [/UGC preset 25/.test(x.notify) && /ugcPreset: true/.test(x.next), 'notify and next name the UGC preset'],
    ]],
    ['script, UGC preset not suitable', { stage: 'script', slug: S, date: D, choice: 'B' }, {
      'Agent 03 · Script': { status: 'done', blockers: [], script: 'S', production_bible: 'B', length_s: 30, link: 'L', approvals_needed: [], decisions_needed: [], quote: { full: { credits: 9, what: 'f' }, cheaper: { credits: 4, what: 'c' }, free: { credits: 0, what: 'z' }, balance: 120, ugc_preset: { preset: 'not suitable', credits: 0, makes: '' } } },
    }, (x) => [
      [x.quote.ugc_preset === null && !x.approvals_needed.some((a) => /UGC/.test(a)), '"not suitable" is no approval'],
    ]],
    ['master with ugcPreset', { stage: 'master', slug: S, date: D, approvedCredits: 40, ugcPreset: true }, {
      'Agent 03 · Master': { status: 'done', blockers: [], rough_cut: 'R\\rough-cut.mp4', edit_package: 'E', length_s: 30, credits_spent: 38, ugc_preset_ad: 'U\\ugc-preset\\ad.mp4', decisions_needed: [] },
    }, (x) => [
      [x.ugc_preset === true && x.ugc_preset_ad === 'U\\ugc-preset\\ad.mp4', 'ugc_preset and ugc_preset_ad are returned'],
      [x.approvals_needed.length === 3 && /UGC-preset ad U\\ugc-preset\\ad\.mp4/.test(x.approvals_needed[2]), 'watch the UGC-preset ad at gate 3'],
    ]],
    ['master with ugcPreset, no ad back', { stage: 'master', slug: S, date: D, approvedCredits: 40, ugcPreset: true }, {
      'Agent 03 · Master': { status: 'done', blockers: [], rough_cut: 'R', edit_package: 'E', length_s: 30, credits_spent: 30, decisions_needed: [] },
    }, (x) => [
      [x.ugc_preset_ad === null && x.attention.some((a) => /no UGC-preset ad came back/.test(a)), 'a missing UGC-preset ad is flagged'],
    ]],
    ['script, free and no link', { stage: 'script', slug: S, date: D, choice: 'A' }, {
      'Agent 03 · Script': { status: 'done', blockers: [], script: 'S', production_bible: 'B', length_s: 30, link: '[LINK]', approvals_needed: [], decisions_needed: [], quote: { full: { credits: 0, what: 'f' }, cheaper: { credits: 0, what: 'c' }, free: { credits: 0, what: 'z' }, balance: 120 }, music: { new_track: 'T', new_cost: '0 (in the ElevenLabs plan)', library_file: 'none' } },
    }, (x) => [
      [x.next_step === 'master (free, nothing to approve)' && x.approvals_needed.length === 0, 'free: straight to master'],
      [x.attention.some((a) => /\[LINK\]/.test(a)), 'the [LINK] warning'],
    ]],
    ['master → gate 3', { stage: 'master', slug: S, date: D, approvedCredits: 20 }, {
      'Agent 03 · Master': { status: 'done', blockers: [], rough_cut: 'X\\rough-cut.mp4', edit_package: 'X\\edit-package.md', length_s: 31, credits_spent: 17, balance_after: 103, music: 'track · licence', decisions_needed: [] },
    }, (x) => [
      [x.next_step === 'approve rough cut + platforms' && /gate 3/.test(x.gate), 'gate 3: rough cut + platforms'],
      [x.rough_cut === 'X\\rough-cut.mp4' && x.credits_spent === 17 && x.credits_cap === 20, 'the rough cut path, credits spent and the cap'],
      [x.ugc_preset === false && x.ugc_preset_ad === null, 'no UGC-preset ad without ugcPreset'],
      [x.approvals_needed.length === 2 && /rough-cut\.mp4/.test(x.approvals_needed[0]) && /platforms/.test(x.approvals_needed[1]), 'approve the rough cut and pick platforms'],
      [/^Gate 3/.test(x.notify), 'a gate 3 notify line'],
      [x.attention.length === 0, 'no attention within the cap'],
    ]],
    ['master over the cap', { stage: 'master', slug: S, date: D, approvedCredits: 20 }, {
      'Agent 03 · Master': { status: 'done', blockers: [], rough_cut: 'R', edit_package: 'E', length_s: 40, credits_spent: 26, decisions_needed: [] },
    }, (x) => [
      [x.attention.some((a) => /Over the cap: 26 credits spent, 20 approved/.test(a)), 'over the cap is flagged'],
      [x.attention.some((a) => /40 s, outside 25-35 s/.test(a)), 'a rough cut outside 25-35 s is flagged'],
    ]],
    ['master needs more credits', { stage: 'master', slug: S, date: D, approvedCredits: 5 }, {
      'Agent 03 · Master': { status: 'needs_approval', blockers: [], rough_cut: '', edit_package: '', length_s: 0, credits_spent: 4, pending_quote: 'clip S04: 6 credits', decisions_needed: [] },
    }, (x) => [
      [x.next_step === 'approve more credits', 'next_step is approve more credits'],
      [x.approvals_needed.some((a) => /clip S04: 6 credits/.test(a)) && /clip S04/.test(x.notify), 'the pending quote is in approvals_needed and notify'],
    ]],
    ['edit → delivered', { stage: 'edit', slug: S, date: D, platforms: ['facebook'] }, {}, (x) => [
      [x.next_step === 'done' && x.results[0].next_step === 'done', 'next_step is done'],
      [x.results[0].results_folder && Array.isArray(x.results[0].files), 'the results folder and files per platform'],
      [/^Delivered Facebook/.test(x.notify), 'a delivery notify line'],
      [x.results[0].qa && x.results[0].qa.pass === true, 'the QA verdict per platform'],
    ]],
    ['edit, QA leaves items open', { stage: 'edit', slug: S, date: D, platforms: ['threads'] }, {
      'Video QA Threads': { pass: false, summary: 'q', issues: [{ severity: 'fix', where: 'threads.mp4 0:04', problem: 'chip clipped', fix: 'move it' }] },
      'Agent 04 · QA fixes Threads': { status: 'done', blockers: [], renders: [], caption: '', music: '', decisions_needed: ['re-voice line 3'] },
    }, (x) => [
      [x.next_step === 'owner decides' && x.results[0].next_step === 'owner decides', 'next_step is owner decides'],
      [x.approvals_needed.some((a) => /Threads: re-voice line 3/.test(a)), 'the open item is in approvals_needed'],
      [/Needs you: Threads/.test(x.notify), 'a needs-you notify line'],
    ]],
    ['edit, unscraped platform', { stage: 'edit', slug: S, date: D, platforms: ['facebook'] }, {
      'Agent 04 · Reach check Facebook': { status: 'done', scraped: false, file: 'F', hashtags: ['#a'], times: ['20:00'] },
    }, (x) => [
      [x.results[0].reach && x.results[0].reach.scraped === false, 'the reach check result per platform'],
      [x.attention.some((a) => /Facebook: Not scraped: .*unverified/.test(a)), 'unscraped hashtags and times are flagged as unverified'],
    ]],
  ]
  for (const [name, args, canned, checks] of GATES) {
    runs++
    const r = await runCase(args, 'clean', { respond: (l) => (l in canned ? canned[l] : undefined) })
    if (r.error) {
      fail(`${name}: crashed: ${r.error.message}`)
      continue
    }
    conductorFields(name, r.result)
    const list = checks(r.result)
    for (const [ok, what] of list) if (!ok) fail(`${name}: ${what}`)
    console.log(`${name.padEnd(48)} ${list.filter(([ok]) => ok).length}/${list.length} · next_step: ${r.result.next_step}`)
  }

  // ---------- 15. prompts: the rules every task carries, and the stage specifics ----------
  section('prompts')
  const RULE_MARKS = [
    ['always rule 1', /Always 1 \(owner rule, voice\): every spoken script .* humanizer .* then loi-noi-viet .* long inputs .* never line by line/],
    ['always rule 2', /Always 2 \(owner rule, music\): every video has audible background music .* carve at 0\.45, the bed 10-12 dB under the voice, lifts in the hook, the pauses and the end; then the stem check/],
    ['House rules', /House rules: the House rules in your manual/],
    ['link rule', /Link rule: use only the affiliate link the owner sent .* word for word\. .*never build a partner or affiliate code\. Until the owner sends one, write \[LINK\]\./],
    ['nothing is posted', /Nothing is posted: never publish/],
  ]
  const isReview = (c) => !c.agentType || c.agentType === `${NS}kiem-duyet` // the reviews run on the room's checker
  const team = all.filter((c) => !isReview(c))
  let ruleGaps = 0
  for (const c of team) {
    for (const [what, re] of RULE_MARKS) {
      if (!re.test(c.prompt)) {
        ruleGaps++
        fail(`${c.label}: the task prompt lacks the ${what}`)
      }
    }
  }
  console.log(`${'team task prompts carry the 5 rules'.padEnd(48)} ${team.length} prompts, ${ruleGaps} gap(s)`)
  const stagePrompt = async (args, lbl, mode = 'clean', hooks = {}) => ((await runCase(args, mode, hooks)).calls.find((c) => c.label === lbl) || { prompt: '' }).prompt
  const SPECIFICS = [
    ['research scrape', await stagePrompt(RA, 'Agent 01 · Research TikTok'), [/Scrape TikTok only/, /ScrapeCreators is approved by default/, /scrapecreators-api/, /outlier-post-finder/, /transcript-intelligence/, /Skip comment-mining, competitor-profiling, trend-discovery/, /top 3 TikTok posts \(IDs TT1-TT3\)/, /yt-dlp, then ffmpeg -vf fps=2 over 0-3 s/, /top3\\<ID>\\/]],
    ['teardown', await stagePrompt({ stage: 'teardown', slug: S }, 'Agent 02 · Teardown'), [/test-product\\nghien-cuu\\facebook\\competitor-sheet\.md/, /test-product\\nghien-cuu\\threads\\competitor-sheet\.md/, /Hook \(the first 3 s: fear, curiosity or a striking image/, /Problem, Solution & Benefit \(how the features are woven in\) and CTA \(offer or ask\)/, /ONE framework\/template/, /hook scorecard/, /options A, B and C/, /recommended pick by the owner's rule/, /nghien-cuu\\references\\video-ad-analysis\.md/, /ugc-ad-structure\.md/, /hook-writing.* \(for the options only\)/, /Don't use copywriting-frameworks, creative-strategy-engine, ad-creative or content-angle-ranker/, /test-product\\noi-dung\\teardown\.md/, /options\.md/]],
    ['script', await stagePrompt({ stage: 'script', slug: S, choice: 'B' }, 'Agent 03 · Script'), [/option B/, /single source for every voice line, the base caption and every on-screen text/, /Generate nothing in this run/, /get_cost: true/, /three plans with totals: full .*, cheaper, and free/, /9:16, 25-35 s, all text inside TikTok's safe zone, no platform chips/, /Don't use tiktok-script-writer/, /ugc-factory/, /video-spec-sheet/, /compliance-checker/, /kiem-tra-noi-dung\.py/, /test-product\\kich-ban\\script\.md/]],
    ['master', await stagePrompt({ stage: 'master', slug: S, approvedCredits: 20 }, 'Agent 03 · Master'), [/up to 20 Higgsfield credits at gate 2: a hard cap/, /needs_approval/, /long inputs \(loi-noi-viet section C/, /rough-cut\.mp4: 9:16, 25-35 s, all text inside TikTok's safe zone, no platform chips/, /edit-package\.md/, /update script\.md first/]],
    ['master, free only', await stagePrompt({ stage: 'master', slug: S, approvedCredits: 0 }, 'Agent 03 · Master'), [/0 credits: free only, so make no paid calls/]],
    ['reach check tiktok', await stagePrompt({ stage: 'edit', slug: S, platforms: ['tiktok'] }, 'Agent 04 · Reach check TikTok'), [/test-product\\nghien-cuu\\tiktok\\competitor-sheet\.md exists/, /nghien-cuu\\references\\trend-tiktok\.md/, /nghien-cuu\\references\\viral\\tiktok\.md/, /UNVERIFIED: not scraped for this product/, /verified \(scraped\)/, /This is a quick step/]],
    ['reach check facebook', await stagePrompt({ stage: 'edit', slug: S, platforms: ['facebook'] }, 'Agent 04 · Reach check Facebook'), [/Facebook has no trend skill/, /nghien-cuu\\references\\viral\\facebook\.md/]],
    ['teardown reads the Ad Library', await stagePrompt({ stage: 'teardown', slug: S }, 'Agent 02 · Teardown'), [/If .*test-product\\nghien-cuu\\meta-ad-library\.md exists .* read it too: some of the top 3 may be ads/, /no independent review follows this step/]],
    ['script: UGC preset quote', await stagePrompt({ stage: 'script', slug: S, choice: 'A' }, 'Agent 03 · Script'), [/Higgsfield UGC preset \(optional trial, owner 2026-10-25\): if this video is a UGC-style ad/, /Marketing Studio \/ Ads Studio quote tools, read-only/, /quote\.ugc_preset: the preset name, its credits, and what it makes/, /Otherwise leave quote\.ugc_preset out/, /Never generate it in this run/]],
    ['master, ugcPreset on', await stagePrompt({ stage: 'master', slug: S, approvedCredits: 30, ugcPreset: true }, 'Agent 03 · Master'), [/also make the finished ad from the Higgsfield preset priced in the script stage/, /counts against the same cap/, /ugc-preset/, /ugc_preset_ad is the full path/]],
    ['master, ugcPreset off', await stagePrompt({ stage: 'master', slug: S, approvedCredits: 30 }, 'Agent 03 · Master'), [/Don't make the UGC-preset ad: the owner didn't approve it/]],
    ['video QA instagram', await stagePrompt({ stage: 'edit', slug: S, platforms: ['instagram'] }, 'Video QA Instagram'), [/The automatic QA bash ".*qa-tu-dong\.sh" instagram test-product exits 0/, /the music stem check bash ".*kiem-tra-nhac\.sh" .* \(the bed under speech 8-14 dB under the voice, lifts in the pauses; exit 1 = FAIL\)/, /loudness and true peak/, /Don't redo by hand what it reports OK/, /Its frame grid \(the GRID line\), read/, /carve 0\.45/, /instagram-khong-nhac\.mp4 has the voice and SFX but no music/, /instagram-bia\.jpg works as the cover/, /spelled exactly as in .*script\.md/, /caption\.md never changes, adds or drops a word of script\.md/, /Don't edit, generate or render anything/]],
  ]
  for (const [name, pr, needs] of SPECIFICS) {
    runs++
    const miss = needs.filter((re) => !re.test(pr))
    miss.forEach((re) => fail(`${name}: the prompt lacks ${re}`))
    console.log(`${name.padEnd(48)} ${needs.length - miss.length}/${needs.length}`)
  }
  for (const [name, pr] of [['video QA facebook', await stagePrompt({ stage: 'edit', slug: S, platforms: ['facebook'] }, 'Video QA Facebook')]]) {
    runs++
    if (/khong-nhac|instagram-bia/.test(pr)) fail(`${name}: asks for a no-music file or a cover that Facebook doesn't get`)
  }

  // Each review's "- " bullets must also be in its writer's self-check (the shared constants), so the two never drift.
  const WRITERS = [
    [/^Script review$/, /^Agent 03 · Script$/, { stage: 'script', slug: S, choice: 'A' }, {}],
    [/^Video QA /, /^Agent 04 · (Edit|Cut) /, { stage: 'edit', slug: S, platforms: ['instagram', 'tiktok', 'facebook', 'threads'] }, {}],
  ]
  for (const [reviewRe, writerRe, args, hooks] of WRITERS) {
    const r = await runCase(args, 'clean', hooks)
    for (const rv of r.calls.filter((c) => reviewRe.test(c.label))) {
      runs++
      const block = (rv.prompt.match(/Check:\n((?:- .*\n?)+)/) || [])[1] || ''
      const lines = block.split('\n').filter((l) => l.startsWith('- '))
      if (!lines.length) fail(`${rv.label}: no "Check:" bullets found`)
      const pf = rv.label.match(/ (Facebook|Instagram|TikTok|Threads)$/)
      const writers = r.calls.filter((c) => writerRe.test(c.label) && (!pf || c.label.endsWith(pf[0]) || /Product facts/.test(c.label)))
      for (const line of lines) if (!writers.some((w) => w.prompt.includes(`\n${line}`))) fail(`${rv.label}: this check is missing from the writer's self-check: ${line.slice(0, 90)}`)
      console.log(`${`${rv.label} ↔ writer self-check`.padEnd(48)} ${lines.length} bullet(s)`)
    }
  }

  // ---------- 16. exactly two review rounds in the whole flow ----------
  section('review rounds')
  {
    runs++
    const flow = [
      { stage: 'research', slug: S, platform: 'tiktok' },
      { stage: 'research', slug: S, platform: 'facebook' },
      { stage: 'teardown', slug: S },
      { stage: 'script', slug: S, choice: 'A' },
      { stage: 'master', slug: S, approvedCredits: 10 },
      { stage: 'edit', slug: S, platforms: ['tiktok'] },
    ]
    const reviews = []
    for (const a of flow) for (const c of (await runCase(a, 'issues')).calls) if ((!c.agentType || c.agentType === `${NS}kiem-duyet`) && !/^(File|Readiness|Balance) check$/.test(c.label)) reviews.push(c.label)
    if (reviews.join(',') !== 'Script review,Video QA TikTok') fail(`review rounds: ${reviews.join(', ')}; the owner allows the combined script review and the final QA only`)
    console.log(`${'research → teardown → script → master → edit'.padEnd(48)} ${reviews.join(' + ')}`)
  }

  // ---------- 17. check stage: the agent files (LF, front matter, one per agent type the flow calls) ----------
  section('check stage: agent files')
  // Every agent type any stage can call: research on all four (facts missing), then the other stages with fixes, all four edits.
  const sweep = []
  for (const p of ['facebook', 'instagram', 'tiktok', 'threads']) sweep.push(...(await runCase({ stage: 'research', slug: S, platform: p }, 'issues', { respond: (l) => (l === 'File check' ? { product_facts: false } : undefined) })).calls)
  for (const a of [{ stage: 'teardown', slug: S }, { stage: 'script', slug: S, choice: 'A' }, { stage: 'master', slug: S, approvedCredits: 5, ugcPreset: true }, { stage: 'edit', slug: S, platforms: ['tiktok', 'facebook', 'instagram', 'threads'] }]) sweep.push(...(await runCase(a, 'issues')).calls)
  // Variants too: the hook stages call the same room agents.
  sweep.push(...(await runCase({ stage: 'variants', slug: S, platform: 'tiktok', count: 1 }, 'issues')).calls)
  sweep.push(...(await runCase({ stage: 'edit', slug: S, platforms: ['tiktok'] }, 'clean')).calls) // the delivery runs only when QA passes
  if (sweep.some((c) => c.agentType && !c.agentType.startsWith(NS))) fail(`agent types: every type must be a plugin agent (${NS}<name>)`)
  const usedTypes = [...new Set(sweep.map((c) => c.agentType).filter(Boolean).map(bare))].sort()
  // The room (SPEC section 3), minus nothing: every agent but the conductor has a step in the Gọn flow.
  const NEEDED = ['nghien-cuu', 'noi-dung', 'bien-kich', 'san-xuat-hinh', 'dung', 'kiem-duyet', 'dang-bai']
  {
    runs++
    if (!sameSet(usedTypes, NEEDED)) fail(`agent types: the script calls ${usedTypes.join(', ')}; the owner's list is ${NEEDED.join(', ')}`)
    if (usedTypes.some((t) => /^(content-|video-director-|research-|edit-video-|affiliate-)/.test(t))) fail('agent types: the script still calls an old studio agent (research-*, affiliate-*, edit-video-*, content-*, video-director-*)')
    const cp = (await runCase({ stage: 'check', slug: S, date: D }, 'clean')).calls[0].prompt
    for (const [re, what] of [
      [/phong-studio\\agents\\\*\.md, whether it starts with "---" and a line feed \(LF\) and contains no carriage return \(CR, \\r\) anywhere/, 'the LF and front-matter check on every agent file'],
      [/kiem-tra-nhac\.sh/, 'the stem checker'],
      [/Report only, fix nothing/, 'report only'],
      [/no longer the studio's research-\*, affiliate-\* and edit-video-\* files/, 'the note on the old agent files'],
    ]) if (!re.test(cp)) fail(`check prompt: lacks ${what}`)
    for (const t of NEEDED) if (!cp.includes(`${t}.md`)) fail(`check prompt: doesn't name ${t}.md`)
    console.log(`${'agent types the script calls'.padEnd(48)} ${usedTypes.length}: all named in the check prompt`)
  }
  for (const [name, files, want] of [
    ['all agent files fine', NEEDED.map((t) => ({ file: `${t}.md`, exists: true, starts_with_frontmatter: true, lf_only: true })), { ready: true, flags: 0 }],
    ['one used file is CRLF', NEEDED.map((t) => ({ file: `${t}.md`, exists: true, starts_with_frontmatter: t !== 'nghien-cuu', lf_only: t !== 'nghien-cuu' })), { ready: false, flags: 1, re: /nghien-cuu\.md: doesn't start with "---" \+ LF and has CR \(CRLF\) line endings \(the flow calls it\)/ }],
    ['one used file missing', NEEDED.filter((t) => t !== 'dang-bai').map((t) => ({ file: `${t}.md`, exists: true, starts_with_frontmatter: true, lf_only: true })), { ready: false, flags: 1, re: /Agent file missing: agents\/dang-bai\.md in the plugin \(the flow calls phong-studio:dang-bai\)/ }],
    ['an old unused file is CRLF', [...NEEDED.map((t) => ({ file: `${t}.md`, exists: true, starts_with_frontmatter: true, lf_only: true })), { file: 'content-tiktok.md', exists: true, starts_with_frontmatter: false, lf_only: false }], { ready: true, flags: 1, re: /content-tiktok\.md: .*\(the flow doesn't call it\)/ }],
  ]) {
    runs++
    const r = await runCase({ stage: 'check', date: D }, 'clean', { respond: () => ({ ready: true, checks: [{ item: 'tools', ok: true, detail: 'ok' }], agent_files: files, products: [] }) })
    const x = r.result
    const flags = x.attention.filter((a) => /^Agent file/.test(a))
    if (x.ready !== want.ready) fail(`check, ${name}: ready is ${x.ready}`)
    if (flags.length !== want.flags || (want.re && !want.re.test(flags.join(' | ')))) fail(`check, ${name}: attention is ${JSON.stringify(flags)}`)
    if (!Array.isArray(x.agent_files) || !Array.isArray(x.agent_types)) fail(`check, ${name}: agent_files or agent_types missing from the result`)
    console.log(`${`check, ${name}`.padEnd(48)} ready: ${x.ready} · ${flags.length} flag(s)`)
  }

  // ---------- 18. the real agent files the script calls: present, LF only, front matter first ----------
  section('agent files on disk')
  {
    const dir = join(dirname(file), '..', '..', 'agents') // scripts/pipeline -> the plugin root
    let ok = 0
    for (const t of usedTypes) {
      runs++
      const f = join(dir, `${t}.md`)
      if (!existsSync(f)) {
        fail(`agent file missing: ${f}`)
        continue
      }
      const text = readFileSync(f, 'utf8')
      if (text.includes('\r')) fail(`agent file has CR (CRLF) line endings: ${f}`)
      else if (!text.startsWith('---\n')) fail(`agent file doesn't start with "---" + LF: ${f}`)
      else if (!new RegExp(`^name: ${t}$`, 'm').test(text)) fail(`agent file's name isn't "${t}": ${f}`)
      else ok++
    }
    console.log(`${'agents/<name>.md for every type used'.padEnd(48)} ${ok}/${usedTypes.length} present, LF, front matter`)
  }

  // ---------- 18b. phong-studio port: workspace paths only, and POSIX folders ----------
  section('phong-studio port: workspace and plugin paths')
  {
    // No prompt of any stage names a studio folder or a fixed user folder.
    runs++
    const OLD = /0[1-4]-(research|content|video-director|edit-video)|[\\/]output[\\/]test-product|[A-Z]:[\\/]Users[\\/]|\.claude[\\/](skills|agents)|chung[\\/]output|moi-truong\.txt(?<!\.phong\\moi-truong\.txt)/
    const bad = []
    for (const [name, args] of CASES) for (const c of (await runCase(args, 'issues')).calls) if (OLD.test(c.prompt)) bad.push(`${name} · ${c.label}: ${(c.prompt.match(new RegExp(`.{0,40}(${OLD.source}).{0,20}`)) || [''])[0]}`)
    if (bad.length) fail(`studio paths left in prompts:\n      ${bad.slice(0, 5).join('\n      ')}`)
    console.log(`${'no studio folder in any prompt'.padEnd(48)} ${bad.length ? `${bad.length} prompt(s) with an old path` : 'ok'}`)
    // A POSIX workspace and plugin: forward slashes throughout, the same layout.
    runs++
    const px = await runCase({ stage: 'edit', slug: S, date: D, platforms: ['tiktok', 'threads'], home: '/home/u/phong', plugin: '/opt/phong-studio' }, 'clean')
    const pp = px.calls.map((c) => c.prompt).join('\n')
    const okPosix = !px.error && pp.includes('/home/u/phong/san-pham/test-product/dung/tiktok/hf') && pp.includes('/opt/phong-studio/scripts/edit/qa-tu-dong.sh') &&
      pp.includes('/home/u/phong/results/creative-tracker/tiktok.csv') && !/\/home\/u\/phong\\|\/opt\/phong-studio\\|\}\\/.test(pp)
    if (!okPosix) fail('POSIX folders: the edit prompts mix in backslashes or miss the workspace layout')
    console.log(`${'POSIX home + plugin: forward slashes'.padEnd(48)} ${okPosix ? 'ok' : 'MISMATCH'}`)
  }

  // ---------- 19. owner 25/10: owner posts, the category cache, music per product, the balance check, built once, automatic QA ----------
  section('owner 25/10: posts, category, music, balance, built once, automatic QA')
  {
    const promptOf = async (args, lbl, hooks = {}) => ((await runCase(args, 'clean', hooks)).calls.find((c) => c.label === lbl) || { prompt: '' }).prompt
    const T1 = 'https://www.tiktok.com/@shop/video/111'
    const F = ['https://www.facebook.com/reel/1', 'https://fb.watch/abc/', 'https://www.facebook.com/ads/library/?id=99']
    const CASES26 = []
    // Owner posts: one TikTok post fills TT1, research finds the other two.
    {
      const r = await runCase({ stage: 'research', slug: S, date: D, platform: 'tiktok', posts: [T1] }, 'clean')
      const pr = (r.calls.find((c) => c.label === 'Agent 01 · Research TikTok') || { prompt: '' }).prompt
      CASES26.push(
        ['1 owner post: named, in TT1', pr.includes(T1) && /It is TT1: no search and no ranking for it/.test(pr)],
        ['1 owner post: find the other 2', /Find the other 2 of the top 3 TikTok posts \(IDs TT2-TT3\)/.test(pr)],
        ['1 owner post: "the owner\'s pick" in the self-check', /the owner's 1 post\(s\) first in the owner's order, then the others ranked by proven reach/.test(pr)],
        ['1 owner post: returned', r.result && r.result.owner_posts && r.result.owner_posts[0] === T1],
      )
    }
    // Three Facebook posts (an Ad Library link among them): no search, and the Meta pass is skipped.
    {
      const r = await runCase({ stage: 'research', slug: S, date: D, platform: 'facebook', posts: F }, 'clean', { respond: (l) => (l === 'Agent 01 · Research Facebook' ? { status: 'done', blockers: [], sheet: 'X', posts: [], gaps: [], meta_ad_library: '' } : undefined) })
      const pr = (r.calls.find((c) => c.label === 'Agent 01 · Research Facebook') || { prompt: '' }).prompt
      CASES26.push(
        ['3 owner posts: accepted (fb.watch, Ad Library link)', !r.result.error],
        ['3 owner posts: the Meta pass is skipped', /Meta Ad Library: skipped, because the owner sent all 3 posts/.test(pr) && !/Meta Ad Library first/.test(pr)],
        ['3 owner posts: no search', /The top 3 are the owner's 3 posts, FB1-FB3/.test(pr) && /Search for no other posts/.test(pr) && !/Find the /.test(pr)],
        ['3 owner posts: no write scope for meta-ad-library.md', !/plus .*meta-ad-library\.md and the raw folder/.test(pr)],
        ['3 owner posts: meta_ad_library says skipped', r.result.meta_ad_library === 'skipped: the owner sent the posts'],
      )
    }
    // No owner posts and no category: the prompts are as before.
    {
      const pr = await promptOf({ stage: 'research', slug: S, date: D, platform: 'tiktok' }, 'Agent 01 · Research TikTok')
      CASES26.push(['no posts, no niche: no owner-post or category lines', !/The owner sent/.test(pr) && !/_nganh-hang/.test(pr) && /top 3 TikTok posts \(IDs TT1-TT3\)/.test(pr)])
    }
    // The category cache in research, teardown and the reach checks.
    {
      const NI = { niche: 'do-an-dam-cho-be' }
      const rp = await promptOf({ stage: 'research', slug: S, date: D, platform: 'instagram', ...NI }, 'Agent 01 · Research Instagram')
      const tp = await promptOf({ stage: 'teardown', slug: S, date: D, ...NI }, 'Agent 02 · Teardown')
      const ep = await promptOf({ stage: 'edit', slug: S, date: D, platforms: ['threads'], ...NI }, 'Agent 04 · Reach check Threads')
      const tp0 = await promptOf({ stage: 'teardown', slug: S, date: D }, 'Agent 02 · Teardown')
      const ep0 = await promptOf({ stage: 'edit', slug: S, date: D, platforms: ['threads'] }, 'Agent 04 · Reach check Threads')
      const dir = '_nganh-hang\\do-an-dam-cho-be'
      CASES26.push(
        ['niche research: nganh.md, used posts, write scope', rp.includes(`${dir}\\nganh.md`) && /pick new ones/.test(rp) && rp.includes(`plus the category folder`)],
        ['niche research: Meta pass reused when fresh', rp.includes(`${dir}\\meta-ad-library.md`) && /at most 30 days before today/.test(rp)],
        ['niche teardown: update the fresh framework', tp.includes(`${dir}\\framework.md`) && /UPDATE that framework/.test(tp) && /plus .*framework\.md/.test(tp)],
        ['niche reach check: the cache replaces the lookups', ep.includes(`${dir}\\reach-threads.md`) && /make no lookups/.test(ep)],
        ['no niche: no category in teardown or reach check', !/_nganh-hang/.test(tp0) && !/_nganh-hang/.test(ep0)],
      )
      const r = await runCase({ stage: 'research', slug: S, date: D, platform: 'tiktok', ...NI }, 'clean')
      CASES26.push(['niche research: returned, and teardown is told the niche', r.result.niche === 'do-an-dam-cho-be' && /with niche "do-an-dam-cho-be"/.test(r.result.next)])
    }
    // Music per product: the script offers an old track only for the owner to hear; gate 2 waits for it.
    {
      const base = { status: 'done', blockers: [], script: 'S', production_bible: 'B', length_s: 30, link: 'L', approvals_needed: [], decisions_needed: [], quote: { full: { credits: 0, what: 'f' }, cheaper: { credits: 0, what: 'c' }, free: { credits: 0, what: 'z' }, balance: 120 } }
      const lib = await runCase({ stage: 'script', slug: S, date: D, choice: 'A' }, 'clean', { respond: (l) => (l === 'Agent 03 · Script' ? { ...base, music: { new_track: 'ElevenLabs, warm acoustic', new_cost: '0 (in the plan)', library_file: 'C:\\kho-nhac\\bon-o-buoi-toi\\bon-o-buoi-toi.wav', library_why: 'same calm mood', library_used_by: 'theo-doi-suc-khoe-be-v2' } } : l === 'Script review' ? { pass: true, summary: 'ok', issues: [] } : undefined) })
      const x = lib.result
      CASES26.push(
        ['library offer: gate 2 waits even when all is free', x.next_step === 'approve credits'],
        ['library offer: approvals name both tracks', x.approvals_needed.some((a) => /a new track for this product \(ElevenLabs, warm acoustic/.test(a) && /bon-o-buoi-toi\.wav/.test(a) && /used before by theo-doi-suc-khoe-be-v2/.test(a) && /music: "library"/.test(a))],
        ['library offer: send the file to listen, music new or library', /send C:\\kho-nhac\\bon-o-buoi-toi\\bon-o-buoi-toi\.wav to the owner to listen to/.test(x.next) && /music "new" or "library"/.test(x.next)],
        ['library offer: notify says listen first', /an old track is offered: listen first/.test(x.notify)],
        ['library offer: music is returned', x.music && x.music.library && x.music.library.file.endsWith('bon-o-buoi-toi.wav')],
      )
      const none = await runCase({ stage: 'script', slug: S, date: D, choice: 'A' }, 'clean', { respond: (l) => (l === 'Agent 03 · Script' ? { ...base, music: { new_track: '', new_cost: '' } } : l === 'Script review' ? { pass: true, summary: 'ok', issues: [] } : undefined) })
      CASES26.push(['no new track planned: flagged', none.result.attention.some((a) => /planned no new track/.test(a))])
      const paid = await runCase({ stage: 'script', slug: S, date: D, choice: 'A' }, 'clean', { respond: (l) => (l === 'Agent 03 · Script' ? { ...base, music: { new_track: 'T', new_cost: 'about 2,000 ElevenLabs credits' } } : l === 'Script review' ? { pass: true, summary: 'ok', issues: [] } : undefined) })
      CASES26.push(['a new track that costs: gate 2 waits', paid.result.next_step === 'approve credits'])
      const sp = await promptOf({ stage: 'script', slug: S, date: D, choice: 'A' }, 'Agent 03 · Script')
      CASES26.push(
        ['script prompt: a new track per product, da-dung.csv, the library offer', /every product gets its own track/.test(sp) && sp.includes('kho-nhac\\da-dung.csv') && /never plan a library track without offering it/.test(sp)],
        ['script prompt: the caption as a fenced block under "## Caption"', /fenced code block under a "## Caption" heading/.test(sp)],
      )
      const mNew = await promptOf({ stage: 'master', slug: S, date: D, approvedCredits: 20 }, 'Agent 03 · Master')
      const mLib = await promptOf({ stage: 'master', slug: S, date: D, approvedCredits: 20, music: 'library' }, 'Agent 03 · Master')
      CASES26.push(
        ['master music "new": make the new track, licence, da-dung.csv row', /make the NEW track planned for this product/.test(mNew) && /licence\.md/.test(mNew) && mNew.includes('da-dung.csv') && /plus the music library/.test(mNew)],
        ['master music "library": that track and no other', /Use that track and no other/.test(mLib) && !/make the NEW track/.test(mLib)],
      )
      const ed = await promptOf({ stage: 'edit', slug: S, date: D, platforms: ['tiktok'] }, 'Agent 04 · Edit TikTok')
      CASES26.push(['edit: never switch the track', /Never switch to another track/.test(ed) && !/or a fitting one from/.test(ed)])
    }
    // The balance check before the master.
    {
      const low = await runCase({ stage: 'master', slug: S, date: D, approvedCredits: 20 }, 'clean', { respond: (l) => (l === 'Balance check' ? { balance: 5, spent_so_far: 0 } : undefined) })
      const x = low.result
      CASES26.push(
        ['low balance: no master agent', !low.calls.some((c) => c.label === 'Agent 03 · Master')],
        ['low balance: approve credits, a blocker push', x.next_step === 'approve credits' && /^Blocker: Higgsfield balance 5 < 20/.test(x.notify) && x.approvals_needed.some((a) => /at most 5/.test(a))],
      )
      const resumed = await runCase({ stage: 'master', slug: S, date: D, approvedCredits: 20 }, 'clean', { respond: (l) => (l === 'Balance check' ? { balance: 5, spent_so_far: 18 } : undefined) })
      CASES26.push(['resumed master: what is already spent counts', resumed.calls.some((c) => c.label === 'Agent 03 · Master')])
      const dead = await runCase({ stage: 'master', slug: S, date: D, approvedCredits: 20 }, 'clean', { respond: (l) => (l === 'Balance check' ? null : undefined) })
      CASES26.push(['balance check dies: the master checks it itself', dead.calls.some((c) => c.label === 'Agent 03 · Master') && dead.result.attention.some((a) => /balance check failed/.test(a))])
      const free = await runCase({ stage: 'master', slug: S, date: D, approvedCredits: 0 }, 'clean')
      CASES26.push(['free master: no balance check', !free.calls.some((c) => c.label === 'Balance check')])
      const mp = await promptOf({ stage: 'master', slug: S, date: D, approvedCredits: 20 }, 'Agent 03 · Master')
      CASES26.push(['master prompt: balance_before and its own guard', /balance_before/.test(mp) && /another session may have spent the credits/.test(mp)])
    }
    // Built once: the master's HyperFrames project, continued by the first edit.
    {
      const mp = await promptOf({ stage: 'master', slug: S, date: D, approvedCredits: 20 }, 'Agent 03 · Master')
      const ed = await promptOf({ stage: 'edit', slug: S, date: D, platforms: ['tiktok', 'instagram'] }, 'Agent 04 · Edit TikTok')
      const hf = 'test-product\\kich-ban\\hf'
      CASES26.push(
        ['master: the rough cut is a HyperFrames project from template-ugc', mp.includes(hf) && /template-ugc/.test(mp) && /dung\\references\\hf-ugc\.md/.test(mp)],
        ['first edit: copies the master project, rebuilds only if it fails', ed.includes(hf) && /never change the master's files/.test(ed) && /Only if that project is missing or doesn't render/.test(ed)],
      )
    }
    // The automatic QA in the edit, the cut and the fixes.
    {
      const r = await runCase({ stage: 'edit', slug: S, date: D, platforms: ['tiktok', 'threads'] }, 'issues')
      const fx = (r.calls.find((c) => c.label === 'Agent 04 · QA fixes Threads') || { prompt: '' }).prompt
      const cut = (r.calls.find((c) => c.label === 'Agent 04 · Cut Threads') || { prompt: '' }).prompt
      CASES26.push(
        ['QA fixes: the automatic QA must exit 0', /qa-tu-dong\.sh" threads test-product: it must exit 0/.test(fx)],
        ['cut: runs the automatic QA', /qa-tu-dong\.sh" threads test-product/.test(cut)],
      )
    }
    for (const [what, ok] of CASES26) {
      runs++
      if (!ok) fail(`owner 25/10: ${what}`)
    }
    console.log(`${'posts, niche, music, balance, built once, auto QA'.padEnd(48)} ${CASES26.filter(([, ok]) => ok).length}/${CASES26.length}`)
  }

  // ---------- 20. owner 26/10/2026: hook variants ("biến thể") ----------
  section('hook variants')
  {
    const V20 = []
    const A2 = { stage: 'variants', slug: S, date: D, platform: 'tiktok', count: 2, label: 'test 3' }
    const r = await runCase(A2, 'clean')
    const pr = (lbl) => (r.calls.find((c) => c.label === lbl) || { prompt: '' }).prompt
    const x = r.result
    const vdir = 'test-product\\dung\\tiktok\\variants\\v1'
    V20.push(
      ['order: hooks, review, voice, then the cuts', r.calls[0].label === 'Agent 02 · Hooks' && r.calls[1].label === 'Hook review' && r.calls[2].label === 'Agent 03 · Hook voice'],
      ['hooks: variants.md, V1 and V2, the scorecard, humanizer + loi-noi-viet', /variants\.md/.test(pr('Agent 02 · Hooks')) && /V1, V2/.test(pr('Agent 02 · Hooks')) && /at least 18 of 24/.test(pr('Agent 02 · Hooks')) && /loi-noi-viet/.test(pr('Agent 02 · Hooks'))],
      ['hooks: no label line, same length as the current hook', /no ad or AI label line/.test(pr('Agent 02 · Hooks')) && /within 0\.5 s/.test(pr('Agent 02 · Hooks'))],
      ['review: no paid-tool call, compliance + language', /Make no Higgsfield, ElevenLabs or other paid-tool call/.test(pr('Hook review')) && /compliance-checker/.test(pr('Hook review'))],
      ['voice: the cap is 250 characters per hook, no Higgsfield', /up to 500 ElevenLabs characters/.test(pr('Agent 03 · Hook voice')) && /make no Higgsfield call/.test(pr('Agent 03 · Hook voice'))],
      ['voice: script.md gets "## Variants" and "### Caption V<n>" blocks', /"## Variants" section/.test(pr('Agent 03 · Hook voice')) && /"### Caption V<n>" heading/.test(pr('Agent 03 · Hook voice'))],
      ['voice: one long-input call, same settings as the master', /one long-input ElevenLabs v3 call/.test(pr('Agent 03 · Hook voice')) && /same settings as the master's voice/.test(pr('Agent 03 · Hook voice'))],
      ['cut: copies the delivered project into variants\\v1', pr('Agent 04 · Variant V1 TikTok').includes(`${vdir}\\hf`) && /never change the delivered files/.test(pr('Agent 04 · Variant V1 TikTok'))],
      ['cut: only the hook changes, the voice from voice\\variants\\v1.wav', /only the hook changes/.test(pr('Agent 04 · Variant V1 TikTok')) && pr('Agent 04 · Variant V1 TikTok').includes('voice\\variants\\v1.wav')],
      ['cut: the automatic QA with --variant V1 and the Caption V1 block', /qa-tu-dong\.sh" tiktok test-product --variant V1/.test(pr('Agent 04 · Variant V1 TikTok')) && /"Caption V1" block of script\.md/.test(pr('Agent 04 · Variant V1 TikTok'))],
      ['cut: its stems in its own folder', pr('Agent 04 · Variant V2 TikTok').includes('variants\\v2\\stems\\voice.wav')],
      ['QA: the variant check and its own folder', /hook variant V1 cut from the delivered TikTok edit/.test(pr('Variant QA V1 TikTok')) && /Variant V1: the hook/.test(pr('Variant QA V1 TikTok')) && pr('Variant QA V1 TikTok').includes(`${vdir}\\final`)],
      ['delivery: the folder "tt test 3 V1 (<stamp>)", hook_id V1', /tt test 3 V1 \(<stamp>\)/.test(pr('Agent 04 · Delivery TikTok V1')) && /hook_id \(V1, the hook variant\)/.test(pr('Agent 04 · Delivery TikTok V1'))],
      ['the main edit prompts are unchanged (no variant folder)', !/variants\\v/.test((r.calls.find((c) => c.label === 'Agent 02 · Hooks') || { prompt: '' }).prompt.replace(/variants\.md/g, ''))],
      ['result: done, 2 results, hooks, notify', x.next_step === 'done' && x.results.length === 2 && x.results.every((y) => y.next_step === 'done' && y.variant) && /Delivered 2 TikTok hook variant\(s\): V1, V2/.test(x.notify)],
    )
    // The voice needs more characters: ask, and cut nothing.
    const na = await runCase(A2, 'clean', { respond: (l) => (l === 'Agent 03 · Hook voice' ? { status: 'needs_approval', blockers: [], voice_files: [], characters: 0, pending_quote: '620 characters', decisions_needed: [] } : undefined) })
    V20.push(['voice over the cap: approve voice, no cut', na.result.next_step === 'approve voice' && /620 characters/.test(na.result.notify) && !na.calls.some((c) => /Variant V/.test(c.label))])
    // Blocked hooks stop before the review.
    const bl = await runCase(A2, 'clean', { respond: (l) => (l === 'Agent 02 · Hooks' ? { status: 'blocked', blockers: ['no teardown'], file: '', hooks: [] } : undefined) })
    V20.push(['blocked hooks: stop, a blocker push', bl.result.blocked_at === 'hooks' && /Blocker/.test(bl.result.notify) && bl.calls.length === 1])
    // One variant's cut fails: the other is still delivered.
    const one = await runCase(A2, 'clean', { respond: (l) => (l === 'Agent 04 · Variant V2 TikTok' ? null : undefined) })
    V20.push(['one cut fails: the other is delivered', one.result.results[0].next_step === 'done' && one.result.results[1].next_step === 'retry' && /Delivered 1 TikTok hook variant/.test(one.result.notify)])
    for (const [what, ok] of V20) {
      runs++
      if (!ok) fail(`variants: ${what}`)
    }
    console.log(`${'hook variants'.padEnd(48)} ${V20.filter(([, ok]) => ok).length}/${V20.length}`)
  }

  for (const t of metaPhases) if (!usedPhases.has(t)) warnings.add(`meta.phases has "${t}", but no stage uses it`)
}

console.log('')
for (const w of warnings) console.log(`warning: ${w}`)
if (failures.length) {
  console.log(`FAILED: ${failures.length} problem(s) in ${runs} runs (file: ${file}).`)
  for (const f of failures) console.log(`  - ${f}`)
  process.exitCode = 1
} else {
  console.log(`All checks passed (${runs} runs, file: ${file}).`)
}
