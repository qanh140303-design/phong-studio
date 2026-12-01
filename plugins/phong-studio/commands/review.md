---
description: Nhận một sản phẩm để làm video review không lộ mặt (tay, mở hộp, cận cảnh, đang dùng, giọng đọc tiếng Việt) — /review <link hoặc tên sản phẩm> [tiktok|facebook|instagram|threads…]
argument-hint: <link hoặc tên sản phẩm> [nền tảng…]
---
New faceless-review request from the owner: `$ARGUMENTS`

1. Invoke the Skill tool with skill `phong-studio:phong` and args `review $ARGUMENTS`, then follow the conductor's intake for `review` exactly (`references/review.md`: the resource checklist first, then the board).
2. If there is no product link or name in the request, ask the owner for it in one short Vietnamese sentence and stop.
3. The board tool is `python "${CLAUDE_PLUGIN_ROOT}/scripts/board.py"` (run it from the workspace, or pass `--home <workspace>`). After the intake, show `board.py render` output to the owner in a code block.
