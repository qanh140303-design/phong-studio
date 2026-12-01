#!/usr/bin/env bash
# Shared paths for phong-studio bash scripts (same rules as phong_paths.py). Source it:
#   . "$(dirname "${BASH_SOURCE[0]}")/../common/phong-paths.sh"
# Sets PHONG_PLUGIN (plugin root), PHONG_HOME (workspace) and PHONG_SCRIPTS, exports PHONG_HOME and CLAUDE_PLUGIN_ROOT,
# and puts the ffmpeg folder from .phong/config.json first on PATH.
_pp_here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -n "${CLAUDE_PLUGIN_ROOT:-}" ] && [ -d "$CLAUDE_PLUGIN_ROOT" ]; then
  PHONG_PLUGIN="$(cd "$CLAUDE_PLUGIN_ROOT" && pwd)"
else
  PHONG_PLUGIN="$(cd "$_pp_here/../.." && pwd)"
fi
if [ -z "${PHONG_HOME:-}" ]; then
  _pp_d="$(pwd)"
  while [ ! -d "$_pp_d/.phong" ] && [ "$_pp_d" != "/" ] && [ "$_pp_d" != "$(dirname "$_pp_d")" ]; do _pp_d="$(dirname "$_pp_d")"; done
  if [ -d "$_pp_d/.phong" ]; then PHONG_HOME="$_pp_d"; else PHONG_HOME="$(pwd)"; fi
fi
PHONG_SCRIPTS="$PHONG_PLUGIN/scripts"
export PHONG_HOME CLAUDE_PLUGIN_ROOT="$PHONG_PLUGIN"
if [ -f "$PHONG_HOME/.phong/config.json" ]; then
  _pp_ff="$(python -X utf8 -I -c 'import json,os,sys;c=json.load(open(sys.argv[1],encoding="utf-8"));f=os.path.expanduser(c.get("ffmpeg") or "");print(f if os.path.isdir(f) else os.path.dirname(f))' "$PHONG_HOME/.phong/config.json" 2>/dev/null)"
  if [ -n "$_pp_ff" ]; then
    _pp_ff="$(cygpath -u "$_pp_ff" 2>/dev/null || echo "$_pp_ff")"
    PATH="$_pp_ff:$PATH"
  fi
fi
unset _pp_here _pp_d _pp_ff
