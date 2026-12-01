---
name: hook-viet
description: Write, critique and score Vietnamese short-video hooks as one package - the spoken first line, the on-screen text, the first shot (Flow or Higgsfield prompt, or a phone-filming note) with its edit spec and first sound - for KOL, Gọn and faceless review videos on TikTok, Facebook, Instagram, Threads and YouTube Shorts. Use it whenever a video needs its opening (hook, câu mở đầu, 3 giây đầu, cảnh đầu, khung đầu, scene 1 of a KOL script), when options A/B/C or hook variants (biến thể) need hooks, when the owner pastes a hook and asks "hook này ổn không" or "chấm hook", when a script's first line or first shot is being written, or when someone asks which hook families are winning in the tracker. It replaces reading hook-writing, hook-tactics, hook-voice-patterns, creative-mechanics and hook-bank-vn one by one.
---

# Hook Việt (verbal + visual hooks)

A hook here is two halves that must say the same thing:
- **Hook lời** (verbal): the first spoken line and the on-screen text.
- **Hook hình** (visual): what the viewer sees and hears in the first 1–3 s: the first shot, how it is cut in, and the first sound.

Both halves carry equal weight and are scored separately, then checked against each other. The output is three finished **hook packages** the room can use as they are: `bien-kich` takes the line as script line 1, `san-xuat-hinh` the first-shot prompt, `dung` the first cut, and the owner the filming note.

House rules (`${CLAUDE_PLUGIN_ROOT}/skills/quy-tac-nha/SKILL.md`) always apply and win over this file. Every spoken line goes through `humanizer`, then `loi-noi-viet`. Facts come only from the sources listed under Inputs (the brief, `product-facts.md`, the shop page on the day, a KOL run's locked lines, or in review the owner's notes); when they are missing, stop and say what you need, never invent them. Output for the owner is natural Vietnamese; notes between agents stay terse.

## Pick the job
| The ask | Job |
|---|---|
| Hooks for a product, an option, a KOL run or a script (default) | **A · Viết hook**: the full procedure below |
| The owner pastes one hook ("hook này ổn không?", "chấm giúp") | **B · Chấm một hook** |
| "Hook nào đang ăn?", or the start of job A when a tracker exists | **C · Học từ tracker**: `references/hoc-tu-tracker.md` |
| New hooks for a video already delivered (Cổng 3, `noi-dung` Job 2) | **D · Biến thể**: job A with the variant limits |

## Inputs (read in full before writing)
- **Facts:** `san-pham/<slug>/nghien-cuu/product-facts.md`. For a KOL run, also count:
  - the facts `kol-run` step 1 gathered from the maker's page;
  - `san-pham/<slug>/san-pham.json` and its product states;
  - lines already locked in the run's `kich-ban.json` or the idea bank `ngan-hang.json`.

  Also read the brief, including `## Giọng văn mẫu` and any dated owner decisions.
- **Angle:** the option or angle from `noi-dung/options.md` or `teardown.md`, the run's `goc`, or the owner's words. No angle given: propose two in one line each and use the stronger.
- **Mode:** `kol`, `gon` or `review` (from the run, else ask).
- **Platform(s):** the first-seconds findings in `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/<platform>.md`. Read only these sections:
  - TikTok: §1 tips 3, 5 and 10; §2.2 C1–C2; §2.3 V1–V4.
  - Facebook: §2 V4 and V12.
  - Instagram: §2.2 C2; §2.3 V1, V4 and V5.
  - Threads: §2.3 V2 and V3.

  Safe zones are in `${CLAUDE_PLUGIN_ROOT}/skills/dang-bai/references/nen-tang/tiktok.md` ("Safe zones"). Several platforms make **one set of hooks per video** (one idea that works everywhere, the owner's rule). Platform differences go in each package's edit line (text band, 4:5 crop). Write separate sets only when the owner asks for them.
- **By mode:**
  - KOL: `kol/<nv>/nhan-vat.json`:
    - the accent in `giong_en`, rooms in `phong_en`, outfits, the `luu_y` notes;
    - the CTA if the file has one, else the run's last scene.

    Also `kol/<nv>/nhan-vat.md` when it exists, and the run's `kich-ban.json`. Scene 1 must end in the product state scene 2 starts from.
  - Gọn: the real photos in `nghien-cuu/photos/`. Only the maker's photos (packshots, official web photos) may become a picture in a post. The owner's own phone photos are for reading the label only (owner rule, 29/10). A photo of unknown source is marked `[cần xác nhận nguồn ảnh]`, and a hook that depends on it is not recommended until the owner confirms it.
  - Review: the brief's `## Review (quyết định của owner)` and `## Ghi chú trải nghiệm` (his notes, verbatim), plus `tai-nguyen.json` and the contact sheets (what footage exists).
- **Research, when it exists:** the competitor sheet's hooks and customer words.
- **No `## Giọng văn mẫu` yet:** write in the persona's natural register, carry on, and put the question to the owner in the report (House rules: ask for a voice sample before a product's first content).

**Mode limits.** Check them with `python -X utf8 "${CLAUDE_PLUGIN_ROOT}/skills/hook-viet/scripts/dem_hook.py" <mode> "<lời>" "<chữ>"`. The room counts one space-separated word as one tiếng, so "12 words" and "12 tiếng" are the same limit: "tám mươi chín nghìn" is 4. A spoken loanword ("deadline") is respelled in the TTS text only (`loi-noi-viet` B13); on screen, Vietnamese comes first (House rule 11).

| | KOL | Gọn | Review |
|---|---|---|---|
| Spoken line | scene 1 `noi`; best ≤ 20 tiếng, never > 24; names the product; the character's register | VO line 1, ≤ 12 tiếng, voice by 0.5 s (by 1.0 s after a sound-first shot, entry AT); an independent partner's voice: it may say "mình" about what it read or checked, never that it used the product or got a result | the owner's voice ("mình"), ≤ 12 tiếng, voice by 0.5 s (1.0 s after a sound-first shot); every first-person line from his notes; a number he measured only over his own footage of it |
| On-screen text | `hien`, ≤ 7 words | ≤ 7 words | ≤ 7 words |
| First shot | a Flow clip from a bible start image; story logic; states only move forward; she never eats, tastes or uses it as proof | a Higgsfield shot from the real photos; hands, not faces | his own phone footage; generated shots only illustrate a step, never a result |

## Job A · Viết hook
1. **Learn first (2 min).** If `results/creative-tracker/<platform>.csv` has numbers, run the learn step (`references/hoc-tu-tracker.md`): families winning and losing, and the last 3 hooks posted. No data: say so in one line.
2. **Pick families by goal.** Read the goal (scroll-past, early drop, no sales, cold or warm viewer, trust, native feel) and choose families from `references/hook-bank-vn.md` §0–1 (verbal) and `references/hook-hinh-bank.md` (visual). Spread the draft across at least 4 verbal and 3 visual families.
3. **Draft 6–10 hook concepts.** Each concept is a line, a text and a one-line first-shot idea that belong together. Write from the principles, not by filling templates:
   - verbal L1–L17 in `references/nguyen-tac-loi.md`;
   - visual H1–H12 in `references/nguyen-tac-hinh.md`.

   When a line has the right idea but sounds built, borrow a native shape from `references/hook-voice-patterns.md`. Use `hook-tactics.md` and `hook-writing.md` only to widen the range or name a tactic.

   **KOL:** scene 1 ends where the run's scene 2 starts (state and action). A hook that needs another end state, or a new scene-2 line, writes that change in its on-ramp line so `bien-kich` can apply it; `bien-kich` owns `kich-ban.json`.
4. **Critique each** with `references/cham-diem.md`:
   - the gates first (pass or out);
   - Chấm lời /24;
   - Chấm hình /16 (no 0 on rules 1–5);
   - the match check;
   - one critique line in Vietnamese naming the principles by code.
5. **Pick the top 3:**
   - Only hooks that pass the gates, score lời ≥ 18 and hình ≥ 12, and pass the match check (which includes fitting the chosen angle).
   - The three finalists have different verbal families. The visual family may repeat only when nothing else qualifies.
   - Rank by total. Break ties by:
     1. a family the tracker shows leading;
     2. the cheaper and more real to make (KOL clips cost the same, so prefer the one that changes fewer later scenes);
     3. the higher hình.

   Fewer than 3 qualify: fix the near-misses (they usually fail one principle) before drafting more.
6. **Rewrite each of the top 3 three ways,** rescore, keep the best version of each:
   - **Gọt:** fewer words, the key word earlier, a sharper text.
   - **Đổi khung:** the same idea in another verbal family.
   - **Đổi hình:** the same line with a different first shot that pays it off better.

   The kept version's families set its `hook_id`: a kept Đổi khung takes the new verbal code, a kept Đổi hình the new visual code. On a tie, keep the shorter line.
7. **Polish the spoken lines:**
   - `humanizer`, then `loi-noi-viet` (sections A and B);
   - KOL in the character's register;
   - numbers as words in speech, digits on screen;
   - recount with `dem_hook.py` and fix every FAIL.
8. **Build the three hook packages** (format below). Scores choose the three finalists; the owner's rule picks which one to recommend: the easiest to make for real (no real face or actor, no before/after, no other brand), with the strongest reach behind it. Say why in one line, especially when it isn't the top scorer.
9. **Hand off:**
   - In a run, write `hooks.md`: Gọn and review in `san-pham/<slug>/noi-dung/`; KOL in the run folder `kol/<nv>/<run>/`.
   - Asked in chat, answer in chat and save only if asked.
   - Report: the three finalists in one line each, the recommended one and why.

## The hook package (one per finalist)
```
### Hook <n> · <họ lời>/<họ hình> · hook_id <LL-HH-yymmdd><a|b|c>   (a = the recommended one, then b, c)
- Lời nói (<n> tiếng): "<câu nói>"  · ghi chú đọc: <cảm xúc, nhịp, chữ nhấn>  (KOL: also as `phat_am_en`, English)
- Chữ trên màn hình (<n> từ, đọc ≤ 1 s): "<chữ>"  · vị trí: <dải trên / giữa>, trong vùng an toàn
- Cảnh đầu: <KOL: khung_en + hanh_dong_en + trang_thai (đầu → cuối, không có trong khung) | Gọn: prompt Higgsfield + ảnh thật dùng làm khung đầu | Review: cách quay bằng điện thoại + loại cảnh tai-nguyen (hoặc cảnh đã có: file@giây)>
- Dựng (cho dung): cắt vào 0.0 s tại <khung>; <punch-in/zoom>; chữ: nhóm đầu ≤ 0.3 s, đủ câu ≤ 1.5 s, giữ ≥ 1.5 s, pop-in 0.22 s không nảy; <chip gói chính hãng nếu cần, chỉ sau khi chữ hook đã tắt>; <ghi chú theo nền tảng>
- Âm thanh: <tiếng đầu ở 0.0 s, file có giấy phép hoặc tiếng thật>; giọng vào lúc <≤ 0.5 s>; nhạc nâng trong hook lên mức 3–6 dB dưới giọng (ngoài hook 10–12 dB)
- Câu tiếp theo (on-ramp): "<câu 2>" (giữ đúng lời hứa của hook)
- Khớp lời–hình: Lời: <ý> · Chữ: <ý> · Hình: <ý> → cùng một ý: <ý chung> ✓
- Điểm: lời <x>/24 · hình <y>/16 · cổng: qua
```
Write the first-shot prompt with the shared rules at the top of `references/hook-hinh-bank.md`. Where the package lands downstream:
- **KOL:** `kich-ban.json` scene 1 gets `noi`, `hien`, `khung_en`, `hanh_dong_en`, `trang_thai` and `phat_am_en`. The run-level keys get `hook_id` (the tracker reads it), `sfx_them` (`{file, canh: 1, tai, g, dai}`) and `mo_dau` when used.
- **Gọn:** script.md §1 row 1 (Voiceover, On-screen text, Scene, SFX) and production-bible shot S01 (prompt and reference).
- **Review:** shot-list S01 (`loai: hook`, `mo_ta`, `chon` = the file and seconds) and script.md row 1.

**`hooks.md` layout** (Vietnamese):
1. `# Hook: <sản phẩm> · <chế độ> · <nền tảng> (<ngày>)`
2. One line each: góc (angle) · bài học từ tracker (then its short block from `hoc-tu-tracker.md` §4) · họ đã chọn và vì sao.
3. `## Ứng viên`, a table: # · họ lời/hình · lời nói · chữ · hình (1 dòng) · cổng · lời/24 · hình/16 · khớp · nhận xét.
4. `## Viết lại top 3`: for each, the three versions with scores, then the one kept.
5. `## 3 hook chốt`: the three packages, the recommended one first.
6. `## Kiểm tra`: `dem_hook.py` output; humanizer → loi-noi-viet done; facts checked against product-facts.md.

## Job B · Chấm một hook
For a hook the owner pastes (a line, maybe a text and a description or link of the first frame):
1. **The two silent questions:** after 2 s, does a stranger know what it is about and what they get for staying? One line each.
2. **Gates,** then Chấm lời. Then Chấm hình if the first frame is described; if not, score the words only and ask for one line on what frame 1 shows.
3. **Why it works or fails:** at most 3 bullets, each naming a principle code and the fix.
4. **Three rewrites** (Gọt / Đổi khung / Đổi hình), each a short package: lời, chữ, cảnh đầu in one line, sound in a few words, score.
5. **Recommend one.**

Keep it to one screen. Never rewrite a fact you can't check: mark it `[cần kiểm tra]`.

## Job D · Biến thể (variants of a delivered video)
Same as job A, with the limits that keep the rest of the video untouched:
- each hook from a different family than the current one;
- spoken length within 0.5 s of the current hook;
- it must lead naturally into the line after the hook in script.md;
- the first shot comes from footage the video already has: another existing shot, a new crop or punch-in, no new generation and no credits;
- add a new caption first line;
- score with both cards (lời ≥ 18 is the room's bar for variants).

`kiem-duyet` reviews the variants before any voice is recorded.

## Reading budget
A run needs, in full:
- this file, `nguyen-tac-loi.md`, `nguyen-tac-hinh.md` and `cham-diem.md`;
- the two banks (`hook-bank-vn.md` §0–2 and the `hook-hinh-bank.md` entries you use, with its shared rules).

Of the room's skills, read only the parts that matter for a hook:
- `loi-noi-viet` sections A–B;
- `humanizer` §4 (staged run-ups), §2 (one-line closers), §6 (triads), §12 (AI words) and §16 (sales language);
- the House rules' 12 rules;
- KOL: `kol-run` "Rules that stay";
- review: `review-khong-mat.md` "Honesty" and "Hook formulas";
- the platform sections listed under Inputs.

Open the four vendored craft files only when the draft runs out of range.

## References (open when the step needs them)
- `references/nguyen-tac-loi.md`: L1–L17, verbal principles with a KOL, Gọn and review example each.
- `references/nguyen-tac-hinh.md`: H1–H12, visual principles with per-mode examples and what each mode can do.
- `references/cham-diem.md`: gates G1–G9, Chấm lời /24, Chấm hình /16, the match check, ranking, reading weak results.
- `references/hook-bank-vn.md`: the verbal bank, its family index (§0, the `hook_id` codes) and goal tags.
- `references/hook-hinh-bank.md`: 17 first shots, each with a Flow or Higgsfield prompt, a phone note and an edit spec.
- `references/hoc-tu-tracker.md`: the learn step.
- `references/nguon.md`: the sources (six hook-teaching videos with URLs, and the room's files).
- Vendored craft, MIT (`LICENSE-motion-team.txt`):
  - `references/hook-writing.md`: triggers and awareness stages;
  - `references/hook-tactics.md`: 35 tactic definitions;
  - `references/hook-voice-patterns.md`: native sentence shapes;
  - `references/creative-mechanics.md`: how an ad makes meaning; also read by the teardown.
- Faceless-review hook formulas and structure: `${CLAUDE_PLUGIN_ROOT}/skills/bien-kich/references/review-khong-mat.md`.
- `scripts/dem_hook.py`: counts and gates the lines.

Outside phong-studio (the library copy), the House rules, `loi-noi-viet` and the room's paths may be missing: apply the gates in `cham-diem.md` anyway and treat the workspace paths as examples.
