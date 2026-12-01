---
description: Kiểm tra và cài máy cho phòng studio, tạo workspace ở thư mục đang mở (chạy một lần trên mỗi máy)
argument-hint: "[thư mục workspace]"
disable-model-invocation: true
---
Set up this PC for phong-studio. Reply to the owner in plain Vietnamese. Never print, read aloud or ask for key values in chat.

Plugin folder: `${CLAUDE_PLUGIN_ROOT}`

1. **Workspace.** Use `$ARGUMENTS` if given, else `$PHONG_HOME` if set, else the folder Claude Code is open in. Tell the owner which folder it is. If it is the plugin repo, a drive root or the home folder itself, ask for another folder and stop.
2. **Check (installs nothing; creates only the workspace skeleton and `.phong/config.json` in that folder).**
   - Windows: `powershell -NoProfile -ExecutionPolicy Bypass -File "${CLAUDE_PLUGIN_ROOT}/setup/setup.ps1" -CheckOnly -Workspace "<workspace>"`
   - macOS/Linux: `bash "${CLAUDE_PLUGIN_ROOT}/setup/setup.sh" --check-only --workspace "<workspace>"`
3. **Report** what is there and what is missing, grouped: tools, Python packages, HyperFrames, face models, keys (present or not only), workspace.
4. **Install only after a clear yes.** List exactly what will be installed, ask once. On yes run the same script without `-CheckOnly` / `--check-only` and with `-SkipKeys` / `--skip-keys` (you cannot type into hidden prompts). Allow it 10 minutes. Then run the check again.
5. **Keys.** If a key is missing, tell the owner to open their own PowerShell and run
   `powershell -ExecutionPolicy Bypass -File "${CLAUDE_PLUGIN_ROOT}/setup/setup.ps1" -KeysOnly`
   (macOS/Linux: `bash "${CLAUDE_PLUGIN_ROOT}/setup/setup.sh" --keys-only`). Keys go to `~/.elevenlabs-key`, `~/.higgsfield-key` and the user variables `GEMINI_API_KEY`, `SCRAPECREATORS_API_KEY`; after setting variables, Claude Code must be restarted.
6. **Board.** `python "${CLAUDE_PLUGIN_ROOT}/scripts/board.py" --home "<workspace>" init`, then `... render`.
7. **Phone board page.** Follow "Making the page" in `${CLAUDE_PLUGIN_ROOT}/skills/phong/references/van-hanh.md`: one claude.ai page per machine with ArtifactData collection `bang` (document `hien-tai` = `board.py export` JSON) and collection `tra-loi` (owner answers written by the page). Push the first state with `python "${CLAUDE_PLUGIN_ROOT}/scripts/board.py" --home "<workspace>" export --artifact-doc`, save the page URL in `<workspace>/.phong/config.json` as `board_url`, and tell the owner to pin it on the phone. Skip this step if `board_url` is already set. (`phone_page_url` is the delivery page that `dang-bai` makes later, not this one.)
8. **Manual steps** (list them, with a checkbox each): Chrome + the Claude in Chrome extension, signed in to Google Flow in that Chrome profile (Chrome automation only from a session started with Chrome); claude.ai Higgsfield connector; ElevenLabs voices for the characters; optional Buffer MCP, then set `"buffer_connected": true`; clone the private data repo (`phong-studio-data`: character bibles, music library) into the workspace.
9. **Windows notes:** use `python -m pip` and `python -m yt_dlp` (App Control blocks pip-installed .exe files); in Git Bash put `MSYS_NO_PATHCONV=1` before commands with `/x` style arguments; curl to ElevenLabs needs `--ssl-no-revoke`.
10. End with the result of `python "${CLAUDE_PLUGIN_ROOT}/setup/check_env.py" --workspace "<workspace>"` and one line on what is still left.
