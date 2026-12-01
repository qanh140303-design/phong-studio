---
description: Nhận một sản phẩm để làm video Gọn (UGC sản phẩm, Higgsfield) — /video <link sản phẩm> [tiktok|facebook|instagram|threads…]
argument-hint: <link sản phẩm> [nền tảng…]
---
New Gọn (product UGC) request from the owner: `$ARGUMENTS`

1. Invoke the Skill tool with skill `phong-studio:phong` and args `video $ARGUMENTS`, then follow the conductor's intake for `/video` exactly (queue, board, gates, notifications).
2. If there is no product link in the request, ask the owner for it in one short Vietnamese sentence and stop.
3. The board tool is `python "${CLAUDE_PLUGIN_ROOT}/scripts/board.py"` (run it from the workspace, or pass `--home <workspace>`). After the intake, show `board.py render` output to the owner in a code block.
