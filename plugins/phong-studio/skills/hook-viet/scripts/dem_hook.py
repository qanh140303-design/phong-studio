#!/usr/bin/env python3
"""Count and gate hook lines for hook-viet (stdlib only, no network).

Usage:
  python -X utf8 dem_hook.py <kol|gon|review> "<lời nói>" ["<chữ trên màn hình>"]
  python -X utf8 dem_hook.py --tsv hooks.tsv      (one hook per line: mode<TAB>lời nói<TAB>chữ; '#' lines skipped)

Counting rule (same as the room's kiem-tra-noi-dung.py): text is NFC; [audio tags] and (notes) are not spoken;
one space-separated word is one tiếng; tokens made only of punctuation don't count.
Limits: KOL spoken line PASS <= 20 tiếng, WARN 21-24, FAIL > 24 (kol.py warns over 24).
Gọn and review spoken hook FAIL > 12 tiếng (the room's "12 words": one space-separated word = one tiếng).
On-screen hook FAIL > 7 words. Digits in a spoken line FAIL
(numbers are written as words in the voice, digits on screen).
Word lists: hard claim words and label lines from quy-tac-nha (House rules 1, 3, 4); ad words from loi-noi-viet
section A1 (copied 2026-12-02; that skill wins if they differ). A machine check never replaces reading the line.
Exit code 1 when any FAIL.
"""
import re
import sys
import unicodedata

KOL_PASS, KOL_MAX, SPOKEN_MAX, SCREEN_MAX = 20, 24, 12, 7

HARD = ["100%", "100 %", "tốt nhất", "chữa", "khỏi bệnh", "duy nhất", "số một", "số 1", "nhất thị trường",
        "cam kết hiệu quả", "trị dứt"]
LABELS = ["#quangcao", "quảng cáo", "tiếp thị liên kết", "sử dụng ai", "nội dung ai"]
ATTRIBUTE = ["bạn bị", "bạn đang bị", "con bạn", "bạn có bị"]
# Words that often mean a first-person use or result, or a body effect (gates G2 and G5). WARN only: a review
# line may be backed by the owner's notes, and "mình ăn sáng" can be harmless. Read the line against the gate.
RESULT_HINTS = ["mình dùng", "mình uống", "mình ăn", "em dùng", "em uống", "em ăn", "đã dùng", "dùng thử", "uống thử",
                "ăn thử", "nếm", "sau khi dùng", "sau khi uống", "thấy khác", "khác hẳn", "chưa đói", "no lâu",
                "đẹp da", "giảm cân", "tăng cân", "hết mụn", "ngủ ngon", "khỏe hơn", "khoẻ hơn", "đỡ mệt", "tốt cho"]
AD_WORDS = ["tuy nhiên", "bên cạnh đó", "ngoài ra", "do đó", "vì vậy", "đặc biệt", "không chỉ", "giúp bạn",
            "mang lại", "trải nghiệm", "giải pháp", "hoàn hảo", "tối ưu", "nâng tầm", "đồng hành", "hãy",
            "đừng bỏ lỡ", "nhanh tay", "chỉ với", "siêu phẩm", "thần thánh", "giá sốc", "bạn có biết"]


def norm(s):
    return unicodedata.normalize("NFC", s or "").strip()


def spoken_text(s):
    return re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", norm(s))


def tokens(s):
    return [t for t in s.split() if re.search(r"\w", t)]


def has(text, phrase):
    return re.search(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", text.lower()) is not None


def check(mode, spoken, screen=""):
    mode = mode.strip().lower()
    out, fail = [], False

    def line(status, msg):
        nonlocal fail
        fail = fail or status == "FAIL"
        out.append(f"  {status:4} {msg}")

    if mode not in ("kol", "gon", "review"):
        line("FAIL", f"unknown mode '{mode}' (kol, gon or review)")
        return out, True
    sp = spoken_text(spoken)
    n = len(tokens(sp))
    if mode == "kol":
        st = "PASS" if n <= KOL_PASS else ("WARN" if n <= KOL_MAX else "FAIL")
        line(st, f"lời nói: {n} tiếng (KOL: tốt nhất <= {KOL_PASS}, tối đa {KOL_MAX})")
    else:
        line("PASS" if n <= SPOKEN_MAX else "FAIL", f"lời nói: {n} tiếng (tối đa {SPOKEN_MAX})")
    digits = re.findall(r"\d+", sp)
    if digits:
        line("FAIL", f"số viết bằng chữ số trong lời nói: {', '.join(digits)} (viết thành chữ)")
    if screen:
        m = len(tokens(norm(screen)))
        line("PASS" if m <= SCREEN_MAX else "FAIL", f"chữ trên màn hình: {m} từ (tối đa {SCREEN_MAX})")
    both = f"{sp} {norm(screen)}"
    for p in HARD:
        if has(both, p):
            line("FAIL", f"từ cấm theo Quy tắc nhà 1: '{p}' (chỉ khi có giấy tờ pháp lý của hãng)")
    for p in LABELS:
        if has(both, p):
            line("FAIL", f"nhãn quảng cáo/AI trong hook: '{p}' (owner tự gắn khi đăng)")
    for p in ATTRIBUTE:
        if has(both, p):
            line("FAIL", f"gọi tên tình trạng của người xem: '{p}' (nói khoảnh khắc, không nói bệnh)")
    hint = [p for p in RESULT_HINTS if has(both, p)]
    if hint:
        why = "đối chiếu ghi chú của owner" if mode == "review" else "giọng AI/KOL không được nhận đã dùng hay có kết quả"
        line("WARN", f"có thể là trải nghiệm/kết quả hoặc tác dụng lên cơ thể (G2, G5): {', '.join(hint)} ({why})")
    ad = [p for p in AD_WORDS if has(both, p)]
    if ad:
        line("WARN", f"từ quảng cáo/văn viết (loi-noi-viet A1): {', '.join(ad)}")
    if has(sp, "bạn"):
        line("WARN", "xưng 'bạn' (loi-noi-viet A4: gọi như persona thật nói)")
    return out, fail


def main(argv):
    rows = []
    if len(argv) >= 2 and argv[0] == "--tsv":
        with open(argv[1], encoding="utf-8") as f:
            for raw in f:
                if not raw.strip() or raw.lstrip().startswith("#"):
                    continue
                parts = raw.rstrip("\n").split("\t")
                rows.append((parts + ["", ""])[:3])
    elif len(argv) >= 2:
        rows.append((argv + [""])[:3])
    else:
        print(__doc__)
        return 2
    any_fail = False
    for i, (mode, spoken, screen) in enumerate(rows, 1):
        out, fail = check(mode, spoken, screen)
        any_fail = any_fail or fail
        print(f"#{i} [{mode}] {norm(spoken)}" + (f"  |  chữ: {norm(screen)}" if screen else ""))
        print("\n".join(out))
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
