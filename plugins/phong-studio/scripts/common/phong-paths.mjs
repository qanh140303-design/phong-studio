// Shared paths and machine config for phong-studio Node scripts (same rules as phong_paths.py).
// Plugin root: env CLAUDE_PLUGIN_ROOT, else two folders up from this file. Workspace: env PHONG_HOME, else the nearest
// folder at or above the current directory that has .phong/, else the current directory. Config: <workspace>/.phong/config.json.
// Workflow scripts (scripts/pipeline/*.js) can't import modules: the conductor passes {home, plugin} in their args,
// built with workflowArgs() below or by hand from the same two values.
import { existsSync, readFileSync, statSync } from 'node:fs'
import { dirname, join, resolve, parse } from 'node:path'
import { fileURLToPath } from 'node:url'
import { homedir } from 'node:os'

const here = dirname(fileURLToPath(import.meta.url))
const isDir = (p) => { try { return statSync(p).isDirectory() } catch { return false } }

export function pluginRoot() {
  const p = (process.env.CLAUDE_PLUGIN_ROOT || '').trim()
  return p && isDir(p) ? resolve(p) : resolve(here, '..', '..')
}

export function workspace() {
  const p = (process.env.PHONG_HOME || '').trim()
  if (p) return resolve(p.replace(/^~(?=$|[\/])/, homedir()))
  let d = resolve(process.cwd())
  const root = parse(d).root
  for (;;) {
    if (isDir(join(d, '.phong'))) return d
    if (d === root) return resolve(process.cwd())
    d = dirname(d)
  }
}

export const ws = (...p) => join(workspace(), ...p)
export const plug = (...p) => join(pluginRoot(), ...p)

export function config() {
  const f = ws('.phong', 'config.json')
  if (!existsSync(f)) return {}
  try {
    return JSON.parse(readFileSync(f, 'utf8'))
  } catch {
    return {}
  }
}

// args for scripts/pipeline/video-pipeline.js and image-pipeline.js: {home, plugin, ...rest}
export const workflowArgs = (rest = {}) => ({ home: workspace(), plugin: pluginRoot(), ...rest })
