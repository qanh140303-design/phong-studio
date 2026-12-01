> **Adapted for phong-studio (2026-12-02)** from the studio's team excerpt `ad-library-teardown/references/hook-lab-vn.md` (sources credited inside). Paths now point to the workspace (`san-pham/<slug>/…`, `results/…`, `kho-nhac/`, `_nganh-hang/`) and to the plugin (`${CLAUDE_PLUGIN_ROOT}/…`). Old agent names map to the room: Agent 1 = `nghien-cuu`, Agent 2 = `noi-dung`, Agent 3 = `bien-kich` (script) + `san-xuat-hinh` (assets), Agent 4 = `dung` (edit) + `dang-bai` (caption, tips, posting). Where this file and the skill's SKILL.md or the `quy-tac-nha` House rules differ, SKILL.md and the House rules win. Owner decision 26/10/2026 still applies: no ad disclosure and no AI label in anything delivered; the tips file only reminds the owner.

# Hook Lab (Vietnamese): tag hooks by angle, label ads by age, merge duplicate hooks

Used in the Meta Ad Library pass, section 6 "Patterns" of `meta-ad-library.md`, and by `${CLAUDE_PLUGIN_ROOT}/scripts/research/meta-ads-nhanh.py` when it tags ads. It turns a pile of ads into "which angles repeat, and which of them advertisers keep paying for".

Method adapted from Hook Lab in athm793/meta-ads-scraper (`src/lib/hooks.ts` and `src/components/ads/HookExtractor.tsx`, commit 737feee, Apache-2.0, see the notice at the end). The regexes there are English; the table below is our own Vietnamese set. The app itself (Next.js, Playwright, SQLite) is not used: our route is the ScrapeCreators API.

## 1 · The hook
- The hook is the **first line** of the ad's primary text (`snapshot.body.text`), trimmed and cut at 240 characters.
- An ad with no primary text has no hook. For a video ad, the spoken first line from the transcript is the hook; mark it `(lời nói)`.
- An ad can match several angles. Its **primary angle** is the first match in the table's order. The stats use the primary angle; the tags list keeps all of them.

## 2 · Angle table (Vietnamese)
Match on the hook in lower case, Unicode NFC. Write the patterns with their diacritics: without them, "còn", "con" and "cơn" (or "bé" and "bể") collapse into one word. Hooks typed without diacritics are common, so the rules marked `+ascii` also run on a copy with the accents stripped (`đ` → `d`).

```python
import re, unicodedata

def bo_dau(s):  # strip accents for the +ascii rules
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

# (key, Vietnamese label, pattern, also run on the unaccented copy?)
GOC_HOOK = [
    ("cau_hoi",   "Câu hỏi",            r"\?|\b(tại sao|vì sao|làm sao|làm thế nào|có nên|có phải|bạn có biết|bao nhiêu)\b", False),
    ("huong_dan", "Hướng dẫn / mẹo",    r"\b(cách|bí quyết|mẹo|hướng dẫn|\d+ bước|công thức)\b", False),
    ("uu_dai",    "Ưu đãi / giảm giá",  r"\d+\s?%|\b(giam gia|giam \d+|sale|freeship|free ship|mien phi|tang kem|qua tang|mua \d+ tang \d+|combo|voucher|ma giam|dong gia|xa kho|flash ?sale|uu dai|khuyen mai|deal)\b", True),
    ("gap",       "Gấp / khan hiếm",    r"\b(chi con|hom nay|duy nhat|cuoi cung|sap het|het hang|so luong co han|nhanh tay|chot don|ket thuc|den het ngay|trong \d+ (gio|ngay))\b", True),
    ("to_mo",     "Tò mò / danh sách",  r"\b(\d+ (lý do|điều|mẹo|sai lầm|bí mật|cách)|bí mật|ít ai biết|không ai nói|sự thật|hóa ra|hoá ra|ai ngờ|không ngờ)\b", False),
    ("so_lieu",   "Số liệu",            r"\d+\s?%|\b\d{1,3}([.,]\d{3})+\b|\b\d+\s?(k|nghìn|ngàn|tr|triệu)\b|\b\d+\s?x\b|\bgấp \d+ lần\b", False),
    ("bang_chung","Bằng chứng xã hội",  r"\b(đã bán|bán chạy|top \d+|5 sao|review|feedback|đánh giá|tin dùng|tin chọn|được yêu thích|cháy hàng|\d[\d.,]*\s?(k|nghìn|ngàn|triệu)?\s?(mẹ|khách|người|đơn|lượt bán))\b|★", False),
    ("me_be",     "Gọi mẹ / bé",        r"\b(mẹ|các mẹ|mẹ bỉm|bỉm sữa|bố mẹ|ba mẹ|bé|bé yêu|em bé|con (nhà|mình|tôi|em)|trẻ (em|nhỏ)|sơ sinh)\b", False),
    ("chuyen_gia","Chuyên gia",         r"\b(bác sĩ|bs\.?|dược sĩ|chuyên gia|viện|nghiên cứu)\b", False),
]
EMOJI_DAU = re.compile(r"^\s*([←-⇿⌀-➿⬀-⯿️‍]|[\U0001F000-\U0001FAFF])")

def goc(hook):
    h = unicodedata.normalize("NFC", hook.lower())
    a = bo_dau(h)
    tags = [k for k, _, p, asc in GOC_HOOK if re.search(p, a if asc else h)]
    if EMOJI_DAU.search(hook):
        tags.append("emoji_dau")          # "Mở bằng emoji"
    return tags or ["khang_dinh"]         # "Câu khẳng định" (no angle matched)
```

The table is a first pass, not a verdict. Read the hooks that land in `khang_dinh` (and a sample of every other angle) and fix the tag by hand when the regex is wrong. Add a word to a pattern when the same miss comes back in two runs.

**House-rule flags (run them on every hook, and copy the hits to the do-not-copy list):**
- `thuoc_tinh` (Meta personal attributes, see `${CLAUDE_PLUGIN_ROOT}/skills/noi-dung/references/carousel/meta-ads.md` §5): `\b(con bạn|bé nhà bạn|bạn đang|bạn có bị|bạn bị|mẹ đang)\b.*\?` — the viewer or their child is told they have a condition.
- `suc_khoe` (health claims): `\b(tăng đề kháng|hết biếng ăn|cao lớn|khỏi bệnh|chữa|trị|khỏe hơn sau \d+)\b`.
- `chuyen_gia` above is a flag too: "bác sĩ khuyên dùng" is allowed only with proof, so it never carries over to our copy.

## 3 · Age labels
Age = today − `start_date` (ScrapeCreators gives epoch seconds and `start_date_string`). For an ad that has stopped, use `end_date` − `start_date` and say "đã dừng".

| Label | Rule | What it means |
|---|---|---|
| `chay-ben-60` | still active **and** age ≥ 60 days | the strongest public signal: the advertiser has paid for it for two months (see `ad-ranking.md`) |
| `tren-30` | age ≥ 30 days | kept running past a month; likely profitable |
| `dang-len` | 14–29 days | gaining traction; too early to call |
| `moi-thu` | under 14 days | a new test |
| `chua-ro` | no start date | say so; never guess |

These are signals, not results. Write "likely profitable", never "proven" (${CLAUDE_PLUGIN_ROOT}/skills/nghien-cuu/SKILL.md, Meta pass step 5). A long run that has stopped is not a winner: the advertiser turned it off.

## 4 · Merge duplicate hooks
Advertisers run the same hook on many ads (new images, new placements, A/B copies).
1. Key = the hook in lower case with emoji, punctuation and repeated spaces removed.
2. Keep **one** row per key: the **longest-running** ad, so its age label shows the version that lasted. Count the copies.
3. Sort the merged rows by copies (most first), then by age (oldest first). This is Hook Lab's default "top" sort, and it agrees with `collation_count` in `ad-ranking.md`: many copies means more spend.
4. In the sheet show: hook · angle · label · copies · advertisers using it · one ad link.

## 5 · What goes in `meta-ad-library.md` §6 "Patterns"
- An angle count: for each angle, the number of merged hooks, the number of advertisers and the median age. An angle that many advertisers keep running for 30+ days is a pattern; one advertiser's one ad is not.
- The 5–10 strongest merged hooks, by the sort in §4, with their labels.
- What advertisers are testing: angles that appear mostly in `moi-thu` ads.
- The flags from §2 go to §7 "Do-not-copy list".

---
Adapted from Meta Ads Scraper (athm793/meta-ads-scraper), Copyright 2026 athm793, licensed under the Apache License, Version 2.0 (http://www.apache.org/licenses/LICENSE-2.0). Changes: Vietnamese patterns written from scratch, House-rule flags and the `chay-ben-60` label added, no code copied verbatim.
