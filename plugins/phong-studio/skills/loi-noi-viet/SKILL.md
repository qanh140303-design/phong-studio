---
name: loi-noi-viet
description: Use when writing, fixing or reviewing any Vietnamese spoken line - a voiceover, a KOL scene line, a hook, a dialogue - after the humanizer pass and before anything is recorded with ElevenLabs or sent to Google Flow, or when a voice sounds like an ad, a translation or TTS. Vietnamese spoken-dialogue checklist plus ElevenLabs v3 delivery and recording rules.
---

# Lời nói Việt (spoken Vietnamese that sounds human)

Owner rule (25/10/2026): every spoken script and dialogue gets the `humanizer` pass, then this checklist, before anything is recorded or sent to Flow. The test-2 voices sounded "too AI" because the lines were written like copy and recorded one short line at a time.

Facts, numbers, claims, the product's name, the CTA keyword and the brief's mandatory lines never change. Only the wording around them and the delivery change.

## A. The words (check every line)
1. **No written connectors or ad words.** Cut: Tuy nhiên, Bên cạnh đó, Ngoài ra, Do đó, Vì vậy, Đặc biệt, Không chỉ… mà còn, Với X bạn có thể, giúp bạn, mang lại, trải nghiệm, giải pháp, hoàn hảo, tối ưu, nâng tầm, đồng hành, Hãy, Đừng bỏ lỡ, Nhanh tay, Chỉ với, siêu phẩm, thần thánh, giá sốc. Say instead: mà, với lại, nên, tại, kiểu, xong rồi, chứ hông thì.
2. **Particles** (nha, nè, á, luôn, đó, hen, ha, chứ, mà, nhé, ạ): at most one per sentence, and not on every line. Tag questions work: "đúng hông?", "phải hông mấy mẹ?", "đúng không?".
3. **One register per video, numbers included.**
   - Southern: hông, vậy, thiệt, tui, xài, mắc, bự, coi, "hai trăm chín chục ngàn".
   - Northern: không, thế, nhé, ạ, dùng, đắt, to, xem, "chín mươi nghìn".
   - A KOL character keeps the register in `kol/<nv>/nhan-vat.json` (Linh and Huyền are Northern: nhé, không, xem).
4. **Address** the way the persona really talks (mấy mẹ, mọi người, cả nhà, tui/mình/em). Never bạn, quý khách or chúng tôi.
5. **Breath groups:** 4–9 tiếng per phrase, about 15 tiếng per sentence at most, one idea per breath, the key word early. Mix short reactions ("Trời ơi.") with longer lines.
6. **Human feel from pauses and sentence shapes, not fillers** (owner, 10/11/2026, narrowing the older "1–2 imperfections" rule):
   - Never open or join sentences with "à", "ờ", "à mà", not even once per beat. Two in a short script already read as a pattern.
   - Get the human feel from pauses ("…", commas, line breaks, a blank line between beat groups) and from varied sentence shapes: "Gói xanh này là…", "Gói hồng thì…", "Còn gói cam là…", "riêng…", "Giá thì…".
   - A real self-correction where a person would hesitate (a price, a memory) is fine once per video. Never an invented fact.
7. **No ad rhythm:** no benefit triads ("vừa A, vừa B, lại còn C"), no "Bạn có biết…?", no slogan closers, no one-line moral at the end.
8. **Concrete and emotional** (owner, 19/10/2026): one emotional arc per video, concrete details (a moment, an object, a number from the label), a delivery note per line (emotion, pace, pause, a laugh or sigh, the stressed word).
9. **Two speakers:** uneven turns, short answers ("Ừ.", "Thiệt hả?"), small interruptions. Record them with ElevenLabs Text to Dialogue (v3).
10. **Read-aloud gate:** say each line at speed. If it trips the tongue, sounds translated, or sounds like an ad, rewrite it from the facts.

## B. The text sent to ElevenLabs v3
11. **Punctuation carries the delivery.**
    - A comma is a small beat.
    - "…" is a hesitation. Use it instead of dashes.
    - "?" lifts the end.
    - Use "!" at most once per video, because v3 overacts.
    - No ALL CAPS on Vietnamese words.
    - Put a line break between sentences.
    - Don't rely on SSML `<break>`.
12. **Audio tags.**
    - English, in brackets, placed before the words they colour: [sighs], [exhales], [laughs softly], [chuckles], [whispers], [curious], [warmly].
    - At most one per 1–2 sentences, never more than two stacked.
    - No tag on the mandatory lines.
13. **Brand names and acronyms:** respell them phonetically in the TTS text only (WHO → "vê kép hát ô"). The captions keep the real spelling. Numbers are written as words in the spoken text and as digits on screen.

## C. Recording
14. **Long inputs, never line by line.** Record one take per beat group, or the whole script, of 250+ characters. Short inputs make v3 unstable and restart the intonation like an announcer on every line.
15. **Stability:**
    - Natural by default.
    - Creative for hook takes.
    - Robust only to fix one misread word, never as a default, not even for the mandatory reminder. The reminder keeps the same pace and warmth as the other lines.
16. **Takes:** make 2 per group, then pick the one with the most natural pitch movement and the least even rhythm, plus clean starts and ends. Re-generate a flat line; never hide it under music.
17. **Cutting:** cut the chosen take into the per-line files at its natural pauses, using the with-timestamps alignment or ffmpeg `silencedetect`. Never time-stretch a recorded take. (A KOL Flow clip is different: the whole clip, picture and voice together, is sped ×1.2 in post with the pitch kept; see `kol-run`.)
18. **Pace:** time scripts at about 3.7 tiếng/s plus the written pauses (measured 3.6–3.9 for the approved ElevenLabs v3 voice), or the voice's own measured pace in the workspace voice library `giong-doc.md`. Never a stretch faster than 5 tiếng/s. Count with `${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py`, never by hand.
19. **Log:** in the take log, record the text sent, the settings, the characters used, the take picked and why.

## D. ElevenLabs facts learned on real runs
- Models: v3 (`eleven_v3`) or Flash v2.5 for Vietnamese; `eleven_multilingual_v2` rejects `language_code: vi`. `eleven_v3` ignores `speed`.
- At most 3 requests at once. `mp3_44100_192` needs the Creator tier; `pcm_48000` works.
- Key: `~/.elevenlabs-key` (path in `.phong/config.json`), loaded into `ELEVENLABS_API_KEY` for the call only, never printed. On Windows, curl needs `--ssl-no-revoke`.
- A key without `voices_write` cannot clone; use a library voice with the closest accent and pitch. Speech-to-speech into a library voice scored only 0.85–0.90 on Scribe and the owner heard it as not Vietnamese: prefer the real voice or v3 TTS.
- Speech checks use ElevenLabs Scribe (local Whisper is blocked on the owner's PC).
- Every new approved voice gets a row in `giong-doc.md` (store, provider, voice name and ID, settings, measured pace, date); never the key.
