# Workspace layout and script map (phong-studio)

The plugin holds code; the **workspace** holds data. Every script finds both the same way:

| What | How it is found |
|---|---|
| Plugin root | env `CLAUDE_PLUGIN_ROOT`, else the script's own location (`scripts/common/` → two folders up) |
| Workspace | env `PHONG_HOME`, else the nearest folder at or above the current directory that has `.phong/`, else the current directory |
| Machine settings | `<workspace>/.phong/config.json` (every key optional, defaults below) |

Helpers: `scripts/common/phong_paths.py` (Python), `scripts/common/phong-paths.mjs` (Node), `scripts/common/phong-paths.sh` (bash, sourced).
Workflow scripts (`scripts/pipeline/*.js`) cannot read the environment: the conductor passes `home` (workspace, absolute) and `plugin` (plugin root) in their args.
In examples below, `$S` = `<plugin>/scripts`, `$T` = `<plugin>/templates`. Run scripts with the workspace as the current folder (or set `PHONG_HOME`).

## Workspace

```
<workspace>/
  .phong/
    config.json                 machine settings (below)
    board.json, history.jsonl   board and ETA state (scripts/board.py, scripts/eta.py)
    lich/<YYYY-Www>.json        the weekly schedule of one ISO week (scripts/lich_tuan.py); lich/<W>-brief.md its decisions,
                                lich/<W>-de-xuat.json noi-dung's draft, lich/buffer-ghi-chu.md what dang-bai learned about Buffer
    moi-truong.txt              machine facts written by /phong-setup; agents read it instead of re-diagnosing
    trang-dien-thoai.json/.html phone page state and page (scripts/phone/trang-dien-thoai.py); _trang-tam/ = small viewing copies
  kol/<nv>/                     one AI character
    nhan-vat.json               the character bible (fields below)
    ho-so/                      chan-dung.png, mat-360/A1..A9.png, nha/R1..R8.png (+R1b…), do-dung/O1..O3.png
    sfx-them/                   extra action sounds for hau-ky/dung_food.py ("sfx_them" in kich-ban.json)
    dong-y/                     consent records for the character (skills kol / quy-tac-nha)
    <sp>/ngan-hang.json         idea bank of this character for product <sp> (skill kol)
    <run>/                      one KOL video run (RUN): kich-ban.json, flow-prompts.md, anh-prompts.md, khung/, flow/clips/,
                                qa/, cat/, hf-<platform>/, stems/<platform>/, out/, caption-<platform>.txt, tips-<platform>.txt
    lo/<batch>.json             a KOL batch for lo.py (+ <batch>-anh.txt / -clip.txt worker jobs and their .log)
  san-pham/<slug>/              one product (both flows)
    brief.md                    the owner's brief (Gọn; was 01-research/input/<slug>.md)
    san-pham.json               KOL product data: story states, references, check lines, cutaway library (fields below)
    tai-nguyen/                 mode review: the owner's own videos and photos; anh-san/ listing photos; _ai/ generated gap
                                shots (<shot>-<flow|higgsfield>-v<N>.mp4); _contact/ contact sheets
    tai-nguyen.json             mode review: inventory, tags, the match against kich-ban/shot-list.json, asks and answers
                                (written only by scripts/tai_nguyen.py)
    qa/                         product-level checks (skill kiem-duyet)
    ref/                        official product photos (san-pham-sheet.jpg, per-state photos, the main pack shot)
    kho-xen/                    real cutaways: flow/clips/that-*.mp4, ref-that/*.jpg, sfx/*.mp3
    nghien-cuu/                 shared research (was 01-research/chung/output/<slug>/): product-facts.md, photos/, data/, raw/,
                                meta-ad-library.md, meta-ads/
    nghien-cuu/<platform>/      one platform's research (was 01-research/<platform>/output/<slug>/): competitor-sheet.md, top3/<ID>/, data/
    noi-dung/                   teardown.md, options.md, variants.md (was 02-content/chung/output/<slug>/); image posts: <run>/slides.md
    kich-ban/                   script.md, production-bible.md, moodboard/vibe.md, rough-cut.mp4, edit-package.md, hf/, voice/
                                (was 03-video-director/chung/output/<slug>/); image posts: san-pham/ cutouts, anh-nen-*/ plates
    dung/<platform>/            the platform edit (was 04-edit-video/<platform>/output/<slug>/): hf/, final/, stems/, caption.md,
                                edit-log.md, reach-check.md, variants/v<n>/ (same files per hook variant)
  san-pham/_cua-hang/           shop context shared by every product (skills noi-dung, dang-bai); "_" = not a product
  results/<platform>/<fb|ig|tt|th> <label> (<DD-MM-YYYY HHhMM>)/   the posting packs (unchanged)
  results/creative-tracker/<platform>.csv                          one row per delivered video (was 01-research/<platform>/output/creative-tracker.csv)
  kho-nhac/<track>/ + kho-nhac/da-dung.csv                          music library and which product used which track
  giong-doc.md                  the approved ElevenLabs voices and their pace (was 03-video-director/giong-doc.md)
  _nganh-hang/<niche>/          category cache, 30 days (nganh.md, meta-ad-library.md, framework.md, reach-<platform>.md)
```
Folders whose names start with `_` are not products or runs (`_vi-du*` = the examples in `templates/workspace/`, `_cua-hang` = the shop); the Gọn readiness check skips them.
The viral notes the reach check falls back on ship with the plugin: `skills/nghien-cuu/references/viral/<platform>.md`.

## .phong/config.json

| Key | Default | Used by |
|---|---|---|
| `keys.elevenlabs_file` | `~/.elevenlabs-key` | kol.py (Scribe, TTS, speech-to-speech), hau-ky/tho.py |
| `keys.higgsfield_file` | `~/.higgsfield-key` | Higgsfield API client |
| `ffmpeg` | empty (on PATH) | folder or exe put first on PATH by every helper |
| `downloads_dir` | `~/Downloads` | Flow jobs (kol.py flow, flow-worker `{DOWNLOADS}`) |
| `opencv_models` | `~/.cache/opencv-face` | yunet.onnx + sface.onnx for the face checks |
| `bo_cong_cu` | `$T/bo-cong-cu` | font-face.css, hyperframes-core for carve.mjs |
| `carve` | `<plugin>/skills/hyperframes-audio/scripts/carve.mjs` | kol.py dung |
| `font_dong_ho` | system monospace (Consolas bold on Windows) | hau-ky/dong_ho.py |
| `phone_page_url`, `board_url`, `buffer_connected`, `chrome_profile_note` | empty / false | phone page, board, posting |
| `lich_khung_gio`, `bai_moi_ngay` | `["12:00","19:30","21:15"]`, 3 | lich_tuan.py tao: default posting times and posts per day |
| `lich_han_gio`, `lich_gio_cong4` | `18:00`, `20:00` | a slot's video is due the evening before at this time; the nightly Cổng 4 batch |
| `duyet_hang_ngay` | true | true: Cổng 4 each evening for tomorrow; false: schedule once the final check passes |
| `lich_url` | empty | the week page (templates/phone-board/lich-tuan.html) |
| `nen_tang_mac_dinh` | `["tiktok","facebook","instagram","threads"]` | platforms of a new week; add `"youtube"` to switch YouTube Shorts on (board.py lets its jobs borrow a free dung lane) |
| `nhac_tai_nguyen_sau_gio`, `nhac_tai_nguyen_toi_da`, `gio_yen_lang` | 12, 2, `"22-7"` | Cổng 0 reminders (`tai_nguyen.py nhac`) |
| `gia_credit` | empty (Flow 24/clip, Higgsfield 1.5 + 1.7/s, 1 retake) | Cổng 0 credit estimates (`tai_nguyen.py`) |
| `review_giong`, `review_ty_le_toi_thieu` | `"ai"`, 0.5 | mode review: the voice (approved AI voice, or `"tu-thu"`: he records it); below this share of his own footage, `khop` warns and the room offers filming more or Gọn |

Keys: `phong_paths.key(name)` reads `elevenlabs`/`higgsfield` from their key file, `gemini` from env `GEMINI_API_KEY`, `scrapecreators` from env `SCRAPECREATORS_API_KEY` (env `ELEVENLABS_API_KEY` / `HIGGSFIELD_API_KEY` also work). Values are never printed; a missing key raises an error naming where it looked.

## Data files the scripts read

**`kol/<nv>/nhan-vat.json`** (example: `templates/workspace/kol/_vi-du/nhan-vat.json`): `ten`, `chan_dung` (the reference portrait every face scorer uses), `mo_ta_en`, `tuoi_en`, `nguoi_en`, `anchor_en`, `mat_en`, `tay_en` (hands-only sentence), `giong_en`, `giong_sua.elevenlabs_voice_id`, optional `giong_that` (speech-to-speech), `flow` {`nhan_vat`, `model_video`, `ti_le`, `giay_moi_clip`}, `trang_phuc_en`, `phong_en` {R1…}, `phong_dem` (rooms whose picture is a night shot), `am_nen_en` {room: room tone}, `ho_so`.

**`san-pham/<slug>/san-pham.json`** (example: `templates/workspace/san-pham/_vi-du-mien-ga/san-pham.json`, the studio's miến gà values):
`san_pham_en` (product lock sentence), `vat_pham_en`, `trang_thai` {`thu_tu`, `en`, `vi`} (was HOP_EN/HOP_VI in trang_thai.py), `ref` {`sheet`, `theo_trang_thai`} (was SP_REF/SP_CHIN in lo.py), `kiem_en` (product check lines for lo.py, soat_khung.py, giam_khao.py), `kho_xen` {`thu_muc`, `broll_mac_dinh`, `cat`, `delogo`, `grade`} (the word-anchored cutaways that were hard-coded in dung_food.py; rule format in its docstring; `delogo` forces the Flow-mark method on cutaway clips: a `xoa_wm.py` method name `auto|unblend|inpaint|delogo|tat`, or an ffmpeg filter string for the old in-graph filter at 720×1280), `bam_gio` (stopwatch anchors for dong_ho.py).

**`kich-ban.json`** (a KOL run; example: `templates/workspace/kol/_vi-du/thu-mien-ga/`): as in the studio, plus `san_pham_slug` (the product folder). All paths inside are workspace-relative (`anh_chinh`, `nhac.file` → `kho-nhac/...`, `the[].anh`, `xen[].file`, `kho_xen`, `khung`). A batch file (`lo.json`) may set `san_pham_slug` for all its runs.

## Scripts (plugin)

| Path | Was (studio) | Notes |
|---|---|---|
| `common/phong_paths.py`, `phong-paths.mjs`, `phong-paths.sh` | new | paths, config, keys |
| `board.py`, `eta.py`, `lich_tuan.py` | new | the board (jobs may carry `due` + `slot`), ETA, the weekly schedule; state in `.phong/` |
| `kol/kol.py`, `kol/lo.py`, `kol/trang_thai.py` | `workflow/kol/` | lo.py `anh`/`clip` take `--dry-run` (job file only) |
| `kol/qa/{soat_khung,soat_clip,giam_khao,kiem_lien_mach,chon_khung,tong_hop_sua}.py` | `workflow/kol/qa/` | face scorers take `--nv` or find the run's character |
| `kol/qa/mat_nhan_vat.py` | `workflow/kol/qa/mat_huyen.py` | **renamed**; writes `qa/mat-nhan-vat.jpg` |
| `kol/hau-ky/{tho,dung_food,dong_ho,ghep_trend}.py`, `lam.sh`, `xong.sh` | `workflow/kol/hau-ky/` | tho, dung_food and ghep_trend clean each Flow clip with xoa_wm.py first (copies in `<run>/flow/sach/`) |
| `kol/hau-ky/xoa_wm.py`, `wm/`, `xoa_wm_lama.py` | new (02/12) | Flow watermark removal at native size: reverse alpha blend with the maps in `wm/`, fallback inpaint → old delogo; env `XOA_WM` forces a method. `xoa_wm_lama.py` runs only in the optional LaMa engine (`setup.ps1 -Lama` → `.phong/venv-lama/`) |
| `flow-worker/flow-worker.py`, `mau-job.txt` | `workflow/flow-worker/` | fills `{DOWNLOADS}` and `{FLOW_SKILL}` itself; runs `claude -p --chrome` in the workspace |
| `pipeline/video-pipeline.js` | `workflow/video-pipeline.js` | args `home` + `plugin` required |
| `pipeline/image-pipeline.js` | `workflow/image-pipeline.js` | arg `plugin` required; Deliver needs carousel scripts not shipped yet |
| `content/kiem-tra-noi-dung.py` | `workflow/` | voice pace from `<workspace>/giong-doc.md` |
| `edit/{kiem-tra-nhac,kiem-tra-video,qa-tu-dong,render-both}.sh`, `edit/tach-nen-trang.py` | `04-edit-video/scripts/`, `bo-cong-cu/render-both.sh` | qa-tu-dong reads `san-pham/<slug>/dung/<platform>/` |
| `research/meta-ads-nhanh.py` | `01-research/scripts/` | writes `san-pham/<slug>/nghien-cuu/` |
| `phone/trang-dien-thoai.py` | `workflow/` | state and page in `.phong/` |
| `tai_nguyen.py` | new (02/12/2026) | mode review: kiem, contact, tag, khop, yeu-cau, nhac, chon; stdlib, ffprobe/ffmpeg when found |
| `machine/giu-may-thuc.ps1`, `machine/watchdog.sh` | `workflow/` | |
| `$T/template-ugc/`, `$T/bo-cong-cu/` | `04-edit-video/` | bo-cong-cu without node_modules: `npm install` in `hyperframes-core/` (pins @hyperframes/core 0.8.177) |

## What the Gọn pipeline expects from the plugin (skills, agents)

`video-pipeline.js` calls the room's agents as `phong-studio:<name>` (constant `AGENT_NS`): nghien-cuu (facts, research, reach checks), noi-dung (teardown, hooks), bien-kich (script, script fixes, hook voice), san-xuat-hinh (master), dung (edit, cuts, QA fixes, variant cuts), kiem-duyet (script review, hook review, video QA), dang-bai (delivery). It cites these plugin paths:
- `skills/<agent>/SKILL.md` = the agent's operating manual (with its House rules and Done checklist); platform manuals: `skills/nghien-cuu/references/platform-<p>.md`, `skills/dung/references/platform-<p>.md`, and the caption rules `skills/noi-dung/references/captions-<p>.md`.
- `skills/<agent>/references/<old-skill>.md` for the studio skills folded in: nghien-cuu ← scrapecreators-api, outlier-post-finder, transcript-intelligence, ad-library-teardown, video-ad-analysis, trend-instagram, trend-threads, trend-tiktok; noi-dung ← creative-mechanics, hook-tactics, hook-voice-patterns, hook-writing, ugc-ad-structure (and `carousel/meta-ads.md` for the image pipeline); bien-kich ← video-spec-sheet and `ugc-factory/README.md`; kiem-duyet ← compliance-checker; dung ← hf-ugc.
- `skills/quy-tac-nha/SKILL.md` (House rules), `skills/humanizer/SKILL.md`, `skills/loi-noi-viet/SKILL.md`, `skills/flow-browser/SKILL.md`, `skills/hyperframes-audio/scripts/carve.mjs`; `agents/<name>.md` with `name: <name>`, LF only.
- If a skill file moves, change `SKILL_HOME`, `skill()`, `platformManual()` or `trendSkill()` at the top of `video-pipeline.js` (and the matching regexes in the test).

## Tests

- `node tests/test-video-pipeline.mjs` — 352 runs against `scripts/pipeline/video-pipeline.js` (fake agents; needs the seven `agents/*.md`).
- `python -X utf8 -m unittest discover -s tests -p "test_kol_dry_run.py"` — dry runs on a temp copy of `templates/workspace`: no network, no credits, no Chrome.
- `python -X utf8 -m unittest discover -s tests -p "test_tai_nguyen.py"` — mode review tool on tiny generated fixtures; the ffmpeg parts skip without ffmpeg.
- `python -X utf8 -m unittest discover -s tests -p "test_board.py"` and `-p "test_lich_tuan.py"` — the board (with deadlines) and the weekly schedule.
