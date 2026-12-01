# Old studio skills not shipped

The studio's skills that the plugin does not ship, with one line each on why. All of them stay in the studio folder and in the backup `~/.claude/skill-backups/2026-12-02/studio-code-and-characters.tgz` on the owner's PC; nothing was deleted. What the room does use from the old skills is listed in `THIRD_PARTY.md` and in each skill's `references/`.

## Archived by the spec (section 4)
| Old skill (studio folder) | Why not shipped |
|---|---|
| `marketing-psychology` (02) | General persuasion theory; the craft that mattered is in `noi-dung` (hook scorecard, show-don't-tell, honest CTA). |
| `offers` (02) | Offer design; the room never invents offers (only the real offer from the brief). |
| `viral-post-writer` (02) | Text-post writer; its Before/After default conflicts with the House rules. |
| `visual-formats` (02) | Static and visual ad formats; image posts use `carousel-copy-vn` and `static-ad-families-vn` instead. |
| `social-instagram` (02/instagram) | Platform playbook superseded by `noi-dung/references/captions-instagram.md` and `nghien-cuu/references/viral/instagram.md`. |
| `viral-instagram-reels` (02/instagram) | Same; its claims were re-checked in the viral research. |
| `social-threads` (02/threads) | Superseded by `captions-threads.md` and `viral/threads.md`. |
| `social-tiktok` (02/tiktok) | Superseded by `captions-tiktok.md` and `viral/tiktok.md`. |
| `viral-tiktok-content` (02/tiktok) | Its completion gates and sound windows were unsourced (see `viral/tiktok.md`); the sourced parts live there. |
| `product-truth-sheet` (03) | Image-post truth sheet; facts now come only from the maker's pages (`nghien-cuu`), and the realism excerpt is not needed by the video flows. |
| `carousel-still` (04) | Image-post layout skill tied to studio scripts not ported to the plugin; its Meta rules moved to `noi-dung/references/carousel/meta-ads.md`. |
| `comment-mining` (01) | Heavy research skill the studio itself skipped; customer words come from the comments already fetched. |
| `competitor-profiling` (01) | Heavy, skipped by the studio flows. |
| `trend-discovery` (01) | Skipped; per-platform trend references are kept (`trend-tiktok`, `trend-instagram`, `trend-threads`). |
| `competitor-social-research` (01) | Skipped by the studio flows. |
| `creator-profile-teardown` (01) | Skipped by the studio flows. |
| `customer-research` (01) | Skipped by the studio flows. |
| `product-demand-research` (01) | Skipped by the studio flows. |
| `review-audit` (01) | Skipped by the studio flows. |
| `ad-creative` (02) | Paid-ad creative strategy (the owner keeps ads in a separate project); its one used excerpt `static-ad-families-vn.md` is in `noi-dung`. |
| `content-angle-ranker` (02) | Skipped by the teardown stage; the hook scorecard and the owner's pick rule do the ranking. |
| `copywriting` (02) | Skipped; the teardown framework replaces generic copy frameworks. |
| `copywriting-frameworks` (02) | Skipped by the teardown stage. |
| `creative-strategy-engine` (02) | Skipped by the teardown stage; too heavy for the flow. |
| `affitor-shared` (02, references only) | Only `ftc-compliance.md` is needed (by `compliance-checker`, in `kiem-duyet/references/affitor/`); the rest were affiliate-business references. |
| `copy-editing` (02) | Line editing is covered by `humanizer` + `loi-noi-viet`. |
| `product-marketing` (02) | Store-context writer; the shop context file is kept as data (`san-pham/_cua-hang/product-marketing.md`). |
| `graphify` (root) | A developer tool for the studio's code graph that installs hooks on every call; not part of making videos. |

## Also not shipped
| Old skill or copy | Why |
|---|---|
| `affiliate-run` (root) | Replaced by the conductor `phong` (every gate and owner rule kept; queue, board, ETA, Cổng 4 and posting added). |
| `kol-run` (root) | Shipped under the same name, rewritten as the KOL procedure (rules that stay verbatim, bible, fast and batch modes, post-production); its entry role moved to the `/kol` command and the conductor `phong`. |
| `flow-worker` (root) | Merged into `flow-browser` with the Flow memory notes. |
| `hf-ugc` (04) | Moved into `dung/references/hf-ugc.md`. |
| `loi-noi-viet` (root) | Shipped as the room's `loi-noi-viet`, updated with the 10/11 "no à/ờ" rule and ElevenLabs facts. |
| `tiktok-script-writer` (02) | Skipped by the studio ("Skip tiktok-script-writer"); its "40% watch muted" figure was unsourced. |
| `influencer-marketing` (02, library link) | Outreach to human influencers; not used by the video flows. |
| `ads-creative` (04, library link) | Meta/TikTok ad-creative specs for paid campaigns; ads are a later handoff to the meta-ads project. |
| `short-form-edit`, `style-library` (04, library links) | Talking-head reel editing from real footage and a style card library; the room edits generated material from `template-ugc`. |
| `general-video`, `motion-graphics`, `music-to-video` (root, library links) | HyperFrames workflow skills the studio linked but its flows skipped (`hf-ugc` covers the UGC edit); available in the owner's library if needed. |
| GSAP skills (library links, unlinked 02/12) | HyperFrames uses plain GSAP timelines covered by the HyperFrames skills. |
| `video-spec-sheet` (03, 04) | Shipped as a reference in `bien-kich/references/video-spec-sheet.md`, not as a skill. |
| `ugc-factory` styles 01–06, 08, 10, 12, 13, 15 (03) | Genre guides the UGC product flow never used (cinematic, 3D, cartoon, comic, fight, motion design, anime, music video, brand story, fashion, real estate); the four product styles are kept in `bien-kich/references/ugc-factory/styles/`. |
| `dispatching-parallel-agents`, `skill-creator`, `test-driven-development`, `writing-skills` (root, library links) | Build-time tools for this plugin, not part of the room. |
