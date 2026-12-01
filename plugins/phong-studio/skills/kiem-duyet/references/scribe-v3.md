# Scribe v3: what changes and how to try it

Source: ElevenLabs' own `speech-to-text` skill, https://github.com/elevenlabs/skills (commit `6be8ff2`, MIT), read 02/12/2026; written in our own words. The plugin still calls `scribe_v1` by default. Nothing here calls the API by itself.

## Where the plugin uses Scribe
- `kol.py kiem <RUN>` → `<RUN>/qa/stt.json`: dropped or changed words against the script (`qa/kiem-loi.md`).
- The KOL post chain (`lam.sh`, `xong.sh`) → `<RUN>/qa/final-stt.json`: repeated words and fillers in the final, and the word timings `qc_kiem.py --stt` checks captions against.
Both go through `stt()` in `scripts/kol/kol.py` (curl, key from `~/.elevenlabs-key`, `language_code=vie`, word timestamps).

## What v3 offers
| Option | What it does | Use here |
|---|---|---|
| `model_id=scribe_v3` | ElevenLabs' most accurate batch model, 90+ languages; `scribe_v1` is two generations old | the model under test |
| `keyterms` | up to 100 terms (each ≤ 50 characters, ≤ 5 words, no `<>{}[]\`), one form field per term; biases recognition towards product and brand names | the product's names, so "Miến Gà" isn't heard as "Miếng" and a brand isn't split |
| `language_code` | a hint, ISO 639-1 or 639-3: `vi` or `vie` | already sent as `vie` (same language) |
| `numbers_format` | `digits` or `words`; v3 only; without it the model picks (v1 wrote "9 giờ" once and "Chín giờ" the next time) | `words`, because the spoken lines (`noi`) write numbers as words and `align()` compares syllables |
| `tag_audio_events` | default on: `[laughing]`, `[sighing]` come back as `audio_event` words | left on; `align()` and qc-skill skip them |
| `no_verbatim` | drops fillers and false starts | never: the checks need the fillers |

The docs name a surcharge only for `transcript_edit` (+30 %, not used). Scribe bills per audio length as now; check the first v3 bill against a v1 run of the same length.

## The switch (no code change)
- `PHONG_SCRIBE_MODEL=scribe_v3` in the environment of the command (`PHONG_SCRIBE_MODEL=scribe_v3 python -X utf8 "${CLAUDE_PLUGIN_ROOT}/scripts/kol/kol.py" kiem <RUN>`). Unset, or `scribe_v1`, sends exactly what was sent before.
- With the override, `stt()` adds `numbers_format=words` (v3 only) and the product's keyterms.
- **Keyterms** come from `san-pham/<slug>/san-pham.json`, an optional list `"keyterms": ["Miến Gà", "CF"]` (the run's `san_pham_slug` picks the file). Only `kol.py kiem` passes them; the post chain's final transcript gets the model override but no keyterms, because `lam.sh` and `xong.sh` call `stt()` without them (they are another builder's files).
- Make v3 the default only after the test below, by changing `SCRIBE_MODEL` in `kol.py`.

## The owner's v1 vs v3 test (next real KOL run, 2–3 Vietnamese clips)
1. Run `kol.py kiem <RUN>` twice, once plain and once with `PHONG_SCRIBE_MODEL=scribe_v3` (keyterms in `san-pham.json`), copying `qa/stt.json` and `qa/kiem-loi.md` aside after each run.
2. Compare per sentence the coverage (`Phủ`) and the "MẤT" lines: v3 should miss no more sentences than v1 and hear the product name and numbers right.
3. If v3 wins on all clips and the bill per minute is no higher, set `SCRIBE_MODEL = "scribe_v3"` in `kol.py`; else keep v1 and note why here.
