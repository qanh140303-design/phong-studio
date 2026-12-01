---
description: Làm video KOL với một nhân vật — /kol <nhân vật> <link…> [aff] [tiktok|facebook] [nhãn]
argument-hint: <nhân vật> <link…> [aff] [tiktok|facebook] [nhãn]
---
New KOL request from the owner: `$ARGUMENTS`

1. Invoke the Skill tool with skill `phong-studio:phong` and args `kol $ARGUMENTS`, then follow the conductor's intake for `/kol` exactly (it hands the procedure to the `kol-run` skill and puts the jobs on the board).
2. If the character name or the links are missing, ask the owner for them in one short Vietnamese sentence and stop.
3. The board tool is `python "${CLAUDE_PLUGIN_ROOT}/scripts/board.py"` (run it from the workspace, or pass `--home <workspace>`). After the intake, show `board.py render` output to the owner in a code block.
