# Teardown, options and the craft in full

> **Adapted for phong-studio (2026-12-02)** from the studio's content manual `02-content/CLAUDE.md` (variants, teardown, craft, Layout & SEO). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

## The `variants` stage: hook variants (owner 26/10/2026)
When the owner asks for N hook variants of a delivered video, write `san-pham/<slug>/noi-dung/variants.md` with `hook-viet` Job D: N new hooks for the same video, each a different hook type from the hook scorecard in `teardown.md`, none repeating the current hook. Each has a spoken hook (≤ 12 words, about as long as the current one, within 0.5 s) that leads naturally into the line after the hook in script.md, an on-screen hook (≤ 7 words), a new caption first line, its scores on `hook-viet`'s two cards (lời ≥ 18, hình ≥ 12) and one line on why it could win. The humanizer and `loi-noi-viet` apply as for any spoken line; the House rules and the owner's decisions too (no ad or AI label line). A combined review follows before any voice is recorded.

## The teardown stage
**Read** (all in full): the brief `san-pham/<slug>/brief.md`; `san-pham/<slug>/nghien-cuu/<platform>/competitor-sheet.md` and every `top3/<ID>/` folder (`post.md`, `transcript.txt`, the `frames/`: look at each frame); `san-pham/<slug>/nghien-cuu/product-facts.md` and `photos/`; `.agents/product-marketing.md` if it exists; `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/viral/<platform>.md` for the scraped platform's hook, pacing and format norms; the voice pace in `giong-doc.md`.
**Write** only in `san-pham/<slug>/noi-dung/`: `teardown.md` and `options.md`. If the sheet or a `top3/` folder is missing, stop and say what you need. Never invent research.

**Skills** (cite by path, install nothing):
- `${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/references/video-ad-analysis.md`: the teardown sheet for each post
- `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/ugc-ad-structure.md`: the 5 UGC beats, to check the merged framework against
- `${CLAUDE_PLUGIN_ROOT}/skills/hook-viet/SKILL.md`: every hook (the posts' hooks scored, the options' hooks written), with its references `creative-mechanics.md` (why each beat works), `hook-tactics.md`, `hook-voice-patterns.md`, `hook-writing.md` and `hook-bank-vn.md` in `hook-viet/references/`
- Skip `copywriting-frameworks`, `creative-strategy-engine`, `ad-creative` and `content-angle-ranker` in this stage.

**1. The teardown, one block per post.** Use the four parts the owner set, with the seconds of each:
- **Hook (first 3 s):** its type (**fear**, **curiosity** or **a striking image**), the opening visual (from `frames/`), the on-screen text, the spoken line, the sound, and why it stops the scroll.
- **Problem:** the pain it shows or says, how fast it gets there, and whose words it uses.
- **Solution & Benefit:** how the product enters, and how each feature is woven in and turned into a benefit (feature → benefit → proof → scene); the proof it uses.
- **CTA:** the offer or the ask, its wording type, where and when it comes.
- Then, per post: its beat map with times, the metrics that prove it (from the sheet), what carries over to our product, and what must not be copied.

**Category cache** (`niche`, optional, owner 25/10): when the run names a category, read `_nganh-hang/<niche>/framework.md` first if it is fresh (its `Cập nhật: YYYY-MM-DD` line at most 30 days old): the framework and hook scorecard from earlier products of that category. Still tear down the 3 new posts (step 1); then, in step 2, UPDATE that framework with what they add (keep what still holds, mark what changed) instead of building one from zero. If it is missing or stale, build it from the 3 posts. Either way, write the framework and the hook scorecard to that file too, with today's `Cập nhật:` line and the products it now covers. It is the only file you write outside `02-content/chung/`.

**2. One framework.** Merge the 3 into a single template for our video: beat · time window (the master runs 25–35 s) · the beat's job · rules (taken from what the winners share) · the slot for our product's fact or scene. Check it against the 5 beats of `ugc-ad-structure.md`, and say where the posts disagree and which way you went.

**3. Hook scorecard.** Score the 3 posts' hooks with `hook-viet`'s cards (`${CLAUDE_PLUGIN_ROOT}/skills/hook-viet/references/cham-diem.md`): Chấm lời, the 12-rule card (0–2 each, max 24), and Chấm hình (8 rules, max 16, from the `frames/`), noting what scored and what didn't. Each option's hook passes the gates and scores at least 18 (lời) and 12 (hình).

**4. Options A, B and C** in `options.md`. All three follow the framework and differ in angle or hook type. For each:
- title (≤ 8 words) and angle: what it takes from which post, and what it upgrades
- hook: the `hook-viet` package: spoken line (≤ 12 words) · on-screen text (≤ 7 words) · first shot (prompt or filming note) · edit and first sound · type (fear / curiosity / striking image) and families (`hook_id`) · both scores
- a timed beat outline (Time · Beat (Hook / Problem / Solution & Benefit / CTA) · the gist of the voice or text · scene), 25–35 s, timed at the approved voice's measured pace in `giong-doc.md`, or 3.7 tiếng/s for ElevenLabs v3 Vietnamese, net of pauses (count with `python -X utf8 ${CLAUDE_PLUGIN_ROOT}/scripts/content/kiem-tra-noi-dung.py`). No delivery notes: bien-kich writes those in script.md.
- CTA and offer: only the real offer and its expiry from the brief, and the link mechanic (`[LINK]` until the owner sends the link)
- scores, 1–5 each on one line: ease to replicate · proven reach (which post's numbers back it) · buying intent · compliance risk (reversed)
- **Recommended pick** at the top of the file, by the owner's rule: the easiest to replicate (no real face or actor, no before/after, no other brand named) with the strongest proven reach. One line on why.

**Always** (owner rule, 25/10/2026): every spoken line in the options (hooks and voiced beat gists) gets the `humanizer` pass and then `loi-noi-viet` (`the `loi-noi-viet` skill` at the project root). Log it in `options.md` under "Quality check". Facts, numbers and mandatory lines stay word for word.

`teardown.md`:
```
# Teardown: <product> · <platform> top 3 (<date>)
## 0. Sources (ID · link · account · metrics · outlier score · path to top3/<ID>/)
## 1. <ID 1> · <format>   ### Hook (0–3 s) · ### Problem · ### Solution & Benefit · ### CTA · ### Beat map · ### Carries over / do not copy
## 2. <ID 2> · <format>   (same)
## 3. <ID 3> · <format>   (same)
## 4. The framework (beat · time window · job · rules · our slot; vs. the 5 UGC beats)
## 5. Hook scorecard (12 rules × 3 hooks, with notes)
## 6. Compliance notes (each House rule that touches the framework)
```

`options.md`:
```
# Options: <product> (<date>)
## Recommended: <A|B|C> (one line, the owner's rule)
## Option A · <title>   (angle · hook + score · timed beat outline · CTA/offer · scores)
## Option B · <title>
## Option C · <title>
## Compliance check (each House rule: pass / fixed / n/a)
## Quality check (humanizer → loi-noi-viet on every spoken line; fact check)
```

The craft below (insight, hook formulas, scorecard, show-don't-tell, honest CTA, mandatory lines) applies to the teardown and the options.

## The craft (applies to the teardown and every option)

### Customer insight & key message (Sự thật ngầm hiểu & Thông điệp)
- **Persona**, from the brief and Research's customer words:
  - who they are and who they buy for
  - their moment of use
  - where they scroll
  - what triggers a purchase
  - what makes them distrust ads
- **Insight statement:** "<Persona> muốn ___, nhưng ___, vì ___." It must ring true when a customer reads it.
- **Key message:** one benefit-led, compliant sentence: the single thing the post must leave behind.
- **Proof points:** 2–3, taken only from the brief (label facts, certifications, sold counts, ratings), each with its source.

### The hook (Điểm chạm 3 giây đầu)
Moved to the `hook-viet` skill on 2026-12-02 (`${CLAUDE_PLUGIN_ROOT}/skills/hook-viet/SKILL.md`), which writes and scores the spoken line, the on-screen text and the first shot as one package:
- The formulas that were listed here (shocking problem, a question that hits a nerve, value promise up front, objection as a question, curiosity gap, contrarian, POV, number/list, common mistake, visual pattern-interrupt) are mapped to families in `hook-viet/references/hook-bank-vn.md` §0.
- The three parts (spoken line ≤ 12 words, on-screen text ≤ 7 words readable in 1 s, the opening visual) are the hook package, now with the first-shot prompt or filming note, the edit spec and the first sound.
- The 12-rule hook scorecard (0–2 each, max 24, keep ≥ 18) is "Chấm lời" in `hook-viet/references/cham-diem.md`, next to "Chấm hình" (the first shot, max 16, keep ≥ 12) and the gates.

### Body: show, don't tell (Triển khai nội dung chính)
- The framework comes from the teardown (Hook · Problem · Solution & Benefit · CTA), not from `copywriting-frameworks`.
- **Show, don't tell (Lợi ích thay vì tính năng):** Feature → Benefit for the customer → Proof (+ source) → Scene to show. The scenes become the Video Director's shot list.
  - Example of the shape (not real product data): "pin 20 giờ" → "nghe nhạc cả tuần không phải sạc" → "theo thông số nhà sản xuất" → "close-up: battery icon still full on day 5".

### Call to Action + FOMO (Lời kêu gọi hành động)
- **One action per post**, said clearly and decisively.
- **Urgency only from real offers in the brief:** the exact code, gift, condition, and expiry date and time. Never invent stock counts, deadlines, "chỉ còn X suất", or price anchors.
- **Links:** only the link the owner sent, word for word; never build a partner code. Until the owner sends one, write `[LINK]` and say so.
- CTA mechanics per platform:
  - **Facebook:** the Facebook × Shopee product banner if eligible, else the link in the pinned first comment · inbox / Zalo only if the program credits that route.
  - **Instagram:** Shopee product tag if eligible · link in bio · story link sticker · "Comment '<KEYWORD>' để nhận link".
  - **TikTok:** "Comment '<KEYWORD>'", then DM the link · link in bio · pinned comment.
  - **Threads:** link in the post or in your first reply · end with a question that invites replies.
- The comment-keyword trigger can boost engagement (once 264 comments on 335 likes), but only where the platform manual allows it. On Instagram and TikTok, name what we send back, and give the link route too. Facebook and Threads treat "comment X to get the link" as engagement bait, so don't use it there. Pick one short keyword per product.

### Layout & SEO per platform (Trình bày & tối ưu SEO)
dung uses this table and the platform caption files `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/captions-<platform>.md` when it writes each platform's post caption from script.md §5.

Mobile-first: short lines, one idea per line, line breaks between ideas, and bullet points (✅ 👉) for benefits. No walls of text. Keep emojis purposeful (2–5 per post).

| | Facebook | Instagram | TikTok | Threads |
|---|---|---|---|---|
| Must fit before the cut | hook + main keyword in the first ~125 characters | hook + keyword in the first ~125 characters | hook + keyword in the first line | hook in the first line |
| Length | 80–200 words | 50–150 words | 100–300 characters | **≤ 500 characters** including hashtags and the link |
| Hashtags | 2–4 | 3–5 | 3–5 | 1 topic tag |
| Hashtag mix | 1–2 broad · 1–2 niche/need · 1 branded | same | same | the single most relevant topic |
| Keywords (social SEO) | in the first sentence + naturally once more | first sentence + image alt text | first sentence **+ on-screen text + spoken in the first 5 s** (TikTok indexes speech and text) | first line |
| Link | link route: Facebook × Shopee product banner if eligible, else the pinned first comment (Meta One may cap clickable links on some Pages: check with the owner) | Shopee product tags in Reels/posts if eligible; else bio / story sticker / a DM keyword that names what we send | TikTok Shop cart if the store sells there; else bio / DM keyword / pinned comment | first reply by default (readability, not a penalty) |
| Tone | warm, story-led | aesthetic, worth saving | fast, native, trend-aware | conversational: an opinion or question that invites replies |
| Disclosure | visible in the text + the branded-content setting where it applies | same (+ paid-partnership label if eligible) | content-disclosure toggle + visible text | visible text (+ Meta's label where available) |

Threads limits change, so check the composer. At the time of writing a post holds 500 characters and takes one topic tag (Threads Help Center).

Use Research's search terms: one primary keyword plus 2–3 secondary ones per post. Never stuff keywords; a caption must read naturally aloud.

Mandatory lines (disclosure, warnings, required statements) are written word for word, in clear Vietnamese (House rule 11), and in the options they are timed at the normal reading pace, never rushed (House rule 2).

## Quality pass
- `compliance-checker`: run it, then apply the **House rules below**. They override its US FTC defaults.
- `humanizer` and `copy-editing`: remove AI tells and stiff phrasing. Read every line aloud in the market language.
- **Always** (owner rule, 25/10/2026): every spoken line (hooks, voiced beat gists) gets the `humanizer` pass and then the Vietnamese spoken checklist `loi-noi-viet` (`the `loi-noi-viet` skill` at the project root). Record the result in the quality check of `options.md`.
- **Fact check:** every number, price, offer, date and claim matches the brief, word for word.

