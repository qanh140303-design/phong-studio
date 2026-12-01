#!/usr/bin/env python3
"""One shared counter for Content writers, reviewers and fixers (speed-up, 2026-10-20).

Run it as:  python -X utf8 $S/content/kiem-tra-noi-dung.py <caption|script|must> <file> [options]   ($S = <plugin>/scripts)
       or:  python -X utf8 $S/content/kiem-tra-noi-dung.py khop <caption.md> <script.md> --platform <p> [--brief <brief.md>]
Writers fix every FAIL before they return; reviewers report its numbers but still read and judge every line.

COUNTING RULE (each platform manual's own method; change it here, nowhere else)
- Text is normalised to NFC first. Captions are the fenced blocks under a "caption" label or heading.
- Characters = Unicode code points, line breaks included (the count without line breaks is shown too).
  TikTok: 100-300 characters including hashtags and emoji.
  Threads: each emoji counts 2, the topic tag adds its length + 1, and a post or reply FAILs above 490
  (500 minus 10 of headroom). Only the main post carries the topic.
- Words = space-separated tokens, hashtags and emoji included. Facebook 80-200, Instagram 50-150.
- Before the cut (Facebook "Xem thêm", Instagram "… thêm"): the first ~125 characters hold the hook and the main
  keyword (pass --keyword).
- Labels (owner decision, 26/10/2026): a caption carries NO ad or AI label ("#QuangCao · Link tiếp thị liên kết",
  "Quảng cáo · Link tiếp thị liên kết", "Nội dung có sử dụng AI"): the owner adds them when posting. One is a FAIL.
- Syllables (tiếng): one space-separated word is one tiếng. [audio tags] and (notes in brackets) are not spoken.
  Digits FAIL in a voiceover, because voiceover numbers are written as words. An all-caps Latin word is read by
  its Vietnamese letter names (WHO = vê kép hát ô = 4, BMI = bê em i = 3) and listed for the writer to confirm;
  the checker never changes it.
- Pace = the net speech rate in tiếng per second, pauses NOT included (they are added separately): --pace, else
  the store's approved voice in <workspace>/giong-doc.md (its row's "time scripts at about N/s" value, else
  the low end of a measured range, else a single "N tiếng/s"; --store picks the row), else 3.7 for ElevenLabs v3 Vietnamese (measured 3.6-3.9 on 20/10/2026). A voice whose pace was never
  measured also uses 3.7 until Agent 3 measures it. Written pauses ("ngừng 0,4 s") count as written; a sound tag
  such as [sighs] or [laughs softly] counts about 0.4 s.
- A beat FAILs above 5 tiếng/s. Hook: the spoken line FAILs above 12 words; 12 words or fewer but over 12 tiếng
  only because of letter-name acronyms (WHO) is a WARN for the writer to confirm. On-screen hook at most 7 words.
- must: --where names exactly the places the manual requires for that line (default any), e.g. --where screen
  for "Bé mẫu minh họa". A line is never added to the voiceover just to clear a FAIL.
- On-screen chunks: at most 45 characters (Instagram, TikTok), 40 (Facebook), 36 (Threads), or --chunk N.
  A mandatory verbatim line (disclaimer, disclosure, "Bé mẫu minh họa", the offer) that is too long is split across
  chunks: never shortened or reworded. Dashes used as connectors (" - ", " – ") are a WARN.
- Video length: TikTok 20-35 s, Instagram 15-30 s, Facebook 20-40 s, Threads 15-30 s.
- Part A options (units named like FB2-A) are SHORT outlines: no delivery notes. Their per-beat rate, hook and
  chunk checks still run, but "the voice fits" and "length" are WARN, because pauses are only added in the final
  post. A Delivery column inside an option is a WARN (delivery notes belong to the one chosen final post).
  The final post is checked fully: every voiced row needs a non-empty delivery note (FAIL if missing).

Exit code 1 when anything FAILs, else 0.
"""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PLATFORMS = ("facebook", "instagram", "tiktok", "threads")
NAME = {"facebook": "Facebook", "instagram": "Instagram", "tiktok": "TikTok", "threads": "Threads"}
PREFIX = {"FB": "facebook", "IG": "instagram", "TT": "tiktok", "TH": "threads"}
CHUNK_LIMIT = {"facebook": 40, "instagram": 45, "tiktok": 45, "threads": 36}
LENGTH_S = {"facebook": (20, 40), "instagram": (15, 30), "tiktok": (20, 35), "threads": (15, 30)}
LABEL = "#QuangCao · Link tiếp thị liên kết"
THREADS_LABEL = "Quảng cáo · Link tiếp thị liên kết"
# Owner decision (26/10/2026): these never appear in a delivered caption; the owner adds the labels when posting.
NO_LABELS = (LABEL, THREADS_LABEL, "#QuangCao", "Nội dung có sử dụng AI", "Video có sử dụng AI")


def label_check(rep, text):
    found = [x for x in NO_LABELS if x.lower() in text.lower()]
    rep.line("FAIL" if found else "PASS", f"no ad or AI label (owner, 26/10/2026){': found ' + ', '.join(dict.fromkeys(found)) if found else ''}")
DEFAULT_PACE = 3.7
PRECUT = 125
THREADS_MAX = 490
HOOK_TIENG = 12
HOOK_SCREEN_WORDS = 7
MAX_RATE = 5.0
SOUND_TAG_S = 0.4
SOUND_TAGS = re.compile(r"\[(sighs?|laughs?[^\]]*|chuckles?|exhales?|inhales?|gasps?|breathes?|pauses?|pause)\]", re.I)
LETTER_SYL = {"W": 2}  # W = "vê kép"; every other letter name is one tiếng (bê, xê, đê, hát, ô, em, i, ...)
OPTION_RE = re.compile(r"^([A-Z]{2})\d+[A-Za-z]?-[A-C]\b")
QUOTE_RE = re.compile(r"[\"“]([^\"”]+)[\"”]")
PUNCT = "\"'“”‘’.,;:!?…()[]{}«»<>*`_~/\\|—–-·•"


def nfc(s):
    return unicodedata.normalize("NFC", s)


def win_path(p):
    m = re.match(r"^/([a-zA-Z])/(.*)$", p)
    if m and sys.platform.startswith("win"):
        return f"{m.group(1).upper()}:/{m.group(2)}"
    return p


# ---------------------------------------------------------------- results
class Report:
    def __init__(self):
        self.fails = 0
        self.warns = 0

    def line(self, status, text, indent="  "):
        if status == "FAIL":
            self.fails += 1
        elif status == "WARN":
            self.warns += 1
        print(f"{indent}{status:<5} {text}")

    def info(self, text, indent="  "):
        print(f"{indent}{text}")


# ---------------------------------------------------------------- counting
def is_emoji_cp(cp):
    return (
        0x1F000 <= cp <= 0x1FAFF
        or 0x2600 <= cp <= 0x27BF
        or 0x2B00 <= cp <= 0x2BFF
        or 0x2300 <= cp <= 0x23FF
        or cp in (0x3030, 0x303D, 0x3297, 0x3299)
    )


def emoji_spans(s):
    spans, i, n = [], 0, len(s)
    while i < n:
        cp = ord(s[i])
        if not is_emoji_cp(cp):
            i += 1
            continue
        j = i + 1
        if 0x1F1E6 <= cp <= 0x1F1FF and j < n and 0x1F1E6 <= ord(s[j]) <= 0x1F1FF:
            j += 1
        while j < n:
            c = ord(s[j])
            if c in (0xFE0F, 0xFE0E, 0x20E3) or 0x1F3FB <= c <= 0x1F3FF or 0xE0020 <= c <= 0xE007F:
                j += 1
            elif c == 0x200D and j + 1 < n and is_emoji_cp(ord(s[j + 1])):
                j += 2
            else:
                break
        spans.append((i, j))
        i = j
    return spans


def threads_len(s):
    spans = emoji_spans(s)
    return len(s) - sum(b - a for a, b in spans) + 2 * len(spans)


def hashtags(s):
    return re.findall(r"(?<![\w&/])#[^\s#]+", s)


def clean_spoken(s):
    s = re.sub(r"\[[^\]]*\]", " ", s)
    s = re.sub(r"\([^)]*\)", " ", s)
    s = s.replace("`", " ").replace("*", " ")
    return nfc(s)


def tieng(s):
    """(words, tiếng, acronyms, digit tokens) for a spoken line."""
    words, syl, acronyms, digits = 0, 0, [], []
    for tok in clean_spoken(s).split():
        core = tok.strip(PUNCT)
        if not core or not any(ch.isalnum() for ch in core):
            continue
        words += 1
        if any(ch.isdigit() for ch in core) or "%" in tok:
            digits.append(core)
        if len(core) >= 2 and core.isascii() and core.isalpha() and core.isupper():
            n = sum(LETTER_SYL.get(ch, 1) for ch in core)
            acronyms.append(f"{core} = {n}")
            syl += n
        else:
            syl += 1
    return words, syl, acronyms, digits


def connector_dash(s):
    return bool(re.search(r"\w\s[-–—]\s\w", s))


# ---------------------------------------------------------------- document model
class Doc:
    def __init__(self, path):
        self.path = path
        self.lines = nfc(Path(win_path(path)).read_text(encoding="utf-8")).replace("\r\n", "\n").split("\n")
        self.in_code = self._code_mask()
        self.units = self._units()
        self.blocks = self._blocks()
        self.tables = self._tables()

    def _code_mask(self):
        mask, inside = [], False
        for ln in self.lines:
            fence = ln.lstrip().startswith("```")
            mask.append(inside or fence)
            if fence:
                inside = not inside
        return mask

    def _units(self):
        """Each line's unit: an option (### FB1-A · ...) or else the H2 section it sits in."""
        unit, h2, opt = [], "(top)", None
        for k, ln in enumerate(self.lines):
            m = None if self.in_code[k] else re.match(r"^(#{1,6})\s+(.*)$", ln)
            if m:
                level, text = len(m.group(1)), m.group(2).strip()
                if level <= 2:
                    h2, opt = text, None
                elif OPTION_RE.match(text):
                    opt = text
            unit.append(opt or h2)
        return unit

    def _label(self, i):
        """The nearest heading or bold label above line i, and the nearest non-empty line above it."""
        label, desc = "", ""
        for k in range(i - 1, -1, -1):
            t = self.lines[k].strip()
            if not t or self.in_code[k]:
                continue
            if not desc:
                desc = t
            if t.startswith("#") or t.startswith("**") or t.startswith("- **"):
                label = t
                break
        return label, desc

    def _blocks(self):
        out, i, n = [], 0, len(self.lines)
        while i < n:
            if self.lines[i].lstrip().startswith("```"):
                j = i + 1
                while j < n and not self.lines[j].lstrip().startswith("```"):
                    j += 1
                label, desc = self._label(i)
                out.append({"start": i + 1, "text": "\n".join(self.lines[i + 1 : j]), "label": label, "desc": desc, "unit": self.units[i]})
                i = j + 1
            else:
                i += 1
        return out

    def _tables(self):
        out, i, n = [], 0, len(self.lines)
        while i < n:
            if not self.in_code[i] and self.lines[i].lstrip().startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:|-]+\|\s*$", self.lines[i + 1]):
                head = split_row(self.lines[i])
                rows, j = [], i + 2
                while j < n and self.lines[j].lstrip().startswith("|"):
                    rows.append((j + 1, split_row(self.lines[j])))
                    j += 1
                out.append({"start": i + 1, "head": head, "rows": rows, "unit": self.units[i]})
                i = j
            else:
                i += 1
        return out

    def unit_platform(self, unit, default):
        m = OPTION_RE.match(unit)
        if m and m.group(1) in PREFIX:
            return PREFIX[m.group(1)]
        low = unit.lower()
        for p in PLATFORMS:
            if p in low:
                return p
        return default

    def unit_text(self, unit):
        return "\n".join(ln for ln, u in zip(self.lines, self.units) if u == unit)

    def unit_lines(self, unit):
        return [(k + 1, ln) for k, (ln, u) in enumerate(zip(self.lines, self.units)) if u == unit]


def split_row(line):
    cells = line.strip()
    if cells.startswith("|"):
        cells = cells[1:]
    if cells.endswith("|"):
        cells = cells[:-1]
    return [c.strip() for c in cells.split("|")]


def strip_md(s):
    return nfc(re.sub(r"\s+", " ", s.replace("`", "").replace("**", "").replace("*", ""))).strip()


# ---------------------------------------------------------------- columns
def find_cols(head):
    cols = {}
    for k, h in enumerate(head):
        low = strip_md(h).lower()
        if re.match(r"^(time|giây|thời gian|thoi gian|t \(s\))", low) and "time" not in cols:
            cols["time"] = k
        elif ("chữ" in low and "lời" in low) or ("screen" in low and ("voice" in low or re.search(r"\bvo\b", low))):
            cols["combined"] = k
        elif ("voiceover" in low or "lời đọc" in low or "lời thoại" in low or low == "vo" or low.startswith("vo ") or low == "lời") and "voice" not in cols:
            cols["voice"] = k
        elif ("on-screen" in low or "chữ trên màn hình" in low or "chữ màn hình" in low or "onscreen" in low) and "screen" not in cols:
            cols["screen"] = k
        elif ("delivery" in low or "cách đọc" in low or low.startswith("note")) and "delivery" not in cols:
            cols["delivery"] = k
        elif low.startswith("beat") and "beat" not in cols:
            cols["beat"] = k
    return cols


def parse_time(cell):
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*s?\s*[-–—]\s*(\d+(?:[.,]\d+)?)", cell)
    if not m:
        return None
    a, b = (float(x.replace(",", ".")) for x in m.groups())
    return (a, b) if b > a else None


def screen_chunks(cell):
    ticks = re.findall(r"`([^`]+)`", cell)
    if ticks:
        return [nfc(t.strip()) for t in ticks if t.strip()]
    txt = strip_md(cell)
    return [c.strip() for c in re.split(r"\s+/\s+", txt) if c.strip()] if txt else []


def combined_parts(cell):
    """Part A beats column '"<screen>" · "<voice>"': (screen chunks, voice line)."""
    quotes = [nfc(q.strip()) for q in QUOTE_RE.findall(cell)]
    if len(quotes) >= 2:
        return quotes[:-1], quotes[-1]
    if len(quotes) == 1:
        return quotes, ""
    return [], ""


def pauses_in(text):
    """Written pauses ("ngừng 0,4 s", "im 0,8 s") up to 3 s each, outside (notes in brackets), and sound tags."""
    tags = len(SOUND_TAGS.findall(text))
    text = re.sub(r"\([^)]*\)", " ", text)
    total = 0.0
    for m in re.finditer(r"\b(ngừng|nghỉ|ngắt|dừng|giữ|lặng|im|chờ|pause)\b[^\d.;|]{0,12}?(\d+(?:[.,]\d+)?)\s*s\b", text, re.I):
        v = float(m.group(2).replace(",", "."))
        if v <= 3.0:
            total += v
    return total, tags


# ---------------------------------------------------------------- pace
PACE_UNIT = r"(?:tiếng|syllables?|âm tiết)"
NUM = r"(\d+(?:[.,]\d+)?)"


def row_pace(ln):
    """The pace a giong-doc.md row gives (verify fix, 2026-10-20): the 'time scripts at about N/s' value first;
    else the low end of a measured range, since a slower pace times scripts longer and so never overruns;
    else a single 'N tiếng/s' value. None when the row gives no pace."""
    f = lambda x: float(x.replace(",", "."))
    m = re.search(r"(?:at about|about|khoảng|tầm)\s*" + NUM + r"\s*(?:" + PACE_UNIT + r")?\s*/\s*s\b", ln, re.I)
    if m:
        return f(m.group(1))
    m = re.search(NUM + r"\s*[–-]\s*" + NUM + r"\s*(?:" + PACE_UNIT + r")?\s*/\s*s\b", ln, re.I)
    if m:
        return min(f(m.group(1)), f(m.group(2)))
    m = re.search(NUM + r"\s*" + PACE_UNIT + r"\s*/\s*s\b", ln, re.I)
    return f(m.group(1)) if m else None


def voice_pace(args):
    if args.pace:
        return args.pace, f"--pace {args.pace}"
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "common"))
    import phong_paths as PP
    lib = Path(PP.ws("giong-doc.md"))
    found = []
    if lib.exists():
        for ln in lib.read_text(encoding="utf-8").split("\n"):
            if not ln.lstrip().startswith("|") or re.match(r"^\s*\|[\s:|-]+\|\s*$", ln):
                continue
            v = row_pace(ln)
            if v and (not args.store or args.store.lower() in ln.lower()):
                found.append((v, ln.split("|")[1].strip()))
    if len(found) == 1:
        return found[0][0], f"the approved voice in giong-doc.md ({found[0][1]})"
    if len(found) > 1:
        return DEFAULT_PACE, f"default {DEFAULT_PACE} (several voices in giong-doc.md: pass --store or --pace)"
    return DEFAULT_PACE, f"default {DEFAULT_PACE} tiếng/s (ElevenLabs v3 Vietnamese, measured 3.6-3.9 on 20/10/2026; no measured voice in giong-doc.md)"


# ---------------------------------------------------------------- caption
def is_caption_block(b, heading, platform, own_platform=True):
    """own_platform: the block's unit names its platform (an option ID or a platform section), so Threads
    replies count as posts there; in a shared section only a block labelled "caption" counts."""
    label, desc = b["label"].lower(), b["desc"].lower()
    if heading:
        return heading in label
    if re.search(r"ghim|pinned|\bdm\b|tin nhắn|template", label) and "caption" not in label:
        return False
    if "caption" in label:
        return not re.search(r"comment ghim|bình luận ghim|pinned|\bdm\b", desc)
    if own_platform and platform == "threads" and re.search(r"reply|trả lời|bài chính|chuỗi|post", label + " " + desc):
        return True
    return False


def cmd_caption(args):
    doc, rep = Doc(args.file), Report()
    heading = args.heading.lstrip("#").strip().lower() if args.heading else None
    print(f"caption · {args.file}")
    print("rule: NFC; characters include line breaks; words = space-separated tokens; Threads: emoji = 2, + topic and 1, FAIL above 490")
    seen = {}
    for b in doc.blocks:
        own = doc.unit_platform(b["unit"], None)
        pl = own or args.platform
        if pl not in PLATFORMS or (args.platform and pl != args.platform) or not is_caption_block(b, heading, pl, own is not None):
            continue
        n_in_unit = seen.get(b["unit"], 0)
        seen[b["unit"]] = n_in_unit + 1
        text = b["text"].strip("\n")
        chars, flat = len(text), len(text.replace("\n", ""))
        words, tags, emo = len(text.split()), hashtags(text), len(emoji_spans(text))
        first = text.split("\n")[0] if text else ""
        kind = "reply" if pl == "threads" and n_in_unit > 0 else "caption"
        print(f"\n{b['unit']} · {kind} (line {b['start']}) · {NAME[pl]}")
        rep.info(f"characters {chars} (with line breaks) · {flat} without · words {words} · hashtags {len(tags)} · emoji {emo} · first line {len(first)}")
        if pl == "tiktok":
            rep.line("PASS" if 100 <= chars <= 300 else "FAIL", f"length {chars} (TikTok 100-300 characters, hashtags and emoji included)")
            rep.line("FAIL" if len(tags) > 5 else ("WARN" if len(tags) < 3 else "PASS"), f"hashtags {len(tags)} (TikTok 3-5; it caps a post at 5)")
            label_check(rep, text)
        elif pl in ("facebook", "instagram"):
            lo, hi = (80, 200) if pl == "facebook" else (50, 150)
            rep.line("PASS" if lo <= words <= hi else "FAIL", f"words {words} ({NAME[pl]} {lo}-{hi}, hashtags included)")
            window = text[:PRECUT]
            label_check(rep, text)
            if args.keyword:
                rep.line("PASS" if nfc(args.keyword).lower() in window.lower() else "FAIL", f'keyword "{args.keyword}" in the first {PRECUT} characters')
            ht = (2, 4) if pl == "facebook" else (3, 5)
            rep.line("PASS" if ht[0] <= len(tags) <= ht[1] else "WARN", f"hashtags {len(tags)} ({NAME[pl]} {ht[0]}-{ht[1]})")
        else:  # threads
            topic = None
            if kind == "caption":
                topic = args.topic
                if topic is None:
                    m = re.search(r"[Tt]opic(?:\s+tag)?\s*:?\s*[\"“]([^\"”\n]{1,40})[\"”]", doc.unit_text(b["unit"]))
                    topic = m.group(1) if m else None
            tl = threads_len(text)
            total = tl + (len(topic) + 1 if topic else 0)
            note = f' + topic "{topic}" {len(topic)} + 1' if topic else ""
            rep.info(f"Threads count {tl} (emoji = 2){note} = {total} / 500")
            rep.line("PASS" if total <= THREADS_MAX else "FAIL", f"{total} ≤ {THREADS_MAX} (500 with at least 10 characters of headroom)")
            if kind == "caption" and topic is None:
                rep.line("WARN", "topic tag unknown: pass --topic '<tag>' (it adds its length + 1)")
            if tags:
                rep.line("WARN", f"'#' in a Threads post ({', '.join(tags)}): it uses up the post's one topic tag")
            label_check(rep, text)
        if emo and not (2 <= emo <= 5) and pl != "threads":
            rep.line("WARN", f"emoji {emo} (keep 2-5 purposeful ones)")
        if connector_dash(text):
            rep.line("WARN", "a dash used as a connector")
    if not seen:
        print("\nNo caption blocks found (a fenced block under a heading or bold label that says 'caption'). Use --heading.")
        return 1
    print(f"\nResult: {rep.fails} FAIL · {rep.warns} WARN")
    return 1 if rep.fails else 0


# ---------------------------------------------------------------- script
def hook_lines(doc, unit):
    spoken, screen = [], []
    for no, ln in doc.unit_lines(unit):
        t = ln.strip()
        m = re.match(r"^-\s*\*(Lời|Spoken)[^*]*\*\s*:?\s*(.*)$", t, re.I)
        if m:
            q = QUOTE_RE.search(m.group(2))
            if q:
                spoken.append((no, q.group(1)))
        m = re.match(r"^-\s*\*(Chữ trên màn hình|On-screen)[^*]*\*\s*:?\s*(.*)$", t, re.I)
        if m:
            q = QUOTE_RE.search(m.group(2))
            if q:
                screen.append((no, q.group(1)))
    return spoken, screen


def cmd_script(args):
    doc, rep = Doc(args.file), Report()
    pace, pace_src = voice_pace(args)
    print(f"script · {args.file}")
    print(f"pace {pace} tiếng/s net of pauses: {pace_src}")
    units_done = set()
    any_table = False
    for t in doc.tables:
        cols = find_cols(t["head"])
        if "time" not in cols or not ({"voice", "combined"} & set(cols)):
            continue
        unit = t["unit"]
        pl = doc.unit_platform(unit, args.platform)
        if args.platform and pl != args.platform:
            continue
        any_table = True
        limit = args.chunk or CHUNK_LIMIT.get(pl, 45)
        is_opt = bool(OPTION_RE.match(unit))
        soft = "WARN" if is_opt else "FAIL"
        if is_opt and "delivery" in cols:
            rep.line("WARN", "delivery column in an option: Part A options are short outlines; delivery notes go in the final post only")
        print(f"\n{unit} · {'script' if 'voice' in cols else 'beats'} table (line {t['start']}){' · ' + NAME[pl] if pl else ''}")
        if unit not in units_done:
            units_done.add(unit)
            spoken, screen = hook_lines(doc, unit)
            for no, s in spoken:
                w, syl, ac, dg = tieng(s)
                extra = f" ({'; '.join(ac)}: confirm)" if ac else ""
                st = "FAIL" if w > HOOK_TIENG else ("WARN" if syl > HOOK_TIENG else "PASS")
                why = "; over only through letter-name acronyms: confirm it still lands" if st == "WARN" else ""
                rep.line(st, f'hook spoken line (line {no}): {w} words, {syl} tiếng{extra} (at most {HOOK_TIENG} words{why})')
                if dg:
                    rep.line("FAIL", f"digits in the spoken hook: {', '.join(dg)} (write numbers as words)")
            for no, s in screen:
                w = len(s.split())
                rep.line("FAIL" if w > HOOK_SCREEN_WORDS else "PASS", f'hook on screen (line {no}): {w} words (at most {HOOK_SCREEN_WORDS})')
        total_syl, speech_end, written_pause, tags, hook_syl, hook_w, hook_text = 0, 0.0, 0.0, 0, 0, 0, []
        start_min = None
        for no, row in t["rows"]:
            cell = lambda key: row[cols[key]] if key in cols and cols[key] < len(row) else ""
            span = parse_time(cell("time"))
            if "voice" in cols:
                voice = strip_md(cell("voice"))
                chunks = screen_chunks(cell("screen")) if "screen" in cols else []
            else:
                chunks, voice = combined_parts(cell("combined"))
            w, syl, ac, dg = tieng(voice)
            total_syl += syl
            note = cell("delivery")
            if not is_opt and "voice" in cols and strip_md(cell("voice")) and not strip_md(note).strip("-– "):
                rep.line("FAIL", f"line {no}: voiceover row has no delivery note (the final post needs one for every voiced line)")
            p, tg = pauses_in(note + " " + cell("voice" if "voice" in cols else "combined"))
            written_pause += p
            tags += tg
            beat = strip_md(cell("beat")) if "beat" in cols else ""
            if "hook" in beat.lower():
                hook_syl += syl
                hook_w += w
                hook_text.append(voice)
            if span:
                start_min = span[0] if start_min is None else min(start_min, span[0])
                speech_end = max(speech_end, span[1])
                dur = span[1] - span[0]
                rate = syl / dur if dur else 0
                status = "FAIL" if rate > MAX_RATE else "PASS"
                acn = f" ({'; '.join(ac)}: confirm)" if ac else ""
                rep.line(status, f"{span[0]:g}-{span[1]:g} s {beat[:12]:<12} {syl:>3} tiếng / {dur:.1f} s = {rate:.1f} tiếng/s{acn}")
            elif voice:
                rep.line("WARN", f"line {no}: no time range, {syl} tiếng not timed")
            if dg:
                rep.line("FAIL", f"line {no}: digits in the voiceover: {', '.join(dg)} (write numbers as words)")
            if voice and connector_dash(voice):
                rep.line("WARN", f"line {no}: a dash used as a connector in the voiceover")
            for c in chunks:
                if len(c) > limit:
                    rep.line("FAIL", f'line {no}: on-screen chunk {len(c)} > {limit} characters: "{c}". If it is a mandatory verbatim line, split it across chunks; never shorten or reword it')
                if connector_dash(c):
                    rep.line("WARN", f'line {no}: a dash used as a connector on screen: "{c}"')
        if "voice" in cols and hook_text:
            st = "FAIL" if hook_w > HOOK_TIENG else ("WARN" if hook_syl > HOOK_TIENG else "PASS")
            why = "; over only through letter-name acronyms: confirm it still lands" if st == "WARN" else ""
            rep.line(st, f"hook voiceover {hook_w} words, {hook_syl} tiếng (at most {HOOK_TIENG} words{why})")
        length = speech_end - (start_min or 0)
        speech = total_syl / pace
        pauses = written_pause + tags * SOUND_TAG_S
        need = speech + pauses
        rep.info(f"total {total_syl} tiếng → {speech:.1f} s of speech at {pace} tiếng/s, + {written_pause:.1f} s written pauses + {tags} sound tag(s) × {SOUND_TAG_S} s = {need:.1f} s; the table runs {length:.1f} s")
        if length:
            rep.line("PASS" if need <= length + 0.05 else soft, f"the voice fits the table ({need:.1f} s needed, {length:.1f} s planned)")
        if pl in LENGTH_S:
            lo, hi = LENGTH_S[pl]
            rep.line("PASS" if lo <= length <= hi else soft, f"length {length:.1f} s ({NAME[pl]} {lo}-{hi} s)")
            if need > hi:
                rep.line(soft, f"at the voice's real pace the video needs {need:.1f} s, over {NAME[pl]}'s {hi} s: cut words now, not after the voice is made")
    if not any_table:
        print("\nNo table with a Time column and a Voiceover (or 'Chữ trên màn hình · lời') column.")
        return 1
    print(f"\nResult: {rep.fails} FAIL · {rep.warns} WARN")
    return 1 if rep.fails else 0


# ---------------------------------------------------------------- must
def loose(s):
    s = nfc(s).lower().replace("“", '"').replace("”", '"')
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm(s):
    s = nfc(s).replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'").replace("`", "").replace("**", "")
    return re.sub(r"\s+", " ", s).strip()


def places(doc, unit, platform):
    caption, pinned, voice, screen = [], [], [], []
    for b in doc.blocks:
        if b["unit"] != unit:
            continue
        lab = (b["label"] + " " + b["desc"]).lower()
        if is_caption_block(b, None, platform, doc.unit_platform(unit, None) is not None) and not re.search(r"reply|trả lời", b["desc"].lower()):
            caption.append(b["text"])
        if re.search(r"ghim|pinned|reply|trả lời|bình luận", lab):
            pinned.append(b["text"])
    for t in doc.tables:
        if t["unit"] != unit:
            continue
        cols = find_cols(t["head"])
        for _, row in t["rows"]:
            cell = lambda key: row[cols[key]] if key in cols and cols[key] < len(row) else ""
            if "voice" in cols:
                voice.append(clean_spoken(strip_md(cell("voice"))))
                screen.extend(screen_chunks(cell("screen")))
            elif "combined" in cols:
                sc, vo = combined_parts(cell("combined"))
                screen.extend(sc)
                voice.append(vo)
    spoken, on_screen = hook_lines(doc, unit)
    voice = [s for _, s in spoken] + voice
    screen = [s for _, s in on_screen] + screen
    return {"caption": "\n".join(caption), "voiceover": " ".join(voice), "screen": " ".join(screen), "pinned": "\n".join(pinned), "any": doc.unit_text(unit)}


def cmd_must(args):
    doc, rep = Doc(args.file), Report()
    wanted = [w.strip() for w in args.where.split(",")]
    print(f'must · {args.file}\nline: "{args.text}" · looked for in: {", ".join(wanted)} (exact after NFC and spacing; a match that differs only in punctuation or case is a WARN)')
    units = []
    for u in doc.units:
        if u not in units and (OPTION_RE.match(u) or any(p in u.lower() for p in PLATFORMS)):
            units.append(u)
    if not units:
        units = [u for u in dict.fromkeys(doc.units)]
    target, target_loose = norm(args.text), loose(args.text)
    for u in units:
        own = doc.unit_platform(u, None)
        if args.platform and own and own != args.platform:
            continue
        pl = own or args.platform
        where = places(doc, u, pl)
        if not any(where[w].strip() for w in ("caption", "voiceover", "screen")):
            continue
        print(f"\n{u}")
        status = {}
        for w in wanted:
            hay = where.get(w, "")
            if target in norm(hay):
                status[w] = "PASS"
            elif target_loose and target_loose in loose(hay):
                status[w] = "WARN"
            else:
                status[w] = "FAIL"
        for w in wanted:
            s = status[w]
            if w == "caption" and s == "FAIL" and pl == "tiktok":
                others = [x for x in ("voiceover", "screen", "pinned") if target in norm(where[x]) or target_loose in loose(where[x])]
                if len(others) == 3:
                    rep.line("ALLOW", "caption: not in the caption, but verbatim on screen, in the voiceover and in the pinned comment (TikTok rule). Keep the label in the caption and note this in the compliance check")
                    continue
            msg = {"PASS": "found verbatim", "WARN": "found, but punctuation or case differs: copy it exactly", "FAIL": "missing"}[s]
            rep.line(s, f"{w}: {msg}")
    print(f"\nResult: {rep.fails} FAIL · {rep.warns} WARN")
    return 1 if rep.fails else 0


# ---------------------------------------------------------------- khop (caption.md against script.md, 25/10/2026)
TOKEN_RE = re.compile(r"#?[^\W_]+")
LINK_RE = re.compile(r"https?://[^\s)>\]`\"']+")


def caption_tokens(text):
    """(word, is_hashtag) per token: NFC, lower case; links, [LINK], emoji and punctuation dropped."""
    t = LINK_RE.sub(" ", nfc(text)).replace("[LINK]", " ")
    return [(m.lstrip("#").lower(), m.startswith("#")) for m in TOKEN_RE.findall(t)]


def heading_text(doc, word):
    """Fallback: the plain text under the first heading that contains word, up to the next heading of that level or higher."""
    for k, ln in enumerate(doc.lines):
        m = None if doc.in_code[k] else re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m and word in m.group(2).lower():
            level, body = len(m.group(1)), []
            for j in range(k + 1, len(doc.lines)):
                n = None if doc.in_code[j] else re.match(r"^(#{1,6})\s", doc.lines[j])
                if n and len(n.group(1)) <= level:
                    break
                if not doc.lines[j].lstrip().startswith("```"):
                    body.append(doc.lines[j])
            return "\n".join(body)
    return ""


VARIANT_RE = re.compile(r"caption\s+v\d", re.I)


def cmd_khop(args):
    rep, pl = Report(), args.platform
    cap_doc, src_doc = Doc(args.caption), Doc(args.script)
    print(f"khop · {args.caption}\nagainst: {args.script}")
    print("rule: every word of script.md's caption is in caption.md, in order; caption.md may add only hashtags, the topic tag, links, [LINK] and layout")
    cap = "\n".join(b["text"] for b in cap_doc.blocks if is_caption_block(b, None, pl, True))
    if args.heading:
        # A hook variant's caption (26/10/2026): the block under that heading, e.g. "### Caption V2".
        want = args.heading.lstrip("#").strip().lower()
        src = "\n".join(b["text"] for b in src_doc.blocks if want in b["label"].lower()) or heading_text(src_doc, want)
    else:
        # The base caption: hook-variant blocks ("Caption V1", ...) are not part of it.
        src = "\n".join(b["text"] for b in src_doc.blocks if is_caption_block(b, None, None, False) and not VARIANT_RE.search(b["label"])) or heading_text(src_doc, "caption")
    if not cap.strip():
        rep.line("FAIL", "caption.md: no caption block (a fenced block under a heading or bold label that says 'caption')")
    if not src.strip():
        rep.line("FAIL", "script.md: no base caption (a fenced block under a 'Caption' heading)")
    if cap.strip() and src.strip():
        cw, sw = caption_tokens(cap), caption_tokens(src)
        used, i, missing = set(), 0, []
        for k, (w, _) in enumerate(sw):
            j = i
            while j < len(cw) and cw[j][0] != w:
                j += 1
            if j == len(cw):
                missing.append(k)
            else:
                used.add(j)
                i = j + 1
        for k in missing[:8]:
            rep.line("FAIL", f'dropped or changed: "{sw[k][0]}" in "… {" ".join(w for w, _ in sw[max(0, k - 3) : k + 4])} …"')
        extra = [w for j, (w, tag) in enumerate(cw) if j not in used and not tag]
        if extra:
            rep.line("FAIL", f"added words that aren't in script.md's caption: {', '.join(extra[:12])}{' …' if len(extra) > 12 else ''}")
        if not missing and not extra:
            rep.line("PASS", f"all {len(sw)} words of script.md's caption, in order; {len(cw) - len(used)} hashtag word(s) added")
    urls = LINK_RE.findall(cap)
    if args.brief:
        brief_text = nfc(Path(win_path(args.brief)).read_text(encoding="utf-8"))
        for u in dict.fromkeys(urls):
            if u in brief_text:
                rep.line("PASS", f"link {u}: in the brief, word for word")
            else:
                rep.line("FAIL", f"link {u}: not in the brief word for word (use only the owner's link; if the owner sent it in notes, add it to the brief first)")
    elif urls:
        rep.line("WARN", "links not checked: pass --brief")
    if "[LINK]" in cap:
        rep.line("WARN", "[LINK] is still in the caption: the owner hasn't sent the link")
    print(f"\nResult: {rep.fails} FAIL · {rep.warns} WARN")
    return 1 if rep.fails else 0


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Shared counter for captions, scripts and mandatory lines (see the counting rule at the top of this file).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("caption", help="caption length, words, hashtags, emoji and the label before the cut")
    c.add_argument("file")
    c.add_argument("--platform", choices=PLATFORMS)
    c.add_argument("--heading", help="only blocks under this heading or label, e.g. '### Caption'")
    c.add_argument("--topic", help="Threads topic tag (adds its length + 1)")
    c.add_argument("--keyword", help="main keyword that must sit before the cut (Facebook, Instagram)")
    s = sub.add_parser("script", help="tiếng per beat, pace, hook, on-screen chunks and the total length")
    s.add_argument("file")
    s.add_argument("--platform", choices=PLATFORMS)
    s.add_argument("--pace", type=float, help="tiếng per second, net of pauses")
    s.add_argument("--store", help="pick this store's voice in giong-doc.md")
    s.add_argument("--chunk", type=int, help="on-screen chunk limit in characters")
    m = sub.add_parser("must", help="a mandatory line, verbatim, in each option or section")
    m.add_argument("file")
    m.add_argument("--text", required=True)
    m.add_argument("--where", default="any", help="comma list of caption, voiceover, screen, pinned, any: exactly the places your manual requires for this line (default any)")
    m.add_argument("--platform", choices=PLATFORMS)
    k = sub.add_parser("khop", help="caption.md against script.md's caption, word for word, and its links against the brief")
    k.add_argument("caption")
    k.add_argument("script")
    k.add_argument("--platform", choices=PLATFORMS)
    k.add_argument("--brief", help="the product brief: every link in the caption must be in it word for word")
    k.add_argument("--heading", help="compare with this caption block of script.md instead of the base caption, e.g. 'Caption V2'")
    args = ap.parse_args()
    return {"caption": cmd_caption, "script": cmd_script, "must": cmd_must, "khop": cmd_khop}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
