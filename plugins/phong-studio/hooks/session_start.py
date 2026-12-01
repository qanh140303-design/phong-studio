#!/usr/bin/env python3
"""SessionStart hook: fast offline env check + board summary. Prints plain text (added to Claude's context).

Silent unless the workspace is a phong-studio workspace (has .phong/), so the plugin costs nothing in other
projects. Always exits 0: a hook problem must never block a session.
"""
import os
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PLUGIN_ROOT") or Path(__file__).resolve().parent.parent)


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    sys.path.insert(0, str(ROOT / "setup"))
    sys.path.insert(0, str(ROOT / "scripts"))
    import check_env  # noqa: E402

    given = os.environ.get("PHONG_HOME") or os.environ.get("CLAUDE_PROJECT_DIR") or None
    ws = check_env.workspace(given)
    if not (ws / ".phong").is_dir():
        return
    out = [check_env.hook_line(check_env.check(str(ws)))]
    try:
        import board  # noqa: E402
        if board.board_path(ws).exists():
            out.append(board.status_text(board.load(ws), ws, short=True))
            out.append("Xem bảng đầy đủ: /phong.")
    except Exception as e:  # board problems are reported, not raised
        out.append(f"Bảng phòng studio đọc lỗi: {e.__class__.__name__}.")
    try:  # weekly schedule: its crons died with the last session
        import lich_tuan  # noqa: E402
        line = lich_tuan.hook_line(ws)
        if line:
            out.append(line)
    except Exception as e:
        out.append(f"Lịch tuần đọc lỗi: {e.__class__.__name__}.")
    print("\n".join(out))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"phong-studio hook: {e.__class__.__name__}", file=sys.stderr)
    sys.exit(0)
