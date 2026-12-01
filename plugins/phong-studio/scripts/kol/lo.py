"""Batch runner for KOL videos of a known character and product (owner 02/12/2026, speed-up items 2-5).

One batch file (lo.json) lists the runs. Each run folder already has its kich-ban.json with a "trang_thai" and a "khung_en"
(the start-image description) on every scene. Then:

  python -X utf8 $S/kol/lo.py kiem <lo.json>            ($S = <plugin>/scripts; run in the workspace or set PHONG_HOME)
      Checks every run before anything is made: story-state order, scene length, missing fields, a cutaway used twice in
      the batch. Writes each run's flow-prompts.md (kol.py prompt) and anh-prompts.md (start images with their references).
  python -X utf8 $S/kol/lo.py anh <lo.json> [--dry-run]          (0 credits, may run BEFORE the owner's OK: item 2)
      One Flow worker session makes every start image of the batch (+ "anh_them" stills), runs qa/soat_khung.py per video
      and regenerates failed frames for free. Run it with run_in_background.
  python -X utf8 $S/kol/lo.py clip <lo.json> [--dry-run]         (spends credits: only after the owner's OK and cap)
      One Flow worker session submits every clip of the batch (10 s apart), downloads each clip as soon as it is ready,
      runs qa/soat_clip.py on it and remakes a FAIL once within the cap (item 5). Run it with run_in_background.
  python -X utf8 $S/kol/lo.py theo-doi <lo.json> [--dung]
      Watches the clips. "CLIP" per gated clip, "RUN XONG <run>" when a run has all its clips. With --dung it starts the
      post-production chain of each finished run at once (tho.py x1.2 -> xong.sh with the judge once, GK=1), two at a time.
      Use it as the Monitor command.
  --dry-run (anh, clip): write the worker job file and stop; no Chrome, no credits.

lo.json (paths are workspace-relative):
{"ten": "Linh × miến gà · lô 03/12", "nhan_vat": "linh", "san_pham_slug": "mien-ga", "flow_project": "Linh · miến gà · lô 03/12", "cap": 700,
 "runs": [{"run": "kol/linh/mien-ga-9", "che_do": "vlog|bamgio|none", "broll": "none", "pov": false}, ...],
 "anh_them": [{"ra": "san-pham/mien-ga/kho-xen/x01.png", "refs": ["..."], "prompt": "..."}]}
The product (san-pham/<slug>/san-pham.json, slug from each kich-ban.json "san_pham_slug" or the batch's) gives the story
states, the reference photos ("ref.sheet" for every scene with the product, "ref.theo_trang_thai" per state) and the
product-specific check lines ("kiem_en").
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import phong_paths as PP  # noqa: E402
import trang_thai as TT  # noqa: E402

TEAM = PP.workspace()
PY = [sys.executable, "-X", "utf8"]
KOL = os.path.join(HERE, "kol.py")
QA = os.path.join(HERE, "qa")
HAU_KY = os.path.join(HERE, "hau-ky")
SP = {}  # the batch's product (san-pham.json), loaded by load()


def P(p):
    return PP.R(p)


def load(lo):
    b = json.load(open(lo, encoding="utf-8"))
    nv = json.load(open(P(f"kol/{b['nhan_vat']}/nhan-vat.json"), encoding="utf-8"))
    runs = []
    for r in b["runs"]:
        kb = json.load(open(os.path.join(P(r["run"]), "kich-ban.json"), encoding="utf-8"))
        runs.append((r, kb))
    slugs = {PP.san_pham_slug(kb, b) for _, kb in runs} - {""}
    if len(slugs) > 1:
        sys.exit(f"one batch = one product; the runs name {', '.join(sorted(slugs))}")
    SP.clear()
    if slugs:
        SP.update(PP.san_pham(slugs.pop()))
        TT.nap_san_pham(SP)
    return b, nv, runs


def _ref(sp):
    return sp.get("ref") or {}


def refs_for(c, kb, nv, hs):
    t = TT.tt(c)
    out = []
    if t.get("goc") in ("truoc", "nghieng"):
        out.append(f"{hs}/mat-360/A1.png")
    ph = t.get("phong")
    if ph and ph != "ngoai":
        out.append(f"{hs}/nha/{ph}.png" if os.path.isfile(P(f"{hs}/nha/{ph}.png")) else f"{hs}/nha/{ph[:2]}.png")
    if t.get("hop", "khong") != "khong":
        out += kb.get("ref_sp") or ([_ref(SP)["sheet"]] if _ref(SP).get("sheet") else [])
    if t.get("goc") in ("truoc", "nghieng"):
        phuc = {"o_nha": "O1", "ra_ngoai": "O2"}.get(t.get("trang_phuc"))
        if phuc:
            out.append(f"{hs}/do-dung/{phuc}.png")
        if t.get("mat") and t["mat"] != "A1":
            out.append(f"{hs}/mat-360/{t['mat']}.png")
    per_state = _ref(SP).get("theo_trang_thai") or {}  # e.g. {"chin": "<photo of the finished product>"}
    if t.get("hop") in per_state:
        out.append(kb.get("ref_chin") if t["hop"] == "chin" and kb.get("ref_chin") else per_state[t["hop"]])
    out += c.get("ref_them", [])
    return [P(x) for x in out[:4]]  # Nano Banana in Flow takes a few references; the first ones matter most


def anh_prompt(c, kb, nv):
    t = TT.tt(c)
    kind = {"tay": "close-up ", "pov": "first-person POV "}.get(t.get("goc"), "")
    sp = (kb.get("san_pham_en") or SP.get("san_pham_en") or nv.get("san_pham_en", "")) if t.get("hop", "khong") != "khong" else ""
    bits = [f"Photorealistic vertical 9:16 {kind}smartphone photo.", TT.chu_the_en(c, nv), TT.cau_en(c, nv, anh=True),
            c.get("khung_en", ""), sp, "Natural skin, slight smartphone grain. No text overlay, no watermark, no other people."]
    return " ".join(b for b in bits if b)


def cmd_kiem(lo):
    b, nv, runs = load(lo)
    hs = f"kol/{b['nhan_vat']}/ho-so"
    bad, xen_seen = 0, {}
    batch = {os.path.normcase(P(r["run"])) for r in b["runs"]}
    for d in sorted(os.listdir(P(f"kol/{b['nhan_vat']}"))):  # owner 01/12: no video reuses another video's cutaway shot
        f = P(f"kol/{b['nhan_vat']}/{d}/kich-ban.json")
        if os.path.isfile(f) and os.path.normcase(os.path.dirname(f)) not in batch:
            for x in json.load(open(f, encoding="utf-8")).get("xen", []):
                xen_seen[x.get("file") or x.get("anh")] = d
    for r, kb in runs:
        rd = P(r["run"])
        name = os.path.basename(rd)
        loi = TT.kiem_truoc(kb, nv)
        for i, c in enumerate(kb["canh"], 1):
            if not c.get("khung_en"):
                loi.append(f"cảnh {i}: thiếu khung_en (mô tả ảnh khung)")
            n = len(c["noi"].split())
            if n > 24:
                loi.append(f"cảnh {i}: {n} tiếng (> 24), Flow hay nuốt chữ")
            c["khung"] = c.get("khung") or f"{r['run']}/khung/khung-{i}.png"
        for x in kb.get("xen", []):
            k = x.get("file") or x.get("anh")
            if k in xen_seen:
                loi.append(f"cảnh xen {os.path.basename(k)} đã dùng ở {xen_seen[k]} (owner: mỗi video cảnh xen riêng)")
            xen_seen[k] = name
        json.dump(kb, open(os.path.join(rd, "kich-ban.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        subprocess.run(PY + [KOL, "prompt", rd], cwd=TEAM, capture_output=True, env=PP.child_env())
        md = [f"# Ảnh khung · {name} (Nano Banana 2.1, 9:16, x1, 0 credit)", ""]
        for i, c in enumerate(kb["canh"], 1):
            md += [f"## Khung {i} -> {P(c['khung'])}", "Tham chiếu: " + " | ".join(refs_for(c, kb, nv, hs)), "",
                   "```", anh_prompt(c, kb, nv), "```", ""]
        open(os.path.join(rd, "anh-prompts.md"), "w", encoding="utf-8").write("\n".join(md))
        print(f"{name}: {len(kb['canh'])} cảnh · " + ("OK" if not loi else f"{len(loi)} lỗi"))
        for l in loi:
            print("   ", l)
        bad += len(loi)
    return bad


def job_anh(b, runs):
    refs = sorted({x for r, _ in runs for line in open(os.path.join(P(r["run"]), "anh-prompts.md"), encoding="utf-8")
                   if line.startswith("Tham chiếu: ") for x in line[12:].strip().split(" | ") if x}
                  | {P(x) for a in b.get("anh_them", []) for x in a.get("refs", [])})
    vids = "\n".join(f"   {k}. {os.path.basename(r['run'])}: {os.path.join(P(r['run']), 'anh-prompts.md')}" for k, (r, _) in enumerate(runs, 1))
    them = ""
    if b.get("anh_them"):
        rows = "\n".join(f"   - save as {P(a['ra'])} · references: {' | '.join(P(x) for x in a.get('refs', [])) or 'none'} · prompt: {a['prompt']}"
                         for a in b["anh_them"])
        look = (SP.get("kiem_en") or {}).get("anh_them", "the product and its label match the product reference")
        them = f"\n6. Extra stills (Nano Banana 2.1, {b.get('anh_them_ti_le', '9:16')}, x1, 0 credits), after the videos' images. Look at each: {look}, no garbled text, natural hands; regenerate (free, at most twice) if not.\n{rows}"
    return f"""{b['ten']} · ẢNH KHUNG
Task: make the START IMAGES of {len(runs)} short videos in Google Flow in the owner's Chrome. IMAGES ONLY with Nano Banana 2.1 (0 credits). Do NOT make any video. Post nothing. Do not save any character. The small AI mark Flow puts on its images and clips (a grey "AI" chip or a sparkle) is expected and must stay: never regenerate, crop or cover anything because of it.
Our own references (AI character {_ten(b)}, her home, the brand's product photos): accepting Flow's "Quyền sử dụng hình ảnh này" dialog is approved.
Read the flow-browser skill first ({FLOW_SKILL}: Flow browser access and the download workaround).
1. tabs_context_mcp, then a NEW tab at https://flow.google.com/ . Open the project "{b['flow_project']}" (create it if it does not exist).
2. Upload each reference once (skip ones already in the project):
{chr(10).join('   ' + x for x in refs)}
3. Videos, in this order (each file holds one "## Khung N -> <save path>" block per scene, a "Tham chiếu:" line with its references, and the prompt in a ``` block):
{vids}
   For every block: Image, Nano Banana 2.1, 9:16, x1, references = the files on its "Tham chiếu" line, prompt = the text inside its ``` block, copied whole. Submit the next image while the previous ones render (about 10 s between submits), never wait idle.
4. Save each finished image to the path in its heading (create folders; copy from the page if Chrome blocks downloads). If that file exists, rename the old one to khung-N-cu.png first.
5. When all images of one video are saved, run: python -X utf8 "{os.path.join(QA, 'soat_khung.py')}" "<the video's folder>"
   One line per scene. PASS: keep. YEU or FAIL: regenerate that image (free) with the same references and prompt plus the sentences of its "SỬA:" line appended at the end, save it, and run the check again with --canh N. At most 2 regenerations per scene; for YEU keep the image with the higher "mặt" score. A "KỊCH BẢN:" line is a script problem: do not fix it, report it.{them}
7. Close your tab. Print per scene: path, check result, face score, regenerations and why, anything odd. Credits spent must be 0.
"""


def job_clip(b, runs):
    n = sum(len(kb["canh"]) for _, kb in runs)
    watch = (SP.get("kiem_en") or {}).get("clip") or ("the product follows the story (it never appears before the story allows it "
                                                      "and never goes back to an earlier state); the label is not garbled")
    vids = []
    for k, (r, kb) in enumerate(runs, 1):
        rd = P(r["run"])
        vids.append(f"   {k}. {os.path.basename(rd)}: prompts {os.path.join(rd, 'flow-prompts.md')}; scene N start image {os.path.join(rd, 'khung', 'khung-N.png')}; "
                    f"save as {os.path.join(rd, 'flow', 'clips', 'canh-N.mp4')} (N = 1..{len(kb['canh'])}); gate: python -X utf8 \"{os.path.join(QA, 'soat_clip.py')}\" \"<clip>\" \"{rd}\" N")
    return f"""{b['ten']} · CLIP
Task: make the clips of {len(runs)} short videos ({n} clips) in Google Flow in the owner's Chrome, as fast as possible, downloading each clip as soon as it is ready. Post nothing. Do not save any character. The small AI mark Flow puts on its images and clips (a grey "AI" chip or a sparkle) is expected and must stay: never regenerate, crop or cover anything because of it.
Owner-approved Flow credit cap for this whole task: {b['cap']} ({n} clips x 24 = {n * 24}; the rest only for remakes). Read the cost Flow shows before each generation; stop and report if the next one would pass the cap.
Our own references (AI character {_ten(b)}, her home, the brand's product photos): accepting Flow's "Quyền sử dụng hình ảnh này" dialog is approved.
Read the flow-browser skill first ({FLOW_SKILL}: Flow browser access and the download workaround; a tile failing with "hoạt động bất thường" is refunded: click its "Thử lại" once, right away, in this session).
Every clip: Video, "Omni 1.2 Flash", 9:16, 8 s, x1, Frames to Video, start image = that scene's start image (already in the project "{b['flow_project']}"; upload it from its path if missing), prompt = the text inside the ``` block under "## Cảnh N" of that video's flow-prompts.md, copied whole. Check the start-frame picker each time. Never extend or join. If Flow blocks a clip for policy, do not resubmit; report it.
Speed rules (owner 02/12/2026):
- About 10 s between two submits. Never wait idle: submit video 1's clips, then video 2's, and so on.
- After every group of submits, and whenever nothing is left to submit, sweep the project for finished clips and download each one at once (720p original, no upscale) to its path. If that file exists, rename the old one to canh-N-cu.mp4 first.
- Right after saving a clip, run its gate command. PASS or YEU: keep it. FAIL: if this scene was not remade yet and one more clip stays within the cap, rename the clip to canh-N-cu.mp4 and resubmit the same scene from the same start image with its prompt plus the "SỬA:" sentences appended at the end. At most one remake per scene; otherwise keep it and report.
- Also watch each clip once yourself: she says her line; hands come from where her body is; {watch}. A logic error you see counts as FAIL (same remake rule; append a sentence that says what must NOT happen).
Videos, in this order:
{chr(10).join(vids)}
End: close your tab. Print per clip: path, gate result, remakes and why, credits spent and refunded, anything odd.
"""


def _ten(b):
    try:
        return PP.nhan_vat(b["nhan_vat"]).get("ten", b["nhan_vat"])
    except (OSError, KeyError):
        return b["nhan_vat"]


FLOW_SKILL = PP.plug("skills", "flow-browser", "SKILL.md")


def run_worker(job_text, path, dry=False):
    open(path, "w", encoding="utf-8").write(job_text)
    print("job:", path)
    if dry:
        print("dry run: the job file is written; no Flow worker started")
        return
    subprocess.run(PY + [os.path.join(HERE, "..", "flow-worker", "flow-worker.py"), "chay", path], cwd=TEAM, env=PP.child_env())


def cmd_theo_doi(lo, dung):
    b, nv, runs = load(lo)
    start, seen, done, procs, queue = time.time(), set(), set(), {}, []
    want = {r["run"]: [os.path.join(P(r["run"]), "flow", "clips", f"canh-{i}.mp4") for i in range(1, len(kb["canh"]) + 1)] for r, kb in runs}
    cfg = {r["run"]: r for r, _ in runs}
    while True:
        for run, clips in want.items():
            if run in done:
                continue
            ok = 0
            for i, c in enumerate(clips, 1):
                mk = os.path.join(P(run), "qa", "soat-clip", f"canh-{i}.txt")
                if not (os.path.isfile(c) and os.path.isfile(mk) and os.path.getmtime(mk) >= os.path.getmtime(c) - 1):
                    continue
                kq = open(mk, encoding="utf-8").read().split()[0]
                if (run, i, kq) not in seen:
                    seen.add((run, i, kq))
                    print(f"CLIP {os.path.basename(P(run))} canh-{i} {kq} {time.strftime('%H:%M')}")
                ok += kq in ("PASS", "YEU")
            if ok == len(clips):
                done.add(run)
                print(f"RUN XONG {run} {time.strftime('%H:%M')}")
                if dung:
                    queue.append(run)
        for run, p in list(procs.items()):
            if p.poll() is not None:
                print(f"DUNG XONG {run} exit {p.returncode} (log {os.path.join(P(run), 'lo-dung.log')})")
                del procs[run]
        while queue and len(procs) < 2:  # two renders at a time: more starves the laptop's RAM
            run = queue.pop(0)
            r = cfg[run]
            env = PP.child_env(HE_SO="1.2", GK=os.environ.get("LO_GK", "1"), **({"POV": "1"} if r.get("pov") else {}))
            q = lambda p: p.replace("\\", "/")  # bash -c: forward slashes
            sh = (f'python -X utf8 "{q(os.path.join(QA, "mat_nhan_vat.py"))}" "{run}" 2>&1 | grep -v WARN; '
                  f'python -X utf8 "{q(os.path.join(HAU_KY, "tho.py"))}" "{run}" | tail -6 && '
                  f'bash "{q(os.path.join(HAU_KY, "xong.sh"))}" "{run}" {r.get("che_do", "none")} {r.get("broll", "none")}')
            procs[run] = subprocess.Popen(["bash", "-c", sh], cwd=TEAM, env=env,
                                          stdout=open(os.path.join(P(run), "lo-dung.log"), "w", encoding="utf-8"), stderr=subprocess.STDOUT)
            print(f"DUNG BAT DAU {run} {time.strftime('%H:%M')}")
        if len(done) == len(want) and not procs and not queue:
            print("LO XONG")
            return
        time.sleep(5)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    lo = os.path.abspath(a[1])
    if a[0] == "kiem":
        sys.exit(1 if cmd_kiem(lo) else 0)
    elif a[0] == "anh":
        if cmd_kiem(lo):
            sys.exit("fix the script problems above first")
        b, nv, runs = load(lo)
        run_worker(job_anh(b, runs), os.path.splitext(lo)[0] + "-anh.txt", dry="--dry-run" in a)
    elif a[0] == "clip":
        b, nv, runs = load(lo)
        miss = [c["khung"] for _, kb in runs for c in kb["canh"] if not os.path.isfile(P(c.get("khung", "-")))]
        if miss:
            sys.exit("start images missing (run `anh` first): " + ", ".join(miss))
        run_worker(job_clip(b, runs), os.path.splitext(lo)[0] + "-clip.txt", dry="--dry-run" in a)
    elif a[0] == "theo-doi":
        cmd_theo_doi(lo, "--dung" in a)
    else:
        sys.exit(__doc__)
