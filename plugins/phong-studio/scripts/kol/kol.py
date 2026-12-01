"""KOL AI hàng loạt: một nhân vật có sẵn (kol/<nv>/nhan-vat.json) + một link sản phẩm -> video Flow -> dựng HyperFrames -> results/.
Claude chạy các bước theo skill kol (plugin phong-studio). Mỗi lần chạy nằm trong <workspace>/kol/<nv>/<slug>/ (RUN).
Đường dẫn: scripts/WORKSPACE.md. $S = <plugin>/scripts; chạy trong thư mục workspace (hoặc đặt PHONG_HOME).

  python -X utf8 $S/kol/kol.py prompt  <RUN>             viết flow-prompts.md + flow-job.txt từ kich-ban.json
  python -X utf8 $S/kol/kol.py flow    <RUN> --cap N     phiên Claude có Chrome tạo + tải video Flow (chạy nền)
  python -X utf8 $S/kol/kol.py kiem    <RUN>             chuyển lời (ElevenLabs Scribe), so với kịch bản, ảnh khung
  python -X utf8 $S/kol/kol.py cat     <RUN>             cắt lặng, bỏ "à/ờ", chèn câu bị mất (giọng thư viện + cảnh chèn)
  python -X utf8 $S/kol/kol.py dung    <RUN> <platform>  dự án HyperFrames hf-<platform>/ + carve + kiểm tra
  python -X utf8 $S/kol/kol.py am      <RUN> <platform>  stem giọng/nhạc + kiem-tra-nhac.sh + mức trim
  python -X utf8 $S/kol/kol.py xuat    <RUN> <platform>  render (TikTok: 2 file) + chỉnh -14 LUFS + kiem-tra-video.sh
  python -X utf8 $S/kol/kol.py giao    <RUN> <platform>  results/<platform>/<code> <label> (<stamp>)/ + tracker
Khóa ElevenLabs: ~/.elevenlabs-key (không in ra). Không bao giờ đăng bài."""
import base64, datetime, difflib, html, json, os, re, shutil, subprocess, sys, unicodedata, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # trang_thai.py
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import phong_paths as PP  # noqa: E402  workspace, plugin, config, keys
TEAM = PP.workspace()
FLOW_SKILL = PP.plug("skills", "flow-browser", "SKILL.md")
HF = ["npx.cmd" if os.name == "nt" else "npx", "--no", "--", "hyperframes@0.8.177"]
FPS_SRC = 24
PLAT = {"tiktok": ("tt", 38, 64, "tiktok"), "facebook": ("fb", 36, 68, "facebook")}  # code, max chars (2 lines at that px), caption px
FILLERS = {"à", "ờ", "ừ", "ừm", "ơ", "ờm", "ừ m", "hừm"}
SR = 48000


# ---------- helpers ----------
def J(p):
    return json.load(open(p, encoding="utf-8"))


def W(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def T(*p):
    """A workspace path; paths written in kich-ban.json / nhan-vat.json are workspace-relative (absolute ones pass through)."""
    return PP.R(os.path.join(*p))


def nfc(s):
    return unicodedata.normalize("NFC", s)


def syl(s):
    return [w for w in re.sub(r"[^\w\s]", " ", nfc(s).lower()).split() if w]


def sentences(s):
    return [x.strip() for x in re.findall(r"[^.?!]+[.?!]*", nfc(s)) if x.strip(" .?!…")]


def run(cmd, **kw):
    print("$", " ".join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    return subprocess.run(cmd, check=True, **kw)


def key():
    return PP.key("elevenlabs")  # ~/.elevenlabs-key (never printed)


def load(run_dir):
    kb = J(os.path.join(run_dir, "kich-ban.json"))
    nv = J(T("kol", kb["nhan_vat"], "nhan-vat.json"))
    _nap_san_pham(kb)
    return kb, nv


def _san_pham_en(kb, nv):
    """The product lock sentence: kich-ban.json, else san-pham.json, else the character file (older runs kept it there)."""
    slug = PP.san_pham_slug(kb)
    return kb.get("san_pham_en") or (PP.san_pham(slug).get("san_pham_en") if slug else "") or nv.get("san_pham_en", "")


def _nap_san_pham(kb):
    """Load the run's product states (san-pham/<slug>/san-pham.json) into trang_thai, when the run names its product."""
    slug = PP.san_pham_slug(kb)
    if slug:
        import trang_thai as TT
        TT.nap_san_pham(PP.san_pham(slug))


def read_wav(p):
    with wave.open(p) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    return (x.reshape(-1, ch).mean(1) if ch > 1 else x), sr


def write_wav(p, x, sr=SR):
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def speech_rms(x, sr):
    fr = int(0.05 * sr)
    r = np.array([np.sqrt((x[i:i + fr] ** 2).mean()) for i in range(0, len(x) - fr, fr)])
    return np.sqrt((r[r > np.percentile(r, 60)] ** 2).mean())


def lufs(path, extra=None):
    cmd = ["ffmpeg", "-v", "info", "-i", path] + (extra or []) + ["-af", "ebur128=peak=true", "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", out)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)
    return float(i[-1]) if i else None, float(tp[-1]) if tp else None


def snap(t, up=False):
    f = t * FPS_SRC
    return (np.ceil(f) if up else np.floor(f)) / FPS_SRC


# ---------- 1. prompt ----------
def scene_lines(kb):
    return [c["noi"] for c in kb["canh"]]


def cmd_prompt(rd):
    kb, nv = load(rd)
    for i, c in enumerate(kb["canh"], 1):
        n = len(syl(c["noi"]))
        if n > 24:
            print(f"!! cảnh {i}: {n} tiếng (> 24): Flow hay bỏ chữ khi một clip nói nhiều. Tách hoặc rút gọn.")
    # kich-ban.json may override the look/setting anchor (anchor_en) and the start frame (khung_en) for one run
    a, g, sp = kb.get("anchor_en", nv["anchor_en"]), nv["giong_en"], _san_pham_en(kb, nv)
    pose = kb.get("khung_en") or (f"She stands in the centre holding {kb['vat_pham_en']} at chest level, label facing the camera, "
                                  "smiling at the lens as if about to speak.")
    f0 = (f"Use the {nv.get('nguoi_en', 'woman')} from the first reference image and the product from the second reference image. {a} {pose} "
          f"{sp} Smartphone photo look, natural colours. No text overlay, no watermark, no children.")
    parts = [f"# Prompt Flow · {kb['san_pham']} · {nv['ten']}\n", "## 0 · Ảnh khung đầu (Nano Banana, 9:16; tham chiếu: nhân vật + ảnh sản phẩm)\n", "```\n" + f0 + "\n```\n"]
    for x in kb.get("anh_phu", []):  # extra 0-credit stills (ingredient cutouts for the edit)
        parts += [f"## Ảnh phụ · {x['ten']} (Nano Banana, {x.get('ti_le', '1:1')}, không tham chiếu)\n", "```\n" + x["prompt_en"] + "\n```\n"]
    ss = kb.get("song_song")
    for i, c in enumerate(kb["canh"], 1):
        if c.get("dung_lai"):  # footage reused from an earlier run (kb["dung_lai"]), nothing to generate
            continue
        khung = c.get("khung") or kb.get("khung_co_san")
        how = (f"Frames to Video, khung đầu = {khung or 'ảnh 0'}, tạo cùng lúc với các cảnh khác" if ss
               else "Frames to Video, khung đầu = ảnh 0" if i == 1 else "Kéo dài (Extend), 8 giây")
        if c.get("trang_thai"):  # owner 02/12/2026: the scene's state table writes the location, camera and product-state lock
            import trang_thai as TT
            sp_c = sp if c["trang_thai"].get("hop", "khong") != "khong" else ""  # a product sentence in a no-bowl scene made the bowl appear (01/12)
            p = (" ".join(x for x in (TT.chu_the_en(c, nv), TT.cau_en(c, nv), sp_c, "Realistic smartphone video, vertical 9:16.") if x) + f"\nAction: {c['hanh_dong_en']} She says: \"{c['noi']}\""
                 + (f" {c['phat_am_en']}" if c.get("phat_am_en") else "") + "\n" + g.replace("soft kitchen ambience", TT.am_nen_en(c, nv)))
        else:
            p = (f"{'Continue the same shot. ' if i > 1 and not ss else ''}{a} {sp}\nAction: {c['hanh_dong_en']} She says: \"{c['noi']}\""
                 + (f" {c['phat_am_en']}" if c.get("phat_am_en") else "") + f"\n{g}")
        parts += [f"## Cảnh {i} ({how})\n", "```\n" + p + "\n```\n"]
    open(os.path.join(rd, "flow-prompts.md"), "w", encoding="utf-8").write("\n".join(parts))
    print("wrote", os.path.join(rd, "flow-prompts.md"))


def cmd_flow(rd, cap):
    kb, nv = load(rd)
    fl = nv["flow"]
    out = os.path.join(rd, "flow")
    os.makedirs(out, exist_ok=True)
    n = len(kb["canh"])
    later = ", ".join(str(i) for i in range(2, n + 1))
    phu = "".join(f"\n   Also, before the video: Nano Banana 2.1 (0 credits), {x.get('ti_le', '1:1')}, x1, NO references, with prompt \"Ảnh phụ · {x['ten']}\"; "
                  f"download it to {out} as phu-{x['ten']}.png." for x in kb.get("anh_phu", []))
    note = f"\nRun notes: {kb['ghi_chu_flow_en']}" if kb.get("ghi_chu_flow_en") else ""
    job = f"""Task: make one video in Google Flow in the owner's Chrome, then download it. Post nothing.
Owner-approved Flow credit cap for this whole task: {cap}. Before each generation read the credit cost Flow shows; if the next step would pass the cap, stop and print why.
The owner approved, for this run, accepting Flow's "Quyền sử dụng hình ảnh này" dialog for the official product image below.
Read the flow-browser skill first ({FLOW_SKILL}: Flow UI notes: agent toggle off, upload trick, 15 s extend limit, download).
1. tabs_context_mcp, then a NEW tab at https://flow.google.com/ (already signed in). New project named "{nv['ten']} · {kb['slug']} · {datetime.date.today():%d/%m}".
2. References: the character "{fl['nhan_vat']}" (+ → Nhân vật) and upload the product image {T(kb['anh_chinh'])}.
3. Image, Nano Banana 2.1 (0 credits), {fl['ti_le']}, x2, with prompt 0 from {os.path.join(rd, 'flow-prompts.md')}. Pick the one where the face matches the character and the product is clear.{phu}
4. Video, model "{fl['model_video']}", {fl['ti_le']}, {fl['giay_moi_clip']} s, x1: scene 1 from that image (frames to video). Then extend scene {later} one at a time, each with ITS OWN prompt (one scene per clip, never two). When the clip passes 15 s, split at the seam (scissors) so Flow makes a Scene, then extend the last clip.
5. Download the whole Scene as MP4 (no paid upscale) and the chosen start image. Move them from {PP.downloads_dir()} to {out} as scene.mp4 and khung-dau.png. Close your tab.
6. Print: file paths, duration, credits spent, and anything odd (a clip that skipped words, a face change).{note}
"""
    if kb.get("song_song"):
        job = flow_job_song_song(rd, kb, nv, cap, out)
    open(os.path.join(rd, "flow-job.txt"), "w", encoding="utf-8").write(job)
    # Windows: claude is a .cmd shim, and a multi-line argument breaks through cmd.exe, so the job goes in on stdin
    exe = PP.claude_exe()
    cmd = [exe, "-p", "--chrome", "--allowedTools", "mcp__claude-in-chrome", "Bash(mkdir:*)", "Bash(mv:*)", "Bash(cp:*)",
           "Bash(ls:*)", "Bash(ffprobe:*)", "PowerShell", "Read"]
    r = subprocess.run(cmd, cwd=TEAM, input=job, capture_output=True, text=True, encoding="utf-8", errors="replace", env=PP.child_env())
    open(os.path.join(out, "flow-log.txt"), "w", encoding="utf-8").write(r.stdout + "\n" + r.stderr)
    print(r.stdout[-2500:])
    if kb.get("song_song"):
        ghep(rd)


def flow_job_song_song(rd, kb, nv, cap, out):
    """Fast mode (owner 27/11/2026: about 20 min per video): every scene is its own 8 s Frames-to-Video clip, all submitted at once."""
    fl = nv["flow"]
    gen = [(i, c) for i, c in enumerate(kb["canh"], 1) if not c.get("dung_lai")]
    starts = {i: T(c.get("khung") or kb["khung_co_san"]) for i, c in gen if c.get("khung") or kb.get("khung_co_san")}
    if len(starts) == len(gen):
        first = "3. Upload these start images (upload trick in your memory note): " + "; ".join(f"scene {i}: {p}" for i, p in starts.items())
    else:
        first = (f"3. Image, Nano Banana 2.1 (0 credits), {fl['ti_le']}, x1, with prompt 0 from {os.path.join(rd, 'flow-prompts.md')}: "
                 "the start image for every scene.")
    note = f"\nRun notes: {kb['ghi_chu_flow_en']}" if kb.get("ghi_chu_flow_en") else ""
    scenes = ", ".join(str(i) for i, _ in gen)
    dl = os.path.join(out, "clips")
    return f"""Task: make {len(gen)} short clips in Google Flow in the owner's Chrome, as FAST as possible, then download them. Post nothing.
Owner-approved Flow credit cap for this whole task: {cap}. Before each generation read the credit cost Flow shows; if the next step would pass the cap, stop and print why.
The owner approved accepting Flow's "Quyền sử dụng hình ảnh này" dialog for the official product image below.
Read the flow-browser skill first ({FLOW_SKILL}: Flow UI notes: agent toggle off, upload trick, download).
1. tabs_context_mcp, then a NEW tab at https://flow.google.com/ (already signed in). New project named "{nv['ten']} · {os.path.basename(rd)} · {datetime.date.today():%d/%m}".
2. References: the character "{fl['nhan_vat']}" (+ → Nhân vật) and upload the product image {T(kb['anh_chinh'])}.
{first}
4. Video, model "{fl['model_video']}", {fl['ti_le']}, {fl['giay_moi_clip']} s, x1, Frames to Video. For EACH scene ({scenes}) use its start image and ITS OWN prompt ("## Cảnh N" in {os.path.join(rd, 'flow-prompts.md')}). Submit them one right after another WITHOUT waiting for the previous one to finish: Flow renders them in parallel. Never extend, never join them in Flow.
5. When each finishes, look at it once: same face, the action happened, the product is held. If one clearly failed, regenerate only that scene once (within the cap).
6. Download every finished clip (no paid upscale) and move it from {PP.downloads_dir()} to {dl} as canh-N.mp4 (N = scene number). Close your tab.
7. Print: file paths, credits spent, and anything odd.{note}
"""


def ghep(rd):
    """Join the generated clips (flow/clips/canh-N.mp4, in scene order) and any reused block (kb["dung_lai"]) into flow/scene.mp4."""
    kb, _ = load(rd)
    clips = [os.path.join(rd, "flow", "clips", f"canh-{i}.mp4") for i, c in enumerate(kb["canh"], 1) if not c.get("dung_lai")]
    miss = [c for c in clips if not os.path.exists(c)]
    if miss:
        print("!! thiếu clip:", miss)
        return
    ins = []
    for c in clips:
        ins += ["-i", c]
    r = kb.get("dung_lai")
    if r:
        ins += ["-ss", str(r["a"]), "-to", str(r["b"]), "-i", T(r["video"])]
    n = len(clips) + (1 if r else 0)
    f = [f"[{k}:v]scale=720:1280,fps=24,setsar=1[v{k}];[{k}:a]aresample=48000,aformat=channel_layouts=mono[a{k}]" for k in range(n)]
    f.append("".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
    run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14",
         "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", os.path.join(rd, "flow", "scene.mp4")])
    print("scene.mp4:", n, "đoạn")


def doi_giong(rd):
    """Character with a real voice (nv["giong_that"], e.g. chị Tâm): convert the Flow audio with ElevenLabs speech-to-speech.
    Keeps flow/scene-goc.mp4; runs once."""
    import requests
    kb, nv = load(rd)
    g = nv.get("giong_that")
    scene, goc = os.path.join(rd, "flow", "scene.mp4"), os.path.join(rd, "flow", "scene-goc.mp4")
    if not g or os.path.exists(goc):
        return
    src = os.path.join(rd, "flow", "giong-flow.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", scene, "-vn", "-ac", "1", "-ar", "44100", src])
    with open(src, "rb") as f:
        r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{g['elevenlabs_voice_id']}", params={"output_format": "pcm_48000"},
                          headers={"xi-api-key": key()}, timeout=300, files={"audio": ("giong-flow.wav", f, "audio/wav")},
                          data={"model_id": "eleven_multilingual_sts_v2", "remove_background_noise": "true"})
    r.raise_for_status()
    x = np.frombuffer(r.content, dtype=np.int16).astype(np.float64) / 32768
    out = os.path.join(rd, "flow", "giong-that.wav")
    write_wav(out, x)
    os.replace(scene, goc)
    run(["ffmpeg", "-v", "error", "-y", "-i", goc, "-i", out, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", scene])
    led = os.path.join(rd, "flow", "elevenlabs-ledger.json")
    L = J(led) if os.path.exists(led) else {"calls": []}
    L["calls"].append({"sts_seconds": round(len(x) / SR, 1), "voice": g["elevenlabs_voice_id"], "time": datetime.datetime.now().isoformat(timespec="seconds")})
    W(led, L)
    print(f"đổi giọng: {len(x) / SR:.1f} s -> {g['ten']}")


# ---------- 2. kiem ----------
SCRIBE_MODEL = "scribe_v1"  # default; env PHONG_SCRIBE_MODEL=scribe_v3 tries the newer model (kiem-duyet/references/scribe-v3.md)


def keyterms(kb):
    """Product and brand names Scribe should hear right: san-pham.json "keyterms", cut to the API's limits
    (<= 100 terms, each <= 50 characters and <= 5 words, no brackets or backslash). [] when the run names no product."""
    slug = PP.san_pham_slug(kb or {})
    try:
        raw = PP.san_pham(slug).get("keyterms", []) if slug else []
    except KeyError:
        return []
    out = []
    for t in raw if isinstance(raw, list) else []:
        t = " ".join(str(t).split())
        if t and len(t) <= 50 and len(t.split()) <= 5 and not set(t) & set("<>{}[]\\") and t not in out:
            out.append(t)
    return out[:100]


def stt(audio, out_json, terms=()):
    """Scribe with word timings. scribe_v1 runs exactly as before; numbers_format and keyterms go only with the override."""
    model = os.environ.get("PHONG_SCRIBE_MODEL", "").strip() or SCRIBE_MODEL
    if not re.fullmatch(r"scribe_[a-z0-9_]+", model):
        sys.exit(f"PHONG_SCRIBE_MODEL={model!r}: want a Scribe model id such as scribe_v3")
    cmd = ["curl", "-s", "-m", "180", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-H", f"xi-api-key: {key()}",
           "-F", f"model_id={model}", "-F", "language_code=vie", "-F", "timestamps_granularity=word", "-F", f"file=@{audio}"]
    if model != SCRIBE_MODEL:
        if model.startswith("scribe_v3"):
            cmd += ["-F", "numbers_format=words"]  # the spoken lines (noi) write numbers as words, so align() matches them
        for t in terms:
            cmd += ["--form-string", f"keyterms={t}"]
    subprocess.run(cmd + ["-o", out_json], check=True)
    return J(out_json)


def align(kb, words):
    """Map transcript words to script sentences. Returns sentence list with coverage and the word->sentence map."""
    sents = []
    for ci, c in enumerate(kb["canh"]):
        hs = sentences(c.get("hien", c["noi"]))
        for si, s in enumerate(sentences(c["noi"])):
            sents.append({"canh": ci, "noi": s, "hien": hs[si] if si < len(hs) else s})
    S, Sid = [], []
    for k, s in enumerate(sents):
        for y in syl(s["noi"]):
            S.append(y); Sid.append(k)
    Wt = [syl(w["text"])[0] if (w["type"] == "word" and syl(w["text"])) else "" for w in words]
    sm = difflib.SequenceMatcher(None, S, Wt, autojunk=False)
    wmap, hit = [None] * len(words), [0] * len(sents)
    for a, b, n in sm.get_matching_blocks():
        for j in range(n):
            wmap[b + j] = Sid[a + j]; hit[Sid[a + j]] += 1
    last = None
    for i, w in enumerate(words):  # unmatched words take the previous sentence, fillers stay None
        if wmap[i] is None and Wt[i] and Wt[i] not in FILLERS and last is not None:
            wmap[i] = last
        if wmap[i] is not None:
            last = wmap[i]
    # 28/11/2026: a misheard FIRST word ("Miến" for "Miếng") had no previous sentence and was cut as a filler; give it the first sentence
    first = next((m for m in wmap if m is not None), None)
    for i in range(len(words)):
        if wmap[i] is not None:
            break
        if Wt[i] and Wt[i] not in FILLERS:
            wmap[i] = first
    for k, s in enumerate(sents):
        s["phu"] = round(hit[k] / max(1, len(syl(s["noi"]))), 2)
        s["mat"] = s["phu"] < 0.75
    return sents, wmap


def cmd_kiem(rd):
    kb, nv = load(rd)
    q = os.path.join(rd, "qa"); os.makedirs(q, exist_ok=True)
    scene = os.path.join(rd, "flow", "scene.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", scene, "-vn", "-ac", "1", "-ar", "16000", os.path.join(q, "audio16k.wav")])
    d = stt(os.path.join(q, "audio16k.wav"), os.path.join(q, "stt.json"), keyterms(kb))
    words = [w for w in d["words"] if w["type"] != "spacing"]
    sents, wmap = align(kb, words)
    run(["ffmpeg", "-v", "error", "-y", "-i", scene, "-vf", "fps=1,scale=200:-1,tile=8x4", "-frames:v", "1", os.path.join(q, "sheet.jpg")])
    rep = ["# Kiểm tra lời", "", "Máy nghe: " + d.get("text", ""), "", "| Câu kịch bản | Phủ | Trạng thái |", "|---|---|---|"]
    rep += [f"| {s['noi']} | {s['phu']:.0%} | {'MẤT, sẽ chèn' if s['mat'] else 'ok'} |" for s in sents]
    fill = [w["text"] for i, w in enumerate(words) if wmap[i] is None and w["type"] == "word"]
    rep += ["", "Chữ thừa / đệm sẽ bỏ: " + (", ".join(fill) or "không")]
    open(os.path.join(q, "kiem-loi.md"), "w", encoding="utf-8").write("\n".join(rep))
    print("\n".join(rep)); print("frames:", os.path.join(q, "sheet.jpg"))


# ---------- 3. cat ----------
def tts_lines(nv, kb, lines, out_dir):
    """One long ElevenLabs v3 take of the whole script (loi-noi-viet: long inputs), then cut each needed sentence."""
    import requests
    text = nfc("\n".join(scene_lines(kb)))
    for old, new in kb.get("thay_cau", {}).items():
        text = text.replace(nfc(old), nfc(new["noi"] if isinstance(new, dict) else new))
    vid = nv["giong_sua"]["elevenlabs_voice_id"]
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps", params={"output_format": "pcm_48000"},
                      headers={"xi-api-key": key(), "Content-Type": "application/json"}, timeout=300,
                      json={"text": text, "model_id": "eleven_v3", "language_code": "vi", "voice_settings": {"stability": 0.5}})
    r.raise_for_status()
    j = r.json()
    x = np.frombuffer(base64.b64decode(j["audio_base64"]), dtype=np.int16).astype(np.float64) / 32768
    al = j["alignment"]; full = "".join(al["characters"])
    out = {}
    for s in lines:
        i = full.find(s)
        if i < 0:
            print("!! không thấy câu trong bản đọc:", s); continue
        a, b = al["character_start_times_seconds"][i], al["character_end_times_seconds"][i + len(s) - 1]
        y = x[int(max(0, a - 0.05) * SR):int((b + 0.15) * SR)]
        out[s] = y
    led = os.path.join(out_dir, "elevenlabs-ledger.json")
    L = J(led) if os.path.exists(led) else {"calls": []}
    L["calls"].append({"chars": len(text), "voice": vid, "time": datetime.datetime.now().isoformat(timespec="seconds")})
    W(led, L)
    return out


def cmd_cat(rd):
    kb, nv = load(rd)
    q, c = os.path.join(rd, "qa"), os.path.join(rd, "cat")
    os.makedirs(c, exist_ok=True)
    scene = os.path.join(rd, "flow", "scene.mp4")
    words = [w for w in J(os.path.join(q, "stt.json"))["words"] if w["type"] != "spacing"]
    sents, wmap = align(kb, words)
    for s in sents:  # owner-changed lines: cut the Flow words, read the new text in the character's voice over a pack card
        for old, new in kb.get("thay_cau", {}).items():
            if syl(old) == syl(s["noi"]):
                nn, nh = (new["noi"], new["hien"]) if isinstance(new, dict) else (new, new)  # {"noi": words for TTS, "hien": caption}
                s["mat"], s["noi"], s["hien"] = True, nfc(nn), nfc(nh)
    for s in sents:  # owner-dropped lines (kb "bo_cau"): cut out, never re-inserted
        if any(syl(x) == syl(s["noi"]) for x in kb.get("bo_cau", [])):
            s["mat"], s["bo"] = True, True
    run(["ffmpeg", "-v", "error", "-y", "-i", scene, "-vn", "-ac", "1", "-ar", str(SR), os.path.join(c, "src.wav")])
    her, _ = read_wav(os.path.join(c, "src.wav"))
    dur_src = len(her) / SR
    # kept words: matched to a sentence that is not missing; laughs next to kept speech stay
    # 01/12/2026: only real words are kept; Scribe sound events ("[tiếng kéo khóa]" 4 s long) used to glue silences into the speech spans
    keep = [i for i, w in enumerate(words) if wmap[i] is not None and not sents[wmap[i]]["mat"] and w.get("type", "word") == "word"]
    # spans of speech, a new span when the gap is over 0.9 s or a dropped word sits between
    spans, cur = [], None
    for i in keep:
        w = words[i]
        if cur and (w["start"] - cur["end"] <= 0.9) and all((wmap[k] is not None and not sents[wmap[k]]["mat"]) or words[k]["type"] == "audio_event" for k in range(cur["last"] + 1, i)):
            cur["end"], cur["last"] = w["end"], i
        else:
            cur = {"start": w["start"], "end": w["end"], "first": i, "last": i}; spans.append(cur)
    for s in spans:  # pads (never over a dropped word), and a laugh right after the span stays
        nxt = s["last"] + 1
        ev = words[nxt] if nxt < len(words) else {}
        if ev.get("type") == "audio_event" and ev["start"] - s["end"] < 0.3 and ("cười" in ev.get("text", "").lower() or ev["end"] - ev["start"] < 1.2):  # a laugh, not a 4 s "[tiếng kéo khóa]" (01/12)
            s["end"] = words[nxt]["end"]; nxt += 1
        lo = words[s["first"] - 1]["end"] + 0.03 if s["first"] > 0 else 0.0
        nw = next((k for k in range(nxt, len(words)) if words[k].get("type", "word") == "word"), None)  # next real word: a sound event must not clip the breath (01/12)
        hi = words[nw]["start"] - 0.03 if nw is not None else dur_src
        tail = kb.get("duoi_cuoi", 0.6) if s is spans[-1] else kb.get("duoi", 0.24)  # end on her smile, not on the last syllable; kb "duoi" keeps a breath between lines (01/12)
        s["a"], s["b"] = snap(max(0.0, lo, s["start"] - 0.14), up=True), snap(min(dur_src, hi, s["end"] + tail))
    if kb.get("mo_dau"):  # a wordless opening action (the hook) kept before the first line, e.g. [0, 2.6]
        a0, b0 = kb["mo_dau"]
        spans.insert(0, {"a": snap(a0, up=True), "b": snap(min(b0, spans[0]["a"])), "first": None, "last": None})
    for x0, x1 in kb.get("bo_doan", []):  # cut a flub inside a span (e.g. a repeated phrase), source seconds
        out_spans = []
        for s in spans:
            if s["first"] is not None and s["a"] < x0 and x1 < s["b"]:
                idx = range(s["first"], s["last"] + 1)
                left = [k for k in idx if words[k]["end"] <= x0 + 0.02]
                right = [k for k in idx if words[k]["start"] >= x1 - 0.02]
                if left:
                    out_spans.append({**s, "b": snap(x0), "last": left[-1]})
                if right:
                    out_spans.append({**s, "a": snap(x1, up=True), "first": right[0]})
            else:
                out_spans.append(s)
        spans[:] = out_spans
    for x0, x1 in kb.get("cat_bot", []):  # trim a wordless tail inside a span (e.g. a long pour), source seconds
        for s in spans:
            if s["a"] < x0 < s["b"] <= x1 + 0.2:
                s["b"] = snap(x0)
    # missing sentences -> inserts after the span that ends before them
    miss = [k for k, s in enumerate(sents) if s["mat"] and not s.get("bo")]
    lines = tts_lines(nv, kb, [sents[k]["noi"] for k in miss], c) if miss else {}
    rms = speech_rms(her, SR)
    fr = int(0.8 * SR)
    quiet = min(range(0, len(her) - fr, int(0.1 * SR)), key=lambda i: np.sqrt((her[i:i + fr] ** 2).mean()) + (1 if np.abs(her[i:i + fr]).max() < 1e-4 else 0))
    room = her[quiet:quiet + fr]
    rows, parts, t = [], [], 0.0
    word_out = {}

    def add_seg(s):
        nonlocal t
        a, b = s["a"], s["b"]
        y = her[int(a * SR):int(b * SR)].copy()
        n = min(480, len(y) // 4); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
        parts.append(y); rows.append({"kind": "SEG", "a": a, "b": b, "o": round(t, 4)})
        if s["first"] is not None:
            for k in range(s["first"], s["last"] + 1):
                word_out[k] = (t + words[k]["start"] - a, t + words[k]["end"] - a)
        t += b - a

    ins_after = {}
    for k in miss:  # which span the insert follows
        prev = [i for i in keep if wmap[i] < k]
        sp = max((n for n, s in enumerate(spans) if prev and s["first"] is not None and s["last"] >= prev[-1] and s["first"] <= prev[-1]), default=-1)
        ins_after.setdefault(sp, []).append(k)
    cards = []
    for n in range(-1, len(spans)):
        if n >= 0:
            add_seg(spans[n])
        for k in ins_after.get(n, []):
            s = sents[k]
            if s["noi"] not in lines:
                continue
            y = lines[s["noi"]] * (rms / speech_rms(lines[s["noi"]], SR))
            L = snap(0.12 + len(y) / SR + 0.2, up=True)
            bed = np.tile(room, int(np.ceil(L * SR / len(room))) + 1)[:int(L * SR)]
            bed[int(0.12 * SR):int(0.12 * SR) + len(y)] += y
            va = rows[-1]["b"] if rows else 0.0
            parts.append(bed); rows.append({"kind": "INS", "a": va, "b": min(dur_src, va + L), "o": round(t, 4), "sent": k})
            cards.append({"start": round(t, 3), "len": round(L, 3), "sent": k, "the": next((x["key"] for x in kb.get("the", []) if x.get("cau") and syl(x["cau"]) == syl(s["noi"])), None)})
            s["out"] = (t + 0.12, t + 0.12 + len(y) / SR)
            t += L
    voice = np.concatenate(parts)
    write_wav(os.path.join(c, "vo-01.wav"), voice)
    vf = [f"[0:v]trim={r['a']}:{r['b']},setpts=PTS-STARTPTS[v{i}]" for i, r in enumerate(rows)]
    vf.append("".join(f"[v{i}]" for i in range(len(rows))) + f"concat=n={len(rows)}:v=1:a=0[v]")
    run(["ffmpeg", "-v", "error", "-y", "-i", scene, "-filter_complex", ";".join(vf), "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "15",
         "-preset", "slow", "-pix_fmt", "yuv420p", "-r", str(FPS_SRC), os.path.join(c, "kol-cut.mp4")])
    os.remove(os.path.join(c, "src.wav"))
    # sentence spans in the edit
    for k, s in enumerate(sents):
        if "out" not in s:
            ws = [word_out[i] for i in word_out if wmap[i] == k]
            if ws:
                s["out"] = (min(a for a, _ in ws), max(b for _, b in ws))
    speech = sorted([v for v in word_out.values()] + [s["out"] for s in sents if s.get("mat") and "out" in s])
    pauses, end = [], 0.0
    for a, b in speech:
        if a - end >= 0.4 and end > 0:
            pauses.append((round(end, 3), round(a, 3)))
        end = max(end, b)
    chips = []
    for x in kb.get("the", []):
        k = next((i for i, s in enumerate(sents) if x.get("cau") and syl(x["cau"]) == syl(s["noi"])), None)
        if k is not None and not sents[k]["mat"] and "out" in sents[k]:
            a, b = sents[k]["out"]
            if x.get("che"):
                cards.append({"start": round(max(0.0, a - 0.1), 3), "len": round(b - a + 0.35, 3), "sent": k, "the": x["key"]})
            else:
                chips.append({"key": x["key"], "start": round(a - 0.05, 3), "end": round(b + 0.15, 3)})
    wout = [{"w": nfc(words[i]["text"]).lower().strip(" .,?!…"), "a": round(a, 3), "b": round(b, 3), "sent": wmap[i]} for i, (a, b) in sorted(word_out.items())]
    W(os.path.join(c, "cut.json"), {"rows": rows, "dur": round(t - 0.01, 2), "sents": [{**s, "out": s.get("out")} for s in sents],
                                    "cards": cards, "chips": chips, "pauses": pauses, "speech_end": round(end, 3), "words": wout})
    print(f"edit {t:.2f} s · {len(rows)} đoạn · chèn {len(cards)} · chip {len(chips)} · nghỉ {len(pauses)}")
    for r in rows:
        print(r)


# ---------- 4. dung ----------
BREAK_BEFORE = {"cho", "thì", "để", "là", "với", "mà", "và", "nhưng", "còn", "vì", "nên", "khi", "rồi", "của"}


def split_long(ph, maxlen):
    """Split a phrase into the fewest parts that fit, preferring a break before a linking word, never a 1-word orphan."""
    if len(ph) <= maxlen:
        return [ph]
    ws = ph.split()
    best = None
    for i in range(2, len(ws) - 1):
        l, r = " ".join(ws[:i]), " ".join(ws[i:])
        if len(l) <= maxlen + 2 and len(r) <= maxlen + 2:
            cost = max(len(l), len(r)) + (0 if ws[i].lower() in BREAK_BEFORE else 8)
            if best is None or cost < best[0]:
                best = (cost, l, r)
    if best:
        return [best[1], best[2]]
    i = max(2, len(ws) // 2)
    return split_long(" ".join(ws[:i]), maxlen) + split_long(" ".join(ws[i:]), maxlen)


def chunks(text, maxlen):
    """Split a sentence into caption chunks at commas first, then at word breaks; no final period."""
    pieces = []
    for ph in re.split(r"(?<=[,;:])\s+", text.strip()):
        pieces += split_long(ph, maxlen)
    out = []
    for ph in pieces:  # pack phrases back together while they fit
        if out and len(out[-1]) + 1 + len(ph) <= maxlen:
            out[-1] = out[-1] + " " + ph
        else:
            out.append(ph)
    return [o.rstrip(" .,;:") for o in out]


def caption_rows(cut, kb, maxlen, dur):
    rows = []
    for s in cut["sents"]:
        if not s.get("out"):
            continue
        a, b = s["out"]
        parts = chunks(s["hien"], maxlen)
        tot = sum(len(p) for p in parts)
        t = a
        for p in parts:
            d = (b - a) * len(p) / tot
            rows.append([p, t, t + d]); t += d
    # merge very short neighbours, then lay out: min 1.2 s, max 3.1 s, no overlap
    merged = []
    for r in rows:
        short = merged and len(merged[-1][0]) <= 4 and len(merged[-1][0]) + 1 + len(r[0]) <= maxlen + 4  # an interjection ("Ôi") rides with the next words
        if short or merged and (r[2] - r[1] < 0.9 or merged[-1][2] - merged[-1][1] < 0.9) and len(merged[-1][0]) + 1 + len(r[0]) <= maxlen:
            merged[-1] = [merged[-1][0] + " " + r[0], merged[-1][1], r[2]]
        else:
            merged.append(r)
    out = []
    for i, (p, a, b) in enumerate(merged):
        st = (0.0 if a < 0.6 else a - 0.05) if i == 0 else max(out[-1][2], a - 0.05)  # no caption over a wordless hook
        nxt = merged[i + 1][1] - 0.05 if i + 1 < len(merged) else dur - 0.15
        en = min(max(b + 0.3, st + 1.2), nxt, st + 3.1)
        out.append([p, st, en])
    hl = [nfc(h) for h in kb.get("nhan", [])]
    res = []
    for p, a, b in out:
        q = html.escape(p)
        for h in hl:
            if h.lower() in q.lower():
                i = q.lower().index(h.lower()); q = q[:i] + "<b>" + q[i:i + len(h)] + "</b>" + q[i + len(h):]; break
        res.append((q, a, b))
    return res


def voice_pauses(wav, min_len=0.4):
    """Pauses of 0.4 s or more in the edit's voice track, from its energy (same idea as kiem-tra-nhac.sh)."""
    x, sr = read_wav(wav)
    fr = int(0.05 * sr)
    r = np.array([np.sqrt((x[i:i + fr] ** 2).mean()) for i in range(0, len(x) - fr, fr)])
    thr = speech_rms(x, sr) * 0.1
    out, start = [], None
    for i, v in enumerate(list(r) + [1.0]):
        if v < thr and start is None:
            start = i
        elif v >= thr and start is not None:
            if (i - start) * 0.05 >= min_len:
                out.append((round(start * 0.05, 2), round(i * 0.05, 2)))
            start = None
    return out


def tach_nguyen_lieu(src, n, outdir):
    """Split a white-background still with n items in one row into n cut-out PNGs (left to right): tp-0.png … (no Pillow here)."""
    w, h = (int(v) for v in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
                                           capture_output=True, text=True, check=True).stdout.strip().split(",")[:2])
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    img = np.frombuffer(raw, dtype=np.uint8).reshape(h, w, 3)
    mask = img.min(axis=2) < 225
    col = mask.sum(0) > max(2, h * 0.004)
    runs, start = [], None
    for x in range(w + 1):
        on = x < w and col[x]
        if on and start is None:
            start = x
        elif not on and start is not None:
            runs.append([start, x]); start = None
    merged = []  # close small gaps inside one item
    for r in runs:
        if merged and r[0] - merged[-1][1] < w * 0.02:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    big = sorted(sorted(merged, key=lambda r: -mask[:, r[0]:r[1]].sum())[:n])
    outs = []
    for i, (x0, x1) in enumerate(big):
        rows = np.where(mask[:, x0:x1].any(1))[0]
        y0, y1 = max(0, rows[0] - 12), min(h, rows[-1] + 12)
        x0, x1 = max(0, x0 - 12), min(w, x1 + 12)
        dst = os.path.join(outdir, f"tp-{i}.png")
        run([sys.executable, "-X", "utf8", PP.script("edit", "tach-nen-trang.py"), src, dst, "--crop", f"{x1-x0}:{y1-y0}:{x0}:{y0}"])
        outs.append(dst)
    return outs


def tp_overlay(kb, cut, A):
    """Ingredient animation for one flavour (kb["thanh_phan"]): items pop in over the shot as she names them, a copy drops into the cup."""
    tp = kb.get("thanh_phan")
    if not tp:
        return [], [], None
    k = next((i for i, s in enumerate(cut["sents"]) if syl(s["noi"]) == syl(tp["cau"]) and s.get("out")), None)
    if k is None:
        print("!! thanh_phan: không thấy câu", tp["cau"]); return [], [], None
    a, b = cut["sents"][k]["out"]
    nxt = cut["sents"][k + 1]["out"] if k + 1 < len(cut["sents"]) and cut["sents"][k + 1].get("out") else None
    t_rib = (nxt[0] if nxt else b) - 0.05
    t_end = (nxt[1] if nxt else b) + 0.5
    ket_trong = tp.get("ket_trong_cau")
    words = [w for w in cut.get("words", []) if w["sent"] == k]
    muc, n = tp["muc"], len(tp["muc"])
    times = []
    for i, m in enumerate(muc):
        first = syl(m["tu"])[0]
        hit = next((w["a"] for w in words if w["w"] == first and (not times or w["a"] > times[-1])), None)
        times.append(hit if hit is not None else a + (b - a) * (i + 0.3) / n)
    if ket_trong:  # the ribbon closes the same sentence and the overlay ends before the next line (its chip)
        t_rib = times[-1] + 0.7
        t_end = min(b + 0.6, (nxt[0] - 0.1) if nxt else b + 0.6)
    cx, cy = tp.get("coc", [540, 1330])
    goi = os.path.join(A("packs"), "tp-goi.png")
    shutil.copy(T(tp["anh_goi"]), goi)
    src = os.path.join(os.path.dirname(os.path.dirname(A())), tp.get("anh_nguyen_lieu", "")) if tp.get("anh_nguyen_lieu") else ""
    imgs = tach_nguyen_lieu(src, n, A("packs")) if src and os.path.exists(src) else []
    t0 = round(a - 0.15, 3)
    html_ = [f'      <div id="tp" class="clip" data-start="{t0}" data-duration="{round(t_end - t0, 3)}" data-track-index="3" data-layout-allow-overlap data-layout-allow-occlusion>',
             f'        <div class="tp-scrim"></div>',
             f'        <div class="tp-goi"><img src="assets/packs/tp-goi.png" alt=""></div>']
    js = [f'      tl.fromTo("#tp .tp-scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, {t0});',
          f'      tl.fromTo("#tp .tp-goi", {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, {t0});']
    for i, m in enumerate(muc):
        off = i - (n - 1) / 2
        x, y = round(500 + off * 280 - 130), (tp["item_y"] if tp.get("item_y") else round(cy - 640 + abs(off) * 90))  # item_y: one flat row (keeps the face clear)
        img = f'<img src="assets/packs/tp-{i}.png" alt="">' if i < len(imgs) else ""
        html_ += [f'        <div class="tp-item" id="tp-{i}" style="left:{x}px;top:{y}px"><div class="tp-disc">{img}</div>'
                  f'<div class="tp-lab"><b>{html.escape(m["ten"])}</b><span>{html.escape(m.get("phu", ""))}</span></div></div>']
        if img:
            html_ += [f'        <div class="tp-fly" id="tp-f{i}" style="left:{x + 45}px;top:{y + 15}px">{img}</div>']
        ti = round(times[i] - 0.08, 3)
        js += [f'      tl.fromTo("#tp-{i}", {{ y: -50, scale: 0.7, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.35, ease: "power3.out" }}, {ti});']
        if img:
            dx, dy = round(cx - (x + 130)), round(cy - (y + 100))
            js += [f'      tl.fromTo("#tp-f{i}", {{ x: 0, y: 0, scale: 1, opacity: 0 }}, {{ opacity: 1, duration: 0.05 }}, {round(ti + 0.4, 3)});',
                   f'      tl.to("#tp-f{i}", {{ x: {dx}, y: {dy}, scale: 0.18, duration: 0.55, ease: "power2.in" }}, {round(ti + 0.45, 3)});',
                   f'      tl.to("#tp-f{i}", {{ opacity: 0, duration: 0.08 }}, {round(ti + 0.95, 3)});',
                   f'      tl.fromTo("#tp-r{i}", {{ scale: 0.3, opacity: 0.9 }}, {{ scale: 1.5, opacity: 0, duration: 0.45, ease: "power1.out", immediateRender: false }}, {round(ti + 0.98, 3)});']
            html_ += [f'        <div class="tp-ring" id="tp-r{i}" style="left:{cx - 70}px;top:{cy - 70}px"></div>']
    html_ += [f'        <div class="tp-rib" style="top:{round(tp.get("rib_y", cy - 185))}px">{html.escape(tp["ket"])}</div>', "      </div>"]
    js += [f'      tl.fromTo("#tp .tp-rib", {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power2.out" }}, {round(t_rib, 3)});']
    return html_, js, (t0, t_end)


def cmd_dung(rd, plat, quick=False):
    kb, nv = load(rd)
    code, maxlen, px, _ = PLAT[plat]
    cut = J(os.path.join(rd, "cat", "cut.json"))
    hf = os.path.join(rd, f"hf-{plat}")
    A = lambda *p: os.path.join(hf, "assets", *p)
    for d in ("video", "audio", "music", "packs", "vendor"):
        os.makedirs(A(d), exist_ok=True)
    os.makedirs(os.path.join(hf, "compositions"), exist_ok=True)
    tpl = PP.template_ugc()
    shutil.copy(os.path.join(tpl, "assets", "vendor", "gsap-3.14.2.min.js"), A("vendor"))
    if not os.path.isdir(A("fonts")):
        shutil.copytree(os.path.join(tpl, "assets", "fonts"), A("fonts"))
    for x in ("hyperframes.json", "package.json"):
        shutil.copy(os.path.join(tpl, x), hf)
    shutil.copy(os.path.join(rd, "cat", "kol-cut.mp4"), A("video", "kol-cut.mp4"))
    shutil.copy(os.path.join(rd, "cat", "vo-01.wav"), A("audio", "vo-01.wav"))
    music = kb["nhac"]
    shutil.copy(T(music["file"]), A("music", "bed.wav"))
    packs = {x["key"]: x for x in kb.get("the", [])}
    for k, x in packs.items():
        shutil.copy(T(x["anh"]), A("packs", f"{k}.png"))
    shutil.copy(T(kb["anh_chinh"]), A("packs", "chinh.png"))
    fonts = "\n".join(l for l in open(PP.bo_cong_cu("fonts", "font-face.css"), encoding="utf-8").read().splitlines() if l.startswith("@font-face"))
    D = cut["dur"]
    caps = caption_rows(cut, kb, maxlen, D)
    tp_html, tp_js, tp_win = tp_overlay(kb, cut, A)
    if tp_win and kb["thanh_phan"].get("an_phu_de", True):  # the item labels carry those words; captions would cover the cup
        caps = [c for c in caps if not (tp_win[0] - 0.05 <= (c[1] + c[2]) / 2 <= tp_win[1])]
    cap_divs = "\n".join(f'        <div class="cap clip" id="cap-{i+1}" data-start="{a:.2f}" data-duration="{b-a:.2f}">{t}</div>' for i, (t, a, b) in enumerate(caps))
    # voice gain to about -17 LUFS, music lane scaled from the Lotte calibration (bed -13.7 LUFS: body 0.28, hook 0.85, lift 0.42, end 0.53)
    vl, _ = lufs(A("audio", "vo-01.wav"))
    vgain = round(min(3.98, 10 ** ((-17.0 - vl) / 20)), 2)
    k = 10 ** ((-13.7 - music.get("lufs", -13.7)) / 20) * (10 ** ((vl + 20 * np.log10(vgain) + 16.0) / 20))
    calp = os.path.join(rd, f"cal-{plat}.json")  # per-run correction written by the audio step
    cal = J(calp) if os.path.exists(calp) else {"body": 1.0, "hook": 1.0, "end": 1.0}
    # base levels calibrated on the Lotte test (27/11/2026), then corrected per run by cal-<plat>.json
    body, lift = round(0.365 * k * cal["body"], 3), round(0.7 * k * cal["body"] * kb.get("nang_nghi", 1.0), 3)  # +5.6 dB in pauses (0.55 missed quiet spots of the track); kb "nang_nghi" raises it when a pause lands on a quiet bar of the track
    hook, endv = round(1.29 * k * cal["hook"], 3), round(0.82 * k * cal["end"], 3)
    pts = [(0, round(hook / 2, 3)), (0.25, hook), (2.9, hook), (3.6, round((hook + body) / 2, 3)), (3.85, body)]
    for a, b in voice_pauses(A("audio", "vo-01.wav")):
        if a > 3.0 and b <= D - 1.9:  # same window the stem check gates (after the hook, before the last 2 s)
            pts += [(a - 0.15, body), (a, lift), (b - 0.05, lift), (b + 0.1, body)]
    pts += [(D - 2.0, body), (D - 1.7, endv), (D - 1.1, endv), (D - 0.05, 0)]
    pts = sorted({round(t, 3): v for t, v in pts}.items())
    lane = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t, "v": v} for t, v in pts]}]})
    master = html.escape(json.dumps({"version": 1, "nodes": [
        {"type": "gain", "id": "m1", "label": "Loudness trim", "params": {"gain": 0}},
        {"type": "truepeak", "id": "m2", "label": "True peak ceiling", "params": {"ceiling": -1.5, "lookahead": 3, "release": 80}}]}, separators=(",", ":")), quote=True)
    seg_starts = [r["o"] for r in cut["rows"]]
    zoom_js = "\n".join(f'      tl.set("#kol-frame", {{ scale: {1.0 if i % 2 == 0 else 1.07} }}, {o});' for i, o in enumerate(seg_starts))
    chips_html, chip_js = [], []
    for ch in cut["chips"]:
        x = packs[ch["key"]]
        chips_html.append(f'      <div id="chip-{ch["key"]}" class="chip clip" data-start="{ch["start"]:.2f}" data-duration="{ch["end"]-ch["start"]:.2f}" data-track-index="3" data-layout-allow-overlap>'
                          f'<div class="chip-in" style="background:{x["mau"]}"><img src="assets/packs/{ch["key"]}.png" alt=""><b>{html.escape(x["ten"])}</b><span>{html.escape(x["phu"])}</span></div></div>')
        chip_js.append(f'      tl.fromTo("#chip-{ch["key"]} .chip-in", {{ x: -40, scale: 0.9, opacity: 0 }}, {{ x: 0, scale: 1, opacity: 1, duration: 0.24, ease: "power3.out" }}, {ch["start"]:.2f});')
    for n, cd in enumerate(cut["cards"]):
        x = packs.get(cd["the"]) or {"mau": kb.get("mau_chinh", "#1E5BB8"), "phu": kb["san_pham"], "key": "chinh"}
        img = f'assets/packs/{cd["the"] or "chinh"}.png'
        chips_html.append(f'      <div id="card-{n}" class="card clip" data-start="{cd["start"]:.3f}" data-duration="{cd["len"]:.3f}" data-track-index="2" data-layout-allow-overlap>'
                          f'<div class="bg" style="background: {x["mau"]} radial-gradient(120% 80% at 50% 42%, #fff6ea 0%, {x["mau"]} 75%)"></div><img class="pack" src="{img}" alt=""><div class="pill" style="color:{x["mau"]}">{html.escape(x["phu"])}</div></div>')
        chip_js.append(f'      tl.fromTo("#card-{n} .pack", {{ scale: 0.9, y: 30 }}, {{ scale: 1.04, y: 0, duration: {cd["len"]:.3f}, ease: "power1.out" }}, {cd["start"]:.3f});')
    cap_html = f"""<!doctype html>
<html lang="vi"><head><meta charset="UTF-8" /></head><body><template>
      <style>
        #kol-captions {{ position: absolute; inset: 0; pointer-events: none; }}
        #kol-captions .cap {{ position: absolute; left: 70px; right: 150px; bottom: 500px; text-align: center; font-size: {px}px; line-height: 1.3; font-weight: 800; color: #fffdf8; text-wrap: balance; background: rgba(17,17,17,.62); padding: 10px 26px 12px; border-radius: 22px; width: fit-content; margin: 0 auto;
          text-shadow: 0 0 4px #111, 0 0 4px #111, 3px 3px 0 #111, -3px -3px 0 #111, 3px -3px 0 #111, -3px 3px 0 #111, 0 4px 0 #111, 0 -4px 0 #111, 4px 0 0 #111, -4px 0 0 #111; }}
        #kol-captions .cap b {{ color: #ffd36e; font-weight: 800; }}
      </style>
      <div id="kol-captions" data-composition-id="kol-captions" data-width="1080" data-height="1920">
{cap_divs}
      </div>
      <script>
        const tl = gsap.timeline({{ paused: true }});
        document.querySelectorAll("#kol-captions .cap").forEach((el) => {{
          tl.fromTo(el, {{ y: 26, scale: 0.9, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2)" }}, parseFloat(el.dataset.start));
        }});
        window.__timelines["kol-captions"] = tl;
      </script>
</template></body></html>
"""
    idx = f"""<!doctype html>
<html lang="vi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>kol {kb['slug']} {plat}</title>
    <script src="assets/vendor/gsap-3.14.2.min.js"></script>
    <style>
{fonts}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #1b1b1b; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; font-family: "Be Vietnam Pro", sans-serif; color: #fff; -webkit-font-smoothing: antialiased; }}
      #kol-frame {{ position: absolute; inset: 0; transform-origin: 50% 36%; z-index: 1; }}
      #kol-video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #hf-captions {{ z-index: 40; }}
      .chip {{ position: absolute; left: 70px; top: 380px; width: 330px; z-index: 30; }}
      .chip-in {{ display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 18px 16px 20px; border-radius: 34px; box-shadow: 0 14px 30px rgba(0,0,0,.28); text-align: center; }}
      .chip-in img {{ height: 200px; width: auto; display: block; filter: drop-shadow(0 10px 12px rgba(0,0,0,.25)); }}
      .chip-in b {{ font-weight: 800; font-size: 42px; line-height: 1.25; text-wrap: balance; }}
      .chip-in span {{ font-weight: 600; font-size: 32px; line-height: 1.3; opacity: .92; }}
      .card {{ position: absolute; inset: 0; z-index: 20; overflow: hidden; }}
      .card .bg {{ position: absolute; inset: 0; }}
      .card .pack {{ position: absolute; left: 50%; top: 460px; width: 470px; margin-left: -235px; filter: drop-shadow(0 40px 40px rgba(0,0,0,.3)); }}
      .card .pill {{ position: absolute; left: 50%; top: 330px; transform: translateX(-50%); background: #fffdf8; font-weight: 800; font-size: 60px; line-height: 1.2; padding: 14px 40px; border-radius: 999px; box-shadow: 0 12px 26px rgba(0,0,0,.2); white-space: nowrap; }}
      #tp {{ position: absolute; inset: 0; z-index: 25; pointer-events: none; }}
      #tp .tp-scrim {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,10,0,0) 35%, rgba(20,10,0,.32) 100%); opacity: 0; }}
      #tp .tp-goi {{ position: absolute; left: 60px; top: 300px; width: 200px; opacity: 0; }}
      #tp .tp-goi img {{ width: 100%; display: block; filter: drop-shadow(0 16px 18px rgba(0,0,0,.3)); }}
      #tp .tp-item {{ position: absolute; width: 260px; display: flex; flex-direction: column; align-items: center; gap: 10px; opacity: 0; }}
      #tp .tp-disc {{ width: 200px; height: 200px; border-radius: 50%; background: #fffdf8; border: 6px solid {kb.get('mau_chinh', '#E8720C')}; box-shadow: 0 12px 28px rgba(0,0,0,.28); display: flex; align-items: center; justify-content: center; overflow: hidden; }}
      #tp .tp-disc img {{ max-width: 80%; max-height: 80%; display: block; }}
      #tp .tp-lab {{ background: {kb.get('mau_chinh', '#E8720C')}; color: #fff; border-radius: 22px; padding: 8px 14px 10px; text-align: center; box-shadow: 0 10px 22px rgba(0,0,0,.25); }}
      #tp .tp-lab b {{ display: block; font-weight: 800; font-size: 32px; line-height: 1.25; text-wrap: balance; }}
      #tp .tp-lab span {{ display: block; font-weight: 600; font-size: 25px; line-height: 1.3; opacity: .95; }}
      #tp .tp-fly {{ position: absolute; width: 170px; height: 170px; display: flex; align-items: center; justify-content: center; opacity: 0; }}
      #tp .tp-fly img {{ max-width: 100%; max-height: 100%; display: block; }}
      #tp .tp-ring {{ position: absolute; width: 140px; height: 140px; border-radius: 50%; border: 6px solid #ffd36e; opacity: 0; }}
      #tp .tp-rib {{ position: absolute; left: 0; right: 0; margin: 0 auto; width: fit-content; background: #fffdf8; color: #B4500B; font-weight: 800; font-size: 38px; line-height: 1.25; padding: 12px 30px; border-radius: 999px; box-shadow: 0 12px 26px rgba(0,0,0,.22); opacity: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920" data-fx-chain="{master}">
      <div id="kol-frame">
        <video id="kol-video" class="clip" src="assets/video/kol-cut.mp4" data-start="0" data-duration="{D}" data-track-index="0" muted playsinline></video>
      </div>
{chr(10).join(chips_html)}
{chr(10).join(tp_html)}
      <div id="hf-captions" data-composition-id="kol-captions" data-composition-src="compositions/captions.html" data-track-kind="captions" data-start="0" data-duration="{D}" data-track-index="4" data-width="1080" data-height="1920"></div>
      <audio id="vo-01" src="assets/audio/vo-01.wav" data-audio-group="voiceover" data-start="0" data-duration="{D}" data-track-index="5" data-volume="{vgain}"></audio>
      <hf-audio-group id="music" data-label="Music bed"></hf-audio-group>
      <audio id="music-bed" src="assets/music/bed.wav" data-audio-group="music" data-start="0" data-duration="{D}" data-track-index="10" data-volume="1"
        data-automation='{lane}'></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{zoom_js}
{chr(10).join(chip_js)}
{chr(10).join(tp_js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(os.path.join(hf, "compositions", "captions.html"), "w", encoding="utf-8", newline="\n").write(cap_html)
    open(os.path.join(hf, "index.html"), "w", encoding="utf-8", newline="\n").write(idx)
    run(["node", PP.carve_mjs(), "--comp", os.path.join(hf, "index.html"), "--bed", "music-bed",
         "--voice", "vo-01", "--strength", "0.45", "--core", PP.bo_cong_cu("hyperframes-core")], cwd=TEAM)
    if quick:
        return
    subprocess.run(HF + ["check", "."], cwd=hf, shell=False)
    times = [0.4] + [round(c[1] + 0.4, 2) for c in caps[2::3]] + [round(cd["start"] + 1.0, 2) for cd in cut["cards"]]
    subprocess.run(HF + ["snapshot", ".", "--at", ",".join(str(x) for x in sorted(set(times))[:8]), "--no-end", "--describe", "false", "-o", os.path.join(rd, "qa", f"snap-{plat}")], cwd=hf)
    print("voice gain", vgain, "· music body", body, "· captions", len(caps), "· snapshots", os.path.join(rd, "qa", f"snap-{plat}", "contact-sheet.jpg"))


# ---------- 5. am ----------
def cmd_am(rd, plat):
    """Stems + kiem-tra-nhac.sh; up to 3 rounds that re-level the bed (body 11 dB, hook 4.5 dB, end 4 dB under the voice)."""
    calp = os.path.join(rd, f"cal-{plat}.json")
    for rnd in range(3):
        rep_txt = stems_and_check(rd, plat)
        med = re.search(r"median (-?[\d.]+) dB under the voice", rep_txt)
        hk = re.search(r"hook 0-3 s: music (-?[\d.]+) dB under", rep_txt)
        en = re.search(r"end \(last 2 s\): music (-?[\d.]+) dB under", rep_txt)
        ok = "RESULT PASS" in rep_txt and hk and 3.0 <= float(hk.group(1)) <= 6.0
        if ok or not med:
            break
        cal = J(calp) if os.path.exists(calp) else {"body": 1.0, "hook": 1.0, "end": 1.0}
        cal["body"] *= 10 ** ((float(med.group(1)) - 11.0) / 20)
        if hk: cal["hook"] *= 10 ** ((float(hk.group(1)) - 4.5) / 20)
        if en: cal["end"] *= 10 ** ((float(en.group(1)) - 4.0) / 20)
        W(calp, {k2: round(v, 3) for k2, v in cal.items()})
        print(f"round {rnd + 1}: re-level bed {cal}")
        cmd_dung(rd, plat, quick=True)
    st = os.path.join(rd, "stems", plat)
    out = subprocess.run(["ffmpeg", "-v", "info", "-i", os.path.join(st, "voice.wav"), "-i", os.path.join(st, "music.wav"), "-filter_complex", "amix=inputs=2:normalize=0,ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    mix = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])
    vo, _ = lufs(os.path.join(st, "voice.wav"))
    trims = {"co_nhac": round(-14.0 - mix - 0.6, 1), "khong_nhac": round(-14.0 - vo - 0.6, 1)}
    W(os.path.join(st, "trim.json"), trims)
    open(os.path.join(st, "kiem-tra-nhac.txt"), "w", encoding="utf-8").write(rep_txt)
    print(rep_txt); print("mix", mix, "voice", vo, "trims", trims)


def stems_and_check(rd, plat):
    hf = os.path.join(rd, f"hf-{plat}")
    src = open(os.path.join(hf, "index.html"), encoding="utf-8").read()
    head = src[:src.index("<body>")].replace("width=1080, height=1920", "width=180, height=320").replace("width: 1080px; height: 1920px", "width: 180px; height: 320px")
    root = re.search(r'<div id="root"[^>]*>', src, re.S).group(0)
    root = re.sub(r'\s*data-fx-chain="[^"]*"', "", root).replace('data-width="1080" data-height="1920"', 'data-width="180" data-height="320"')
    parts = {"voice": re.search(r'<audio id="vo-01".*?</audio>', src, re.S).group(0),
             "music": re.search(r'<hf-audio-group id="music".*?</hf-audio-group>\s*<audio id="music-bed".*?</audio>', src, re.S).group(0)}
    st = os.path.join(rd, "stems", plat); os.makedirs(st, exist_ok=True)
    for name, body in parts.items():
        d = os.path.join(rd, "qa", f"stem-{plat}-{name}")
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(os.path.join(hf, "assets"), os.path.join(d, "assets"), ignore=shutil.ignore_patterns("video", "packs"))
        for x in ("hyperframes.json", "package.json"):
            shutil.copy(os.path.join(hf, x), d)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(
            f'{head}<body>\n    {root}\n      {body}\n    </div>\n    <script>window.__timelines["main"] = gsap.timeline({{ paused: true }});</script>\n  </body>\n</html>\n')
        run(HF + ["render", ".", "-q", "draft", "-w", "2", "-f", "10", "-o", os.path.join(d, "out.mp4")], cwd=d)
        run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "out.mp4"), "-vn", "-ac", "2", "-ar", "48000", os.path.join(st, f"{name}.wav")])
    r = subprocess.run(["bash", PP.script("edit", "kiem-tra-nhac.sh"), os.path.join(st, "voice.wav"), os.path.join(st, "music.wav")],
                       cwd=TEAM, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout + r.stderr


# ---------- 6. xuat ----------
def cmd_xuat(rd, plat, nhanh=False):
    hf = os.path.join(rd, f"hf-{plat}")
    fin = os.path.join(hf, "final")
    tr = J(os.path.join(rd, "stems", plat, "trim.json"))
    if plat == "tiktok" and nhanh:  # one render; the no-music file reuses its exact frames (stream copy) with the voice stem
        s = open(os.path.join(hf, "index.html"), encoding="utf-8").read()
        s = re.sub(r'(&quot;label&quot;:&quot;Loudness trim&quot;,&quot;params&quot;:\{&quot;gain&quot;:)(-?[0-9.]+)', lambda m: m.group(1) + str(tr["co_nhac"]), s)
        open(os.path.join(hf, "index.html"), "w", encoding="utf-8", newline="\n").write(s)
        os.makedirs(fin, exist_ok=True)
        run(HF + ["render", ".", "-q", "delivery", "-w", os.environ.get("HF_WORKERS", "4"), "-f", "30", "-o", os.path.join(fin, "tiktok.mp4")], cwd=hf)
        vo = os.path.join(rd, "stems", plat, "voice.wav")
        g = round(-14.0 - lufs(vo)[0] + 0.3, 1)  # +0.3 dB: the limiter takes about that back
        run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(fin, "tiktok.mp4"), "-i", vo, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"volume={g}dB,alimiter=limit=0.79:attack=2:release=60:level=disabled,aresample=48000",  # the stem has no master limiter
             "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", os.path.join(fin, "tiktok-khong-nhac.mp4")])
        files = ["tiktok.mp4", "tiktok-khong-nhac.mp4"]
    elif plat == "tiktok":
        run(["bash", PP.script("edit", "render-both.sh"), hf, "tiktok", "delivery", fin, str(tr["co_nhac"]), str(tr["khong_nhac"])], cwd=TEAM)
        files = ["tiktok.mp4", "tiktok-khong-nhac.mp4"]
    else:
        s = open(os.path.join(hf, "index.html"), encoding="utf-8").read()
        s = re.sub(r'(&quot;label&quot;:&quot;Loudness trim&quot;,&quot;params&quot;:\{&quot;gain&quot;:)(-?[0-9.]+)', lambda m: m.group(1) + str(tr["co_nhac"]), s)
        open(os.path.join(hf, "index.html"), "w", encoding="utf-8", newline="\n").write(s)
        run(HF + ["render", ".", "-q", "delivery", "-w", os.environ.get("HF_WORKERS", "4"), "-f", "30", "-o", os.path.join(fin, f"{plat}.mp4")], cwd=hf)
        files = [f"{plat}.mp4"]
    for f in files:  # last-mile loudness: gain on the audio, picture untouched
        p = os.path.join(fin, f)
        i, _ = lufs(p)
        if i is not None and abs(i + 14.0) > 0.5:
            g = round(-14.0 - i, 1)
            # 28/11/2026: a quiet render took +8.8 dB and hit +7.2 dBTP (alimiter still left +0.9), so a gain over 2 dB goes through loudnorm with a -2 dBTP ceiling
            af = "loudnorm=I=-14:TP=-2:LRA=11,aresample=48000" if g > 0 else f"volume={g}dB"  # any boost can push the peak over -1 dBTP (+0.3 seen with +1.3 dB)
            run(["ffmpeg", "-v", "error", "-y", "-i", p, "-map", "0", "-c:v", "copy", "-af", af, "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", p + ".tmp.mp4"])
            os.replace(p + ".tmp.mp4", p)
        subprocess.run(["bash", PP.script("edit", "kiem-tra-video.sh"), p, plat], cwd=TEAM)


# ---------- 7. giao ----------
def cmd_giao(rd, plat):
    kb, nv = load(rd)
    code = PLAT[plat][0]
    stamp = datetime.datetime.now().strftime("%d-%m-%Y %Hh%M")
    label = kb.get("nhan_giao", f"{nv['ten'].lower()} {kb['slug']}")
    thu = os.environ.get("KOL_THU") == "1"  # test run: deliver to qa/thu-giao, no tracker row
    dst = os.path.join(rd, "qa", "thu-giao", f"{code} {label} ({stamp})") if thu else T("results", plat, f"{code} {label} ({stamp})")
    os.makedirs(os.path.join(dst, "xem VS Code"), exist_ok=True)
    fin = os.path.join(rd, f"hf-{plat}", "final")
    names = ["tiktok", "tiktok-khong-nhac"] if plat == "tiktok" else [plat]
    for n in names:
        o = os.path.join(dst, f"{n} {stamp}.mp4")
        shutil.copy(os.path.join(fin, f"{n}.mp4"), o)
        run(["ffmpeg", "-v", "error", "-y", "-i", o, "-map", "0", "-c:v", "copy", "-c:a", "libmp3lame", "-q:a", "2", os.path.join(dst, "xem VS Code", f"{n} {stamp} (xem VS Code).mp4")])
    run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", os.path.join(fin, f"{names[0]}.mp4"), "-frames:v", "1", "-q:v", "2", os.path.join(dst, f"anh-bia {stamp}.jpg")])
    for kind in ("caption", "tips"):  # Claude writes these into the run folder first
        src = os.path.join(rd, f"{kind}-{plat}.txt")
        if os.path.exists(src):
            txt = open(src, encoding="utf-8").read().replace("{{STAMP}}", stamp)  # file names in the tips carry the delivery stamp
            open(os.path.join(dst, f"{'1 caption' if kind == 'caption' else '2 tips-trick'} {plat} {stamp}.txt"), "w", encoding="utf-8").write(txt)
        else:
            print(f"!! thiếu {src}")
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(fin, f"{names[0]}.mp4")], capture_output=True, text=True).stdout.strip()
    row = [datetime.date.today().strftime("%d-%m-%Y"), kb["slug"], plat, "", f"KOL AI {nv['ten']}: {kb.get('goc', '')}", kb.get("hook_id", "KOL"),
           kb["canh"][0]["noi"], f"{plat} 9:16 · người mẫu AI nói · có nhạc" + (" + không nhạc" if plat == "tiktok" else ""), f"{float(dur):.1f}",
           f"Google Flow ({nv['flow']['model_video']}), HyperFrames 0.8.177, ElevenLabs", kb.get("credit_flow", ""), "0", kb.get("link", "[LINK]")] + [""] * 9 + [PP.rel(dst)]
    import csv, io
    buf = io.StringIO(); csv.writer(buf).writerow(row)
    if thu:
        print("thu, tracker row would be:", buf.getvalue().strip()); print("giao (thu):", dst); return
    os.makedirs(os.path.dirname(PP.tracker(plat)), exist_ok=True)
    with open(PP.tracker(plat), "a", encoding="utf-8", newline="") as f:
        f.write(buf.getvalue())
    print("giao:", dst)
    subprocess.run([sys.executable, "-I", "-X", "utf8", PP.script("phone", "trang-dien-thoai.py"), "--missing"], cwd=TEAM, env=PP.child_env())


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(1)
    cmd, rd = a[0], os.path.abspath(a[1])
    if cmd == "prompt": cmd_prompt(rd)
    elif cmd == "flow": cmd_flow(rd, int(a[a.index("--cap") + 1]) if "--cap" in a else 100)
    elif cmd == "kiem": cmd_kiem(rd)
    elif cmd == "cat": cmd_cat(rd)
    elif cmd == "dung": cmd_dung(rd, a[2])
    elif cmd == "am": cmd_am(rd, a[2])
    elif cmd == "xuat": cmd_xuat(rd, a[2])
    elif cmd == "giao": cmd_giao(rd, a[2])
    elif cmd == "ghep": ghep(rd)
    elif cmd == "doi_giong": doi_giong(rd)
    elif cmd == "nhanh":  # fast mode: check -> cut -> build -> audio -> one render -> deliver, no stops
        import time
        t0 = time.time()
        for name, fn in (("doi_giong", lambda: doi_giong(rd)), ("kiem", lambda: cmd_kiem(rd)), ("cat", lambda: cmd_cat(rd)), ("dung", lambda: cmd_dung(rd, a[2])),
                         ("am", lambda: cmd_am(rd, a[2])), ("xuat", lambda: cmd_xuat(rd, a[2], nhanh=True)), ("giao", lambda: cmd_giao(rd, a[2]))):
            fn()
            print(f"== {name} xong · {time.time() - t0:.0f} s", flush=True)
    else:
        print(__doc__); sys.exit(1)
