# The phone page

One private claude.ai page per workspace shows every delivered results folder (video, caption, tips with copy buttons, download buttons), so the owner can watch and post from the phone. Builder: `${CLAUDE_PLUGIN_ROOT}/scripts/phone/trang-dien-thoai.py`; state in `.phong/trang-dien-thoai.json` (page URL and the asset map; the URL falls back to `phone_page_url` in `.phong/config.json`); page file `.phong/trang-dien-thoai.html`.

**First delivery on a machine:** when neither `.phong/trang-dien-thoai.json` nor `phone_page_url` has a URL, build the page once (step 4 below), publish `.phong/trang-dien-thoai.html` as a new private Artifact, and save its URL as `phone_page_url` in `.phong/config.json`; then upload the assets to it.

After each delivered folder (run in the workspace):
1. `MSYS_NO_PATHCONV=1 python -I -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/phone/trang-dien-thoai.py --missing` lists the files not uploaded yet, and makes a smaller viewing copy of any video over 20 MiB (in `.phong/_trang-tam/`).
2. Upload each listed file with the Artifact tool as an asset: `asset: true`, `url` = the page URL, `file_path` = the listed path.
3. Record each returned URL: `MSYS_NO_PATHCONV=1 python -I -X utf8 …/trang-dien-thoai.py --add "<path from --missing>=<returned url>"` (one `--add` per file). `MSYS_NO_PATHCONV=1` matters in Git Bash: it would otherwise rewrite a value that starts with `/` (such as `/_blob/<id>`) into a Windows path, which once broke every video on the page.
4. Rebuild: `python -I -X utf8 …/trang-dien-thoai.py`.
5. Read the live page once with the Artifact tool first (other sessions edit it too), then republish `.phong/trang-dien-thoai.html` to the same URL, leaving out `capabilities` so the page keeps its own.
6. PushNotification with the page link and the folder, e.g. "Xong TikTok: tt <label> (25-10-2026 14h30). Xem trên trang điện thoại: <link>." One push when several platforms finish together.

Pick distinct videos by their label, not just the newest N: two takes of the same video once pushed another video off the page. A superseded delivery's assets are removed together with its folder and tracker row, only at the owner's request.

Phone copies sent with SendUserFile must stay under 30 MiB: re-encode at about 9 Mbps (`crf` 21 also worked).
