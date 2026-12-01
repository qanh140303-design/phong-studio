# phong-studio: build of the portable agent-room plugin

This folder builds a Claude Code plugin + marketplace that turns the studio video team into a room of agents (board, ETA, idle agents, gates), installable on any PC. The full design is `SPEC.md`; follow it. Owner talks Vietnamese; owner-facing docs (README.md) are Vietnamese, code and agent/skill files English unless they quote Vietnamese rules.

- Source project `<studio>` is read-only here: copy from it, never edit it.
- The memo skill library `<memo>\skills\` is read-only: vendor copies with their licences.
- No hard-coded `<this PC user folder>` paths and no key values anywhere in this repo.
- Don't install packages or run winget/pip installs; setup scripts are written and checked in dry-run/check mode only.
- Skills for this build: skill-creator, writing-skills, test-driven-development, dispatching-parallel-agents (linked in `.claude/skills/`).
