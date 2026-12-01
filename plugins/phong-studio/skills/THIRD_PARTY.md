# Third-party skills and references

The plugin ships these third-party skills and reference files, each with its licence. They were copied on 2026-12-02 from the owner's skill library (`memo/skills/`, catalog `memo/thu-vien.md`) or from the studio's vendored copies. Nothing was installed from the network for this build, except the five candidates the owner approved on 02/12/2026 (`qc-skill`, `scripts/vendor/ffmpeg-check/`, and the extracts `scribe-v3.md`, `doc-tracker.md`, `buffer-graphql.md`): each was shallow-cloned at the commit below, re-read (network calls, installs, settings or hook writes, promotion) and copied; no installer or package manager was run. The House rules (`quy-tac-nha`) win wherever a vendored file disagrees.

## Whole skills (vendored folders)

| Skill(s) | Source | Commit | Licence (file) | Changes |
|---|---|---|---|---|
| `hyperframes`, `hyperframes-core`, `hyperframes-animation`, `hyperframes-creative`, `hyperframes-cli`, `hyperframes-audio` (incl. `scripts/carve.mjs`), `hyperframes-keyframes`, `hyperframes-registry`, `media-use`, `captions-overlay`, `embedded-captions`, `motion-doctrine`, `cut-the-curve`, `seam-craft` | HyperFrames by HeyGen, https://github.com/heygen-com/hyperframes | The studio's edit manual records commit `2927bf0` (19/10/2026) for the first install; the library copies may be newer, and the catalog records no commit for this family. The npm package `hyperframes` 0.8.174–0.8.216 declares Apache-2.0. | Apache-2.0 (`LICENSE` + `NOTICE` added in each folder; the library copies had no licence file) | None. `media-use` keeps its bundled SFX with `CREDITS.md`; `hyperframes-creative` keeps its bundled fonts with their OFL files; `embedded-captions/modes/standard/fonts/fonts.css` inlines Latin subsets of 24 Google Fonts families (Anton, Baloo 2, Inter …), whose licences are not listed in the copy. |
| `humanizer` | https://github.com/blader/humanizer (v3.1.0) | `225a6f3` | MIT, Siqi Chen (`LICENSE`) | `.git` left out. |
| `virality` | https://github.com/Ootto-AI/claude-virality-skill | `542ed54` | MIT, Ootto (`LICENSE`) | The closing "Made by Ootto" line was removed by the librarian. |
| `lipsync-qa` | Assembled by the owner's librarian (2026-11-10) from sync.so and HeyGen docs and fal's notes, with two unchanged scripts from https://github.com/fal-ai-community/skills | `ca79376` (fal scripts) | MIT, fal.ai (`LICENSE-fal.txt`) for the scripts | None since the library copy. |
| `lipsync-prompt-rules` | Excerpt of https://github.com/OSideMedia/higgsfield-ai-prompt-skill (`higgsfield-audio/SKILL.md`, `higgsfield-seedance/FAILURE-MODES.md`), shortened and reordered by the librarian | `e90ed07` | MIT, O-Side Media (`LICENSE-oside.txt`) | None since the library copy. |
| `talking-head-analyzer` | https://github.com/Pluviobyte/awesome-talking-head-skills (that folder only) | `d032228` | MIT, Pluviobyte (`LICENSE`) | Library note appended; `contact_sheet.sh` falls back to the Windows Arial font. |
| `qc-skill` | https://github.com/kajisho5/qc-skill (v1.4.5), installed 2026-12-02 after the owner's approval ("Cài luôn") | `df73a07` | MIT, kajisho5 (`LICENSE`) | Kept `SKILL.md`, `LICENSE`, `pyproject.toml` (the package reads its version from it), `src/qc_skill/` and `docs/` (checks, architecture, decisions, security). Left out the CI and release files (`.github/`, `scripts/`), tests, the contract generator, brand files, README (Sponsor button), CHANGELOG and roadmap. Code unchanged; an "In phong-studio" section was appended to `SKILL.md` (run as `python -m qc_skill.cli`, no pip launcher). House numbers: `kiem-duyet/references/qc-rules.json`; runner: `scripts/edit/qc_kiem.py`. |

## Vendored scripts (outside `skills/`)

| Where | Source | Commit | Licence (file) | Changes |
|---|---|---|---|---|
| `scripts/vendor/ffmpeg-check/` (`look.py`, `check.py`, `_platforms.py`, the shared `_common/` package they import) | https://github.com/kajisho5/ffmpeg-skill, installed 2026-12-02 (owner's approval) | `e710a9a` | MIT, kajisho5 (`LICENSE`) | Unchanged. Not copied: its `SKILL.md` (its description claims every video request), the maintainer's `.claude/settings.json`, the other scripts. Guide: `dung/references/soat-vung-an-toan.md`; the house safe zones win. |

## Reference files inside the room's own skills

| Where | Source | Commit | Licence file |
|---|---|---|---|
| `nghien-cuu/references/scrapecreators-api.md`, `outlier-post-finder.md`, `transcript-intelligence.md`, `ad-library-teardown.md` | https://github.com/ScrapeCreators/social-media-research-skills | `64ba7b4` | `nghien-cuu/LICENSE-scrapecreators.txt` (MIT) |
| `nghien-cuu/references/video-ad-analysis.md` | https://github.com/OpenClaudia/openclaudia-skills | `ad0d1e5` | `nghien-cuu/LICENSE-openclaudia.txt` (MIT) |
| `nghien-cuu/references/trend-tiktok.md`, `trend-instagram.md`, `trend-threads.md`; `bien-kich/references/video-spec-sheet.md` | https://github.com/Muvon/octomind-tap (cleaned by the studio) | not recorded | `LICENSE-octomind-tap.txt` (Apache-2.0) in each skill |
| `hook-viet/references/creative-mechanics.md`, `hook-tactics.md`, `hook-voice-patterns.md`, `hook-writing.md` (moved from noi-dung 02/12; stubs stay there) | https://github.com/motion-team/creative-strategy-skills | `8e467a3` | `hook-viet/LICENSE-motion-team.txt` (MIT) |
| `noi-dung/references/ugc-ad-structure.md`; `bien-kich/references/ugc-factory/` (README, frameworks, tasks, templates, 4 of 15 styles) | https://github.com/charlesdove977/UGC-Factory | `e5ac1b1` | `LICENSE-ugc-factory.txt` (MIT) in each skill |
| `noi-dung/references/social/carousel-frameworks.md`, `platform-limits.md`; `bien-kich/references/video.md`, `video/`; `dung/references/short-form-video-specs.md` | https://github.com/coreyhaines31/marketingskills | `365b412` | `LICENSE-marketingskills.txt` (MIT) in each skill |
| `kiem-duyet/references/compliance-checker.md`, `affitor/ftc-compliance.md` | https://github.com/Affitor/affiliate-skills | `f85e761` | `kiem-duyet/LICENSE-affitor.txt` (MIT) |
| `san-xuat-hinh/references/higgsfield-product-photoshoot.md`, `photoshoot/` | https://github.com/higgsfield-ai/skills (the studio's adapted copy) | `f83af0b` (library) | `san-xuat-hinh/LICENSE-higgsfield.txt` (MIT) |
| `dung/references/short-video-editing-coach.md` | https://github.com/msitarzewski/agency-agents | `652b269` | `dung/LICENSE-agency-agents.txt` (MIT) |
| `kiem-duyet/references/scribe-v3.md` (own words; `scripts/kol/kol.py` `stt()` gained the `PHONG_SCRIBE_MODEL` override and product keyterms) | https://github.com/elevenlabs/skills (`speech-to-text`) | `6be8ff2` | `kiem-duyet/LICENSE-elevenlabs.txt` (MIT) |
| `dang-bai/references/doc-tracker.md` (method only, own words; nothing calls the BlackTwist service) | https://github.com/blacktwist/social-media-skills (`content-pattern-analyzer-sms`, `performance-analyzer-sms`) | `4f85b07` | `dang-bai/LICENSE-blacktwist.txt` (MIT) |
| `dang-bai/references/buffer-graphql.md` (queries and pitfalls adapted; its `allowed-tools` not taken) | https://github.com/dgalarza/agent-skills (`skills/buffer`) | `ce07994` | `dang-bai/LICENSE-dgalarza.txt` (MIT) |
| Team excerpts with their sources credited inside the file: `nghien-cuu/references/outlier/*`, `ad-library/*`; `hook-viet/references/hook-bank-vn.md`, `static-ad-families-vn.md` | methods from charlesdove977/advertising-ops (MIT), mvanhorn/last30days-skill (MIT), athm793/meta-ads-scraper (Apache-2.0), keith-wohnv/Static-Ads (MIT), tns-research/fog-agents (Apache-2.0); arcads-ai/skills ideas only (no licence, own words) | as credited | notices inside the files |

All other files under `skills/` (the room's skills `phong`, `kol-run`, `flow-browser`, `quy-tac-nha`, `loi-noi-viet`, `nghien-cuu`, `noi-dung`, `bien-kich`, `kiem-duyet`, `san-xuat-hinh`, `dung`, `dang-bai` and their adapted manuals) are the studio's own work.
