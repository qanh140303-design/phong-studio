# Phòng studio: spec for the portable agent-room plugin (2026-12-02)

Owner decisions (02/12/2026): posting is allowed (Buffer account comes later); concurrency and the split of work are the librarian's call; reuse what past studio runs actually used; the agents must install on another PC quickly and stay as complete as today's KOL workflow.

Source project: `<studio>` (read-only for this build). Backup of its code, character data and memory notes: `~/.claude/skill-backups/2026-12-02/studio-code-and-characters.tgz`, `studio-memory-notes.tgz`. Inventory of studio: see "Source facts" at the end.

## 1. Shape
A git repo that is both a Claude Code plugin marketplace and the plugin:
```
phong-studio/
  .claude-plugin/marketplace.json          marketplace "phong-studio", one plugin
  plugins/phong-studio/
    .claude-plugin/plugin.json             name phong-studio, version 0.1.0
    agents/                                the room (section 3)
    skills/                                one skill per agent + conductor + shared (section 4)
    commands/                              /phong, /video, /kol, /phong-setup
    hooks/hooks.json                       SessionStart: env check + board summary (fast, no network)
    scripts/                               ported studio scripts, path-agnostic (section 5)
    templates/                             template-ugc HyperFrames project, workspace skeleton
    setup/                                 setup.ps1 (Windows), setup.sh, requirements.txt, check_env.py
    tests/                                 ported pipeline tests + dry-run smoke tests
  README.md                                Vietnamese: install on a new PC in under 15 minutes
```
Install on any PC: `/plugin marketplace add qanh140303-design/phong-studio`, `/plugin install phong-studio@phong-studio`, open Claude Code in the workspace folder, run `/phong-setup`.

**Code vs data.** The plugin holds code and know-how only. The workspace (any folder; default the folder Claude Code is opened in, overridable with `PHONG_HOME`) holds data: `kol/<nv>/`, `san-pham/<slug>/`, `results/`, `kho-nhac/`, `_nganh-hang/`, `.phong/`. Character bibles and the music library go in a separate private data repo (`phong-studio-data`, essentials only, no outputs); keys never go in any repo.

**Paths.** Scripts find the plugin with `CLAUDE_PLUGIN_ROOT` (fallback: their own location) and the workspace with `PHONG_HOME` (fallback: cwd). No `<this PC user folder>` anywhere. Machine settings live in `<workspace>/.phong/config.json` (key file locations, ffmpeg path, phone-page artifact URL, board artifact URL, buffer_connected, chrome_profile_note).

## 2. Flows (both kept complete)
- **KOL** (most refined, run most often): the `kol-run` procedure unchanged in substance: character bible, facts, kich-ban.json with the trang_thai state table, batch start images + soat_khung, Flow clips via flow-worker with soat_clip and one remake within the cap, Scribe check, post-production chain (tho, dung_food, dong_ho, nhanh), final gate (Scribe, kiem_lien_mach, giam_khao when GK=1, tong_hop_sua), caption + tips, delivery.
- **Gọn** (product UGC with Higgsfield): research, teardown, script, master, edit per platform, variants; per GON-SPEC.
- **New: Posting** after both flows (section 6). **Later: Ads** handoff to the meta-ads project.

Unified gates, same names in both flows:
1. **Cổng 1 · Chọn hướng**: Gọn option A/B/C (auto-pick after 30 min unless "để tôi chọn"); KOL lines + frames of the batch.
2. **Cổng 2 · Duyệt chi phí**: credits (Higgsfield or Flow cap), music, UGC-preset trial.
3. **Cổng 3 · Xem bản dựng**: Gọn rough cut + platforms; KOL retakes/remakes with their credits.
4. **Cổng 4 · Duyệt đăng**: the finished videos, captions and the posting schedule.

## 3. The room (agents)
The conductor is the main session running skill `phong` (it is not a subagent). Each agent is one file in `agents/`, frontmatter `name`, `description`, `tools`, and a body that names its skill and its folders. LF line endings.

| Agent | Does | Capacity |
|---|---|---|
| `nghien-cuu` | product facts from the maker's page, packshot cut-outs, top-3 competitor posts (ScrapeCreators, Meta Ad Library pass), reach/trend checks per platform | 2 |
| `noi-dung` | teardown, framework, hook scorecard, options A/B/C, hook variants, base caption | 1 |
| `bien-kich` | script.md (Gọn) or kich-ban.json with trang_thai (KOL); humanizer then loi-noi-viet; voice plan (ElevenLabs long inputs) | 1 |
| `kiem-duyet` | independent checker: combined script review (House rules, claims, native Vietnamese), clip and frame checks, final video judge, one fix list (A free / B credits) | 1 |
| `san-xuat-hinh` | character bible, start images, Flow clips (Chrome worker), Higgsfield API assets, product photos | 1 (one Chrome automation at a time, ever) |
| `dung` | post-production and edit per platform (HyperFrames), music carve and stem check, captions, loudness, delivery to results/ | 4 lanes, one per platform |
| `dang-bai` | posting pack per platform, Cổng 4, Buffer scheduling when connected, creative tracker row, phone page | 1 |

Maker and checker are separate agents on purpose: `kiem-duyet` never fixes what it judges; the maker fixes from its one list.

**Concurrency.** At most 2 products in flight. An agent takes the next queued job when it is idle. The usual bottleneck is `san-xuat-hinh` (Flow), so the conductor keeps the second product in research, script or edit while the first holds Flow.

## 4. Skills
One skill per agent, named like the agent, with detail in `references/` so it loads only when needed. Plus:
- `phong` (conductor): intake (`/video <link> [platform…]`, `/kol <nv> <links…>`), queue, board updates, ETA, gates, notifications, resume after limits.
- `kol` (KOL procedures: bible, batch mode, fast mode, rules that stay), `flow-browser` (Flow UI know-how + flow-worker, built from the memory notes), `quy-tac-nha` (House rules shared by all agents), `loi-noi-viet`.
- Vendored library skills, each with its licence: humanizer, the HyperFrames family used (hyperframes, hyperframes-core, hyperframes-animation, hyperframes-creative, hyperframes-cli, hyperframes-audio incl. scripts/carve.mjs, hyperframes-keyframes, hyperframes-registry, media-use, captions-overlay, embedded-captions, motion-doctrine, cut-the-curve, seam-craft), lipsync-qa, lipsync-prompt-rules, virality, talking-head-analyzer. Library: `<memo>\skills\` (licences and repos in `memo/thu-vien.md`).

Old studio skill → new home:
- `nghien-cuu`: scrapecreators-api, outlier-post-finder, transcript-intelligence, ad-library-teardown, video-ad-analysis, trend-instagram, trend-threads, trend-tiktok, 01-research CLAUDE.md + platform manuals, meta-ads-nhanh.py.
- `noi-dung`: creative-mechanics, hook-tactics, hook-voice-patterns, hook-writing, ugc-factory/frameworks/ugc-ad-structure.md, 02-content/<platform>/CLAUDE.md caption rules, social (only the parts the manuals cite), carousel-copy-vn (for the image pipeline).
- `bien-kich`: ugc-factory (style sub-skills), video, video-spec-sheet, trang_thai rules, lipsync-prompt-rules.
- `kiem-duyet`: compliance-checker, qa/*.py procedures, lipsync-qa, kiem-tra-noi-dung.py, de-xuat-qa-video.md.
- `san-xuat-hinh`: flow-worker, higgsfield-product-photoshoot, ugc-factory presets, talking-head-analyzer, Higgsfield API client rules.
- `dung`: hf-ugc, HAU-KY.md, hau-ky chain, 04-edit-video CLAUDE.md delivery layout, kiem-tra-nhac, qa-tu-dong, bo-cong-cu.
- `dang-bai`: caption + tips rules per platform, tracker, phone page, Buffer.
- Archived (not shipped; backed up): marketing-psychology, offers, viral-post-writer, visual-formats, social-instagram, viral-instagram-reels, social-threads, social-tiktok, viral-tiktok-content, product-truth-sheet, carousel-still, comment-mining, competitor-profiling, trend-discovery, competitor-social-research, creator-profile-teardown, customer-research, product-demand-research, review-audit, ad-creative, content-angle-ranker, copywriting, copywriting-frameworks, creative-strategy-engine, affitor-shared, copy-editing, product-marketing, graphify (dev tool with hooks on every call).

## 5. Scripts (port, keep behaviour)
From studio `workflow/`, `04-edit-video/scripts`, `04-edit-video/bo-cong-cu` (without node_modules), `01-research/scripts`: kol.py, lo.py, trang_thai.py, qa/*.py, hau-ky/*, flow-worker/*, video-pipeline.js, image-pipeline.js, kiem-tra-noi-dung.py, trang-dien-thoai.py, kiem-tra-nhac.sh, kiem-tra-video.sh, qa-tu-dong.sh, tach-nen-trang.py, render-both.sh, meta-ads-nhanh.py, giu-may-thuc.ps1, watchdog.sh.
- Remove every hard-coded path; read the workspace and `.phong/config.json`.
- De-Huyền / de-miến-gà: the face scorers take the character's portrait from `kol/<nv>/nhan-vat.json`; product states (`HOP_EN`, `HOP_VI`) and cutaway libraries move to `san-pham/<slug>/san-pham.json`; the miến gà values become the example file.
- Keys: `~/.elevenlabs-key`, `~/.higgsfield-key`, env `GEMINI_API_KEY`, `SCRAPECREATORS_API_KEY`. Never print values.
- New: `scripts/board.py` (state in `.phong/board.json`: jobs, agents, lanes, gates; commands start/finish/gate/status/render) and `scripts/eta.py` (history in `.phong/history.jsonl`; ETA = median of the last 5 runs of the same stage and mode × platforms; seed values until data exists).

## 6. Posting (`dang-bai`)
Always: one posting pack per platform in `results/<platform>/…` (video, caption, tips, suggested time), a creative-tracker row, the phone page. After Cổng 4: if the Buffer MCP is connected (`.phong/config.json` buffer_connected), create scheduled posts (or drafts) for the approved platforms; otherwise push "ready to post by hand". Never post without Cổng 4. No ad or AI label on the video or caption; the tips file reminds the owner.

**Weekly schedule (owner, 02/12/2026).** `/tuan`: the room drafts a week (default 7 × 3 posts; times and platform mix from `dang-bai` `references/nen-tang/lich-dang.md`), the owner approves it once (Cổng 1 + the week's credit budget as Cổng 2), then `scripts/lich_tuan.py` (`.phong/lich/<YYYY-Www>.json`) starts each slot when due (board jobs carry `due` + `slot`; earliest due first), and each evening at 20:00 Cổng 4 covers tomorrow's videos (`duyet_hang_ngay`, default true; false = schedule once the final check passes). Buffer schedules at the slot time; without it, a manual pack is pushed at the slot time. No label or permission gate: the owner switches on AI labels himself. Procedure: `skills/phong/references/lich-tuan.md`, `skills/dang-bai/references/lich-buffer.md`.

## 7. Board and phone
- Terminal: `/phong` prints the board (agents, status, job, progress, ETA, waiting gates) from `board.py render`.
- Phone: a claude.ai page per machine (created by `/phong-setup`, URL saved in config) with the same board; the conductor writes state with ArtifactData after each board change; the page's buttons write intake and gate answers, which the conductor reads on a 5-minute CronCreate check.

## 8. Setup on a new PC (`/phong-setup` + `setup/setup.ps1`)
winget: ffmpeg (full), node LTS, python 3.12, git, yt-dlp; pip: numpy, opencv-python-headless, Pillow, requests, curl_cffi, higgsfield_client (from its git repo), PyYAML; npx cache: hyperframes@0.8.177 and bo-cong-cu npm install; OpenCV models yunet/sface to `~/.cache/opencv-face/`; prompt for keys into the key files/env; create the workspace skeleton and `.phong/config.json`; list the manual steps (Chrome + Claude in Chrome extension signed in to Flow; claude.ai Higgsfield connector; ElevenLabs voices; optional Buffer). Windows notes: App Control blocks pip .exe tools, so use `python -m`; `MSYS_NO_PATHCONV=1` for Git Bash; curl `--ssl-no-revoke` for ElevenLabs.

## 9. Acceptance
1. `claude plugin validate` (or a local marketplace install) passes; agents and skills load.
2. Ported studio pipeline tests pass (352 runs) against the plugin's scripts.
3. Dry-run smoke tests for kol.py/lo.py steps that spend nothing pass with a sample character and the miến gà example product.
4. No `<this PC user folder>` and no key values in the repo (grep check).
5. A fresh folder + `/phong-setup` on this PC produces a working workspace without touching studio.

## Source facts (from the 02/12 inventory)
- KOL entry `/kol <nv> <links…> [aff] [tiktok|facebook] [label]` → `.claude/skills/kol-run/SKILL.md`; main tool `workflow/kol/kol.py` (steps prompt · flow · kiem · cat · dung · am · xuat · giao · nhanh); batch `lo.py`; reference run `kol/linh/test-lotte/`.
- Gọn: `.claude/skills/affiliate-run/SKILL.md` drives `workflow/video-pipeline.js` (Workflow tool), spec `workflow/GON-SPEC.md`, tests `workflow/test-video-pipeline.mjs`; 11 agents in `.claude/agents/`.
- Rules that stay (keep verbatim in `kol`): one clip speaks only its own scene; always an official-pack chip or cutaway; Flow won't extend past 15 s; speech checks use ElevenLabs Scribe (local Whisper blocked); Chrome only from a session started with Chrome; music level in the automation lane; story logic in every prompt (one body, one camera, name what must not be in frame); face drift → remake the start image (SFace floor 0.363); speed ×1.2; at most 2 unique cutaways, never back-to-back, never back to an earlier story state; judge once, one fix list, one fix pass; no ad/AI label; never two Chrome automations at once.
- Memory notes to fold into skills: `~/.claude/projects/<studio-project>/memory/` (44 notes; Flow browser access and download workaround are the critical two).
- `kol.py am` needs `hyperframes-audio/scripts/carve.mjs`. Agents cite `humanizer`/`caveman` by absolute path today.
- Stale: moi-truong.txt says no Pillow (Pillow is installed); 04-edit-video/CLAUDE.md still says HyperFrames copies live there; Gọn still uses the Higgsfield MCP though root CLAUDE.md (01/12) says API client; Artlist enabled in settings.local.json but not authorised in 04-edit-video/CLAUDE.md.
