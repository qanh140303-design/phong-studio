---
name: lipsync-prompt-rules
description: Rules for writing talking-head and dialogue prompts that keep lip-sync clean in AI video (Veo 3/3.1 in Flow, Kling, Seedance, Higgsfield) - clip length, framing, camera, head motion, line length, what to do with the silence, music and attached voice tracks. Use before writing any prompt where a person speaks on camera, and when a clip comes back with dropped or mumbled words, extra speech or a drifting mouth.
---

# Lip-sync prompt rules

An excerpt of O-Side Media's Higgsfield prompt library (`skills/higgsfield-audio/SKILL.md` § Lip-Sync Rules, § Per-language budgets, § Common Audio Failures, and `skills/higgsfield-seedance/FAILURE-MODES.md` § Filler-babble), commit e90ed07, MIT (`LICENSE-oside.txt`). Shortened and reordered by the library; tags like EMPIRICAL are the source's own. Use it with `lipsync-qa`, which checks the clip after generation.

## 1 · Shape the shot

- **3-8 seconds per speaking clip.** Accuracy drops past 8 s. Don't use 15 s clips for lip-sync.
- **Medium close-up or closer.** The model has to see the mouth.
- **One speaking face per shot.** Several faces break the audio routing.
- **Lock the camera:** `locked-off static camera`, or at most a `slow dolly in`.
- **No head or face motion words** in a speaking shot: `nodding`, `turning head`, `looking around` compete with the lip engine and cause drift. Put gestures in the hands and the brows, not the head.

## 2 · Write the line

- Dialogue goes in quotes, with who speaks, the tone and the language: `She says warmly, in Vietnamese: "..."`.
- **One short sentence per breath.** Size dialogue by breaths, not seconds. Keep 1-2 sentences per speaker per shot.
- **Word budgets** [EMPIRICAL, third-party, unmeasured]: English about 5-10 words per line and 16-20 per ~15 s clip. Mandarin syncs best; Russian, Japanese and Korean are weak or untested. **There is no figure for Vietnamese**, so budget like a weak language: one short line per clip.
- Veo 3/3.1 is strongest in English. For Vietnamese, prefer the voice-reference path (section 4) where the surface allows it.
- **The speaker says the line once and nothing else.**

## 3 · Don't leave dead air (dropped or mumbled words)

When a short line ends well before the clip does, the audio fills the gap with invented mumble or says the line twice. The source measured the direction of this, not a rate. Fix it in the prompt:

1. **Fit the shot to the line.** Cut the clip down to the line's length, or lengthen the line to fill the window (about 8 words in a 4 s shot sits at the edge of the budget above, so cutting the shot is the safer fix).
2. **Script the silence.** If the line must stay short, write what fills the rest: a named pause beat, a small action (she lifts the pack into frame), one SFX event.
3. **State every other visible mouth positively:** "lips at rest", "jaw closed, breath lifting the chest", "mouth still". Avoid "listens without speaking": naming speaking invites it.

## 4 · Sound

- **If lip-sync matters most, drop ambient and music words.** They invite the audio engine to override the dialogue. If you need silence under the voice, lead with what you do want, then write the suppression: `Audio: her voice only, room tone. NO BGM.` (the source treats `NO BGM` as a harder spec than "no music"; unmeasured).
- **Attached voice track** (our own recording, uploaded): it is the sole audio source and owns all timing. Write: `the attached audio is the sole and complete audio source; generate no additional audio of any kind, NO BGM.` Never add per-beat timing on top of it.
- **Voice-reference path** [EMPIRICAL]: on surfaces that accept a spoken-voice reference, a recording drives the mouth directly; the source calls it the most reliable route for non-English dialogue. Only use recordings we have rights to, never a scraped or cloned voice of someone else.
- Seedance 2.0 audio inputs must be MP3 (WAV, AAC and OGG fail silently).
- Keep SFX to 1-2 per speaking shot.

## 5 · Two people talking

No model matches two mouths reliably. Generate each speaker as their own clip with their own line, then composite (picture-in-picture, soft mask) with a still or an at-rest clip for the listener.

## 6 · When a clip fails

| Symptom | Likely cause | Fix |
|---|---|---|
| Mouth drifts off the words | Clip over 8 s, or head-motion words | Cut to about 5 s, remove nodding/turning |
| Words dropped, mumbled, or the line said twice | Line much shorter than the clip | Section 3: fit the shot to the line or script the silence |
| Model replaces our uploaded voice | Ambient or music words in the prompt | Remove them; add the sole-audio-source sentence |
| Dialogue missing (Seedance 2.0) | Audio not MP3 | Convert to MP3 128-320 kbps |
| Voice sounds flat or robotic | No emotional direction | Add "says warmly", "says quietly, smiling" |
| SFX drowns the voice | Too many sound cues | 1-2 SFX, voice first |

Then run `lipsync-qa` on the result before anyone listens.
