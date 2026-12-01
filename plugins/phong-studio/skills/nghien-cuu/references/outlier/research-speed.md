> **Adapted for phong-studio (2026-12-02)** from the studio's team excerpt `outlier-post-finder/references/research-speed.md` (sources credited inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Faster research: one script, parallel sources, free route first, cache

How to make the scrape and the Meta pass quicker and cheaper without dropping quality. This is a pattern, not a tool: it describes how a research script should behave. The fast Meta pass script `${CLAUDE_PLUGIN_ROOT}/scripts/research/meta-ads-nhanh.py` follows it; any new research script should too.

Pattern from last30days by Matt Van Horn (mvanhorn/last30days-skill, commit 6f9052c, MIT), rewritten in our own words. Its code, setup wizard, cookie reads, GitHub login and key storage are not used.

## 1 · One script, all sources at once
- One command runs every lookup the step needs (product and brand terms, competitors, similar-product terms; Ad Library, profile feeds, transcripts) **in parallel**, not one request per agent turn. Each lookup writes its raw JSON to `raw/` and returns a short summary line; the agent reads the summary, never the raw dump.
- Give the whole run a wall-clock budget (for example 3 minutes). A lookup that fails or runs past the budget is marked "thiếu" (missing) with the reason in "Searches and coverage"; it never fails the run. The agent then decides whether that gap needs a second try.
- Run the independent requests together (a thread pool of 4–6 is plenty); keep the dependent ones (detail or transcript of a shortlisted ad) for a second, smaller round.

## 2 · Free route first, paid as a capped fallback
| Need | Free first | Paid fallback (ScrapeCreators) |
|---|---|---|
| Video file, first frames | `yt-dlp` download, then ffmpeg (see `video-frames.md`) | the media URL the API already returned |
| Subtitles / speech | `yt-dlp --write-auto-subs --skip-download` where the platform has captions | the transcript endpoint, only for the shortlisted posts |
| Post metrics | the numbers in the feed response you already paid for | a detail call only when a field is missing |
| Meta Ad Library | the JSON already in `raw/` from this run or the niche cache | a new search only for a term not yet covered |

- ScrapeCreators is always approved, but **capped at what is actually needed**: fetch details and transcripts for the shortlist (about 3–8 items), not for every hit. The whole scrape stays within about 40 requests, logged with the credits used.
- Never fall back to a different paid tool unless the run's `paidTools` names it.

## 3 · Cache
- **Within a run:** a raw file that exists for the same term, country and day is reused, not fetched again. Name raw files so this is easy: `<kind>-<term>-<country>-<DD-MM-YYYY>.json` (the Lotte run already uses this shape, e.g. `kw-kids-juice-pouch-us-26-10-2026.json`).
- **After an interruption:** a valid `meta-ad-library.md` or competitor sheet from the same run is reused; only its gaps are filled (${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md already says this for the Meta pass).
- **Across products in one category:** the niche cache in `_nganh-hang/<niche>/` is reused for 30 days when the owner says the product is in the same category. Fresh lookups then cover only what is new: our product's own name, and any competitor not in the cache.
- Every reused file is listed in "Sources & coverage" with its date, so nobody mistakes old data for new.

## 4 · What the agent does with it
1. Run the script once with all the terms from Step 2.
2. Read its summary: counts per term, gaps, requests and credits used.
3. Rank (`outlier-post-finder` for posts, `ad-library-teardown/references/ad-ranking.md` for ads) on the cached JSON.
4. Make one small second round: details, transcripts and downloads for the shortlist only.
5. Write the sheet.

That is two tool rounds for the data instead of dozens, and the paid calls go only to the posts that can make the top 3.

---
Pattern from last30days (mvanhorn/last30days-skill), Copyright (c) 2026 Matt Van Horn, MIT License (https://github.com/mvanhorn/last30days-skill/blob/main/LICENSE). No code or text copied.
