# Học từ tracker: which hook families won and lost

The learn step of `hook-viet`. Run it before writing (a two-minute look) and whenever the owner asks "hook nào đang ăn?". It reads what was posted; it never posts or edits anything.

## 1 · Use the room's reader for the numbers
`${CLAUDE_PLUGIN_ROOT}/skills/dang-bai/references/doc-tracker.md` is the room's tracker reader. Take from it, unchanged:
- which rows count: §1, a whole number in `views_7d`, no `sale` rows, nothing younger than 7 days;
- the per-post numbers: §2, the reach index against the platform median, ER, link clicks per 1,000 views, orders;
- the ranking: §3, median reach index, then orders, then ER;
- **how much you may say**: §4, by posts with 7-day numbers on the platform:

| Posts | What you may say |
|---|---|
| < 5 | nothing yet: say how many more are needed |
| 5–9 | per post only: top and bottom posts and why |
| 10–29 | trends, "tín hiệu, chưa kết luận" |
| 30+ | patterns to act on |

A value with fewer than 3 posts is "(quá ít)".

Where this file and doc-tracker differ, doc-tracker wins. When a column it needs is missing (an inline table, an old file), say which and read what is there.

## 2 · Add the family layer
doc-tracker groups by the whole `hook_id`. Hooks learn by family, so also group the same rows by:
- the **verbal family**: the first code of `hook_id` (`hook-bank-vn.md` §0);
- the **visual family**: the second code (`hook-hinh-bank.md`).

Rank them the same way (median reach index, then orders, then ER).

A row whose `hook_id` carries no family code (V1, an old id) gets its verbal family from `hook_text`, marked `(đoán)`. Its visual family stays unknown unless `notes` names it.

## 3 · What to take into the next hooks
- **Families:** prefer the leading families for this platform. Keep at least one untested family in every batch, so the bank keeps learning.
- **A lagging family** is a reason to switch family, not to rephrase the same hook (`hook-bank-vn.md` §1).
- **Copy a winner's pattern** (family, shot type, timing) on a new product. Never copy its words or footage (House rule 6).
- **Scorecard rule 12** (differ from the last 3 hooks) is about the words and the idea. Reusing a winning family with a new line and a new idea is fine and scores 2. Repeating its idea or sentence shape scores 1. Near-identical scores 0.
- **Weak results:** read them with `cham-diem.md` §6. Scroll-past points at the first shot, early drop at the on-ramp, views without buying at the angle.

## 4 · Output in hooks.md
One line under the header ("Bài học từ tracker: …"), then this short block (Vietnamese):
```
Bài học từ tracker (<platform>, <n> bài có số 7 ngày, tới <ngày>; mức nói được: <theo doc-tracker §4>):
- Họ lời dẫn đầu: <họ> (n=<n>, index <x>, <đơn> đơn) · Họ hình dẫn đầu: <họ>
- Họ đang yếu: <họ> (n=<n>)
- 3 hook gần nhất: "<…>", "<…>", "<…>"
- Áp dụng lần này: ưu tiên <họ>, tránh <ý/khuôn>, thử họ mới <họ>
```
No tracker file, or fewer than 5 rows with numbers: write "Chưa đủ dữ liệu tracker cho <platform> (<n> bài); chọn họ theo mục tiêu (hook-bank-vn §1)" and go on.

**Outside phong-studio** (no doc-tracker): count a family as winning when its posts' `views_7d` are at least 2× the platform median and it has a buying signal (link clicks or orders above the median). This is the winner rule of `dang-bai/references/nen-tang/lich-dang.md`. Keep the same caution about small samples.
