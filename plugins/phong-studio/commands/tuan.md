---
description: Lên lịch đăng cả tuần (mặc định 7 ngày × 3 bài), duyệt một lần, phòng làm dần và lên lịch đăng — /tuan [2026-W50]
argument-hint: "[tuần, ví dụ 2026-W50]"
---
Weekly schedule request from the owner: `$ARGUMENTS`

1. Invoke the Skill tool with skill `phong-studio:phong` and args `tuan $ARGUMENTS`, then follow the conductor's weekly schedule exactly (`references/lich-tuan.md`: intake, prep, drafting, one approval, the due check, the nightly Cổng 4, scheduling).
2. With no week given, plan next week. If that week already has a plan (`.phong/lich/<YYYY-Www>.json`), show it (`lich_tuan.py render`) and ask whether to change it or start again.
3. The tools are `python "${CLAUDE_PLUGIN_ROOT}/scripts/lich_tuan.py"` and `python "${CLAUDE_PLUGIN_ROOT}/scripts/board.py"` (run them from the workspace, or pass `--home <workspace>`).
