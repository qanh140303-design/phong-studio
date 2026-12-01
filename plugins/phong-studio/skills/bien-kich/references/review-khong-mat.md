# Faceless review: shot list, hooks, structure and voice (mode `review`)

For the `shot-plan` and `script` stages of a review product (design: `${CLAUDE_PLUGIN_ROOT}/skills/phong/references/review.md`). The picture is the owner's own footage; your words come only from his notes and the product facts. Where this file and `bien-kich/SKILL.md` differ for a review product, this file wins; the House rules and the brief's dated owner decisions win over both.

**Read in full:** the brief, especially `## Review (quyết định của owner)` and `## Ghi chú trải nghiệm (owner, <date>)` (his notes, verbatim); `san-pham/<slug>/tai-nguyen.json` and the contact sheets in `tai-nguyen/_contact/` (what exists, which seconds, how good); `nghien-cuu/product-facts.md`; `giong-doc.md`; `kich-ban-gon.md` (the script.md format you reuse). Tool: `python -X utf8 "${CLAUDE_PLUGIN_ROOT}/scripts/tai_nguyen.py"`.

## Honesty, for every line you write
- **First person only from his notes.** The voice is the owner speaking ("mình"), and every first-person line traces to a sentence of his notes. In script.md §7 list each such line with the note it comes from. No note, no line: never add a duration of use, a result, a feeling, a comparison or a family reaction.
- **Effects:** taste, smell, texture, ease, speed, packaging, delivery from his notes are fine. Health, beauty, weight or body effects are not spoken, even from his notes, unless `product-facts.md` carries the same claim (House rule 1). No "tốt nhất", "100%", "chữa", no other brand named.
- **Generated shots are illustrations.** Over a shot whose source is `flow`, `higgsfield` or `ai` (from `khop`), the line names the step or the product; never "đây là mình đang…", "nhìn nè", "kết quả nè" or any proof wording. A result line sits only on his own `ket-qua-that` footage.
- **No result shown, no result spoken.** When `ket-qua-that` is missing or dropped, the script says nothing about how it turned out.
- Prices, vouchers and expiry exactly as the brief has them; `[LINK]` until his link comes.

## Job A · Stage `shot-plan` (before Cổng 0; generates nothing)
1. Start from the category checklist (`tai_nguyen.py yeu-cau <slug> --kieu checklist` shows it) and what his notes stress (a strong taste note wants a longer `can-chat-lieu`; a con he wrote wants a beat).
2. Look at the tags and the contact sheets, then write `san-pham/<slug>/kich-ban/shot-list.json` (format below): 25–35 s (`kiem-tra-video.sh` passes TikTok at 20–35 s, Facebook up to 40), one shot per beat, his best real segment per shot (pin it with `"chon"` when you prefer one), the voiceover still unwritten (`"loi"` empty) but each shot's length allowing its line at 3.7 tiếng/s plus 0.3 s.
3. `tai_nguyen.py khop <slug>`: fix every `!!` violation in your list (a real-only shot with `cho_phep_ai: true`, an AI file planned as a result). Keep a shot the owner can still film even if nothing matches it yet: that gap is what Cổng 0 asks about. Mark nice-to-have shots `"bat_buoc": false`.
4. Report: the list path, total length, matched / missing shots, his footage share, each gap with its type and the suggested route from `khop`.
5. **After Cổng 0** (the answers are in the brief): for "Làm với cái đang có", tag each gap's `anh_thay` photo with the shot's type (`tai_nguyen.py tag <slug> <photo> <loai> --them`) and drop the shots without one (log it in script.md §8); for "Tôi quay thêm", nothing to do until the new files are tagged; for Flow or Higgsfield, the gap stays in the list and `san-xuat-hinh` fills it after Cổng 2.

## Job B · Stage `script` (after Cổng 0)
script.md in the `kich-ban-gon.md` format with two extra columns in §1, **Shot** (S01…, the shot list's ids) and **Source** (owner, san, photo motion, flow, higgsfield, edit). §0 names the mode, the shot list version and the date of his notes. Write each line into the shot list's `"loi"` too, keep `"giay"` equal to the timed script, and run `khop` again: a new gap means back to the conductor (Cổng 0), never a quiet AI shot. Then the usual: `humanizer` → `loi-noi-viet` on every spoken line, `kiem-tra-noi-dung.py script … --chunk 45` and its `must` mode, the checks of `kiem-duyet` references `review-cham.md` R1 on your own draft.

## Structure (25–35 s)
| Beat | Time | Shot type | Voice |
|---|---|---|---|
| Hook | 0–3 s | `hook` (his best real shot: the result, the product in hand) | the hook line, ≤ 12 words, spoken from 0.0 s |
| First look | 3–8 s | `mo-hop` | what it is, the price if it is the hook's point |
| Close look | 8–13 s | `can-chat-lieu` | one sensory line from his notes; let 0.5–1 s of real sound breathe |
| In use | 13–22 s | `dang-dung` (1–3 shots, one step each) | the steps as the label says; his practical notes |
| Real result + verdict | 22–30 s | `ket-qua-that` (his footage only) | his verdict, including one thing he didn't like when the notes have one |
| Facts | 1–2 s | `bao-bi` | one label fact that matters (weight, ingredients, expiry style), or none |
| Price + CTA | last 3–5 s | `gia-cta` (screenshot or the price card) | price, voucher with expiry, where the link is |
Optional `b-roll` (0–2 shots) to cover a breath or a cut. Verdict-first variant: the verdict line becomes the hook over the result shot, then the steps. Never longer than the footage can carry: a thin folder makes a 25 s video, not a padded 35 s one.

## Hook formulas for faceless reviews
Each needs its fact in the notes or the facts file; frame 1 shows the product in his hand or his real result; on-screen ≤ 7 words.
1. **Verdict first** (his own words): "Gói miến 25 nghìn này nước dùng đậm hơn mình nghĩ." (notes say so)
2. **The buyer's question:** "Miến gà ăn liền có đáng 25 nghìn không? Mình mua thử rồi."
3. **Price + unbox:** "25 nghìn một gói, mở ra xem có gì nha."
4. **Honest con first:** "Gói này có một điểm mình chưa ưng, nhưng…" (only when the notes have a con; it builds trust).
5. **Old habit vs this** (his habit, never a named brand): "Trước giờ mình toàn tự nấu miến, nay thử gói ăn liền."
6. **Sound first:** 1–2 s of real sound on a close-up (tearing, sizzling, pouring) before a short line.
7. **Who it is for:** "Ai ăn nhạt thì bỏ qua gói này nha." (from his notes)
8. **A number he measured:** "Nấu đúng 3 phút theo bao bì, đây là tô thật." (only over his own result shot)
Never: "review trung thực 100%", "tốt nhất", a result he didn't film, a shock or before/after hook.

## Voiceover pacing
- 3.7 tiếng/s for ElevenLabs v3 Vietnamese net of pauses, plus 0.3–0.6 s per emotional pause; never above 5 tiếng/s. His own recording: measure his pace on the first take and time to it.
- One breath group per shot; the line lands on the cut. Lines ≤ 12 words, talking to a friend: short sentences, a reaction word, a tag question.
- Close-ups and real sound get air: 0.5–1 s with no voice on `can-chat-lieu` and at the first `ket-qua-that` frame. Voice covers about 70–80% of the runtime (the stem check needs speech in ≥ 50% and no quiet stretch over 3 s).
- The price and the voucher: their own beat, word for word, clearly, no laugh over them.

## The shot list (`kich-ban/shot-list.json`, read by `tai_nguyen.py khop`)
```json
{
  "slug": "mien-ga",
  "nganh": "do-an",
  "phien_ban": 1,
  "thoi_luong_muc_tieu": 32,
  "ghi_chu_owner": "2026-12-02",
  "canh": [
    {"id": "S01", "loai": "hook", "giay": 3.0, "mo_ta": "Tô miến bốc khói, đũa nhấc sợi lên", "loi": "", "chon": "an-thu.mp4@2-5"},
    {"id": "S02", "loai": "mo-hop", "giay": 4.0, "mo_ta": "Xé gói, lấy gói gia vị ra", "loi": ""},
    {"id": "S03", "loai": "can-chat-lieu", "giay": 3.5, "mo_ta": "Cận sợi miến khô", "loi": ""},
    {"id": "S04", "loai": "dang-dung", "giay": 4.0, "mo_ta": "Đổ nước sôi vào tô", "loi": ""},
    {"id": "S05", "loai": "dang-dung", "giay": 3.0, "mo_ta": "Cho gói gia vị, khuấy", "loi": ""},
    {"id": "S06", "loai": "ket-qua-that", "giay": 5.0, "mo_ta": "Gắp sợi miến đã chín về phía máy", "loi": ""},
    {"id": "S07", "loai": "bao-bi", "giay": 2.0, "mo_ta": "Mặt sau gói: khối lượng, hạn dùng", "loi": ""},
    {"id": "S08", "loai": "gia-cta", "giay": 4.0, "mo_ta": "Thẻ giá 25.000đ + mã giảm giá", "loi": ""},
    {"id": "S09", "loai": "b-roll", "giay": 2.0, "mo_ta": "Nồi nước đang sôi", "loi": "", "bat_buoc": false}
  ]
}
```
Fields per shot: `id` (unique, S01…), `loai` (one of the 8 types), `giay` (seconds, > 0), `mo_ta` (what the picture shows, in Vietnamese: it becomes the owner's "what to film" line at Cổng 0 and the prompt basis for a generated shot), `loi` (the voiceover line, filled at the `script` stage), optional `bat_buoc` (default true; false for `b-roll`), `cho_phep_ai` (default: true for hook, mo-hop, can-chat-lieu, dang-dung, b-roll; `ket-qua-that`, `bao-bi` and `gia-cta` are never generated, whatever this says), `chon` (pin a file, `<path in tai-nguyen>` or `<path>@<from>-<to>`). Keys outside these are ignored. `khop` writes its result into `tai-nguyen.json` (`khop`): per shot the matched file and segment, its source, warnings (short segment, photo, horizontal, crop needed), and for gaps the routes and credit estimates.
