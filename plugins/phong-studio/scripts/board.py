#!/usr/bin/env python3
"""The room's board: who is doing what, what waits for the owner, what comes next. Stdlib only.

State: <workspace>/.phong/board.json   (workspace = --home, else $PHONG_HOME, else the nearest folder at or
       above the current one that has .phong/, else the current folder)
History for ETA: <workspace>/.phong/history.jsonl (see eta.py)

A job is one stage of one product done by one agent. Status: queued | running | waiting_gate | done | blocked.
Only running jobs hold an agent lane; a job waiting at a gate or blocked frees its lane so the agent can
take other work, and goes back to running (or to the front of the queue) when the gate passes.
At most 2 products are in flight (config "max_products" in .phong/config.json can change it).

Commands (all print JSON unless noted):
  plan    --slug S --product "Tên" --mode gon|kol|review --platforms tiktok,facebook [--skip bible,trend]
          [--gates 4|none] [--due ISO] [--slot 2026-W50/T2-1]
                                             queue the standard flow (FLOWS) with its gate stops
                                             (--gates keeps only the listed gate stops; weekly schedule)
  add     --slug S --stage ST [--product P --mode M --platforms a,b --agent A --after ID,ID|prev --note N
          --due ISO --slot X]
  due     --slug S --at ISO|none [--slot X]  set the deadline (and slot) of every unfinished job of a product
  start   ID [--force]                       queued -> running (checks deps, lane, product limit)
  start   --slug S --stage ST [...add opts]  add and start in one go
  progress ID PCT [--note N]
  gate    ID 0|1|2|3|4|"Cổng …" [--note N]   -> waiting_gate (Chờ bạn); 0 = Cổng 0 · Tài nguyên (mode review);
                                             a job gated before it ever started goes back to the queue fresh
  gate    ID --pass [--answer A]             gate answered: back to running, or front of the queue
  finish  ID [--skip-gate]                   -> done, or waiting_gate when planned with a gate stop
  block   ID --reason R  /  unblock ID       -> blocked / back to the queue
  drop    ID                                 remove a job (cancelled)
  next    [--start] [--json]                 which queued jobs can go to which idle agent now
  status  [--short] [--json]                 summary (text)
  render                                     the board as a Vietnamese terminal table (text)
  init                                       create an empty .phong/board.json (setup)
  export  [--out FILE] [--artifact-doc]      JSON for the phone board page (bang/hien-tai; skills/phong/references/van-hanh.md)

Deadlines (weekly schedule, scripts/lich_tuan.py): a job may carry `due` (ISO time its product must be ready by) and
`slot` (the schedule slot, "2026-W50/T2-1"). The queue takes jobs with a due date first, earliest first, then the
usual order (resumed jobs, products in flight, arrival). render/export show the slot and how late a job is.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import sys
import time
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eta as eta_mod  # noqa: E402

DUNG_LANES = ["tiktok", "facebook", "instagram", "threads"]
# YouTube Shorts ("youtube"): optional, off by default (config nen_tang_mac_dinh). Its edit is mostly a re-export of the
# 9:16 cut (skills/dang-bai/references/nen-tang/youtube-shorts.md), so its jobs borrow any free dung lane; short seeds in eta.py.
OPTIONAL_PLATFORMS = ["youtube"]
PLATFORMS = DUNG_LANES + OPTIONAL_PLATFORMS

# Section 3 of SPEC: capacities. dung has one lane per platform.
AGENTS: dict[str, dict] = {
    "nghien-cuu":    {"role": "Tìm thông tin sản phẩm, top 3 bài đối thủ, xu hướng từng nền tảng", "label": "Nghiên cứu",    "lanes": ["1", "2"]},
    "noi-dung":      {"role": "Mổ xẻ bài đối thủ, ra 3 hướng A/B/C, hook, caption gốc", "label": "Nội dung",      "lanes": ["1"]},
    "bien-kich":     {"role": "Viết kịch bản và lời thoại tiếng Việt, kế hoạch giọng đọc", "label": "Biên kịch",     "lanes": ["1"]},
    "kiem-duyet":    {"role": "Chấm độc lập: luật, claim, lời nói, khung hình, video cuối; ra 1 danh sách sửa", "label": "Kiểm duyệt",    "lanes": ["1"]},
    "san-xuat-hinh": {"role": "Hồ sơ nhân vật, ảnh khởi đầu, quay clip Flow, hình Higgsfield (1 việc một lúc)", "label": "Sản xuất hình", "lanes": ["1"]},
    "dung":          {"role": "Hậu kỳ và dựng từng nền tảng: nhạc, chữ, âm lượng, xuất file", "label": "Dựng",          "lanes": list(DUNG_LANES)},
    "dang-bai":      {"role": "Gói đăng, Cổng 4, lên lịch Buffer hoặc gửi gói đăng tay, ghi bảng theo dõi", "label": "Đăng bài",      "lanes": ["1"]},
}
MAX_PRODUCTS = 2
STATUSES = ("queued", "running", "waiting_gate", "done", "blocked")
STATUS_VI = {"idle": "Rảnh", "running": "Đang làm", "waiting_gate": "Chờ bạn",
             "blocked": "Kẹt", "queued": "Chờ lượt", "done": "Xong"}
MODE_VI = {"gon": "Gọn", "kol": "KOL", "review": "Review"}
GATES = {
    "0": "Cổng 0 · Tài nguyên",
    "1": "Cổng 1 · Chọn hướng",
    "2": "Cổng 2 · Duyệt chi phí",
    "3": "Cổng 3 · Xem bản dựng",
    "4": "Cổng 4 · Duyệt đăng",
}
ARCHIVE_AFTER_H = 12

# What each stage hands to the next desk; the phone board shows it as a packet running along the cable.
DELIVERABLE = {"facts": "Thông tin SP", "research": "Thông tin SP", "trend": "Hashtag + giờ đăng",
               "teardown": "3 hướng A/B/C", "hooks": "Hook mới", "script": "Kịch bản", "review": "Kịch bản đã duyệt",
               "voice": "Giọng đọc", "bible": "Hồ sơ nhân vật", "start-images": "Ảnh khởi đầu", "frame-check": "Khung đạt",
               "flow-clips": "Clip Flow", "clip-check": "Clip đạt", "assets": "Clip Higgsfield", "master": "Bản master",
               "post": "Bản hậu kỳ", "edit": "Video dựng", "variants": "Biến thể", "final-check": "Danh sách sửa",
               "fix": "Video đã sửa", "caption": "Caption + mẹo", "posting": "Gói đăng", "lich": "Lịch tuần",
               "audit": "Tài nguyên đã tag", "shot-plan": "Danh sách cảnh", "gap-shots": "Cảnh bù"}
FLOW_KEEP = 60


def _flow(st: dict, src: str, dst: str, label: str, job: dict) -> None:
    """Log one hand-off (src/dst are agent keys or "ban" for the owner) for the phone board's cables."""
    st.setdefault("flows", []).append({"at": _iso(_now()), "from": src, "to": dst, "label": label,
                                       "prod": job.get("product"), "slug": job.get("slug")})
    del st["flows"][:-FLOW_KEEP]


def _last_handoff_source(st: dict, job: dict):
    """The agent whose finished work this job starts from: the latest finished job of the same product."""
    prev = [j for j in st["jobs"] if j["slug"] == job["slug"] and j["id"] != job["id"] and j.get("finishedWorkAt")]
    return max(prev, key=lambda j: j["finishedWorkAt"]) if prev else None

# Standard flows for `plan`. "stage*" = one job per platform; "stage@N" = the job stops at Cổng N when its
# work is finished (finish -> waiting_gate; gate --pass -> done). Leave stages out with plan --skip.
FLOWS = {
    "gon": ["research", "trend*", "teardown@1", "script", "review@2", "voice", "assets", "master@3",
            "edit*", "final-check*", "fix*", "caption*", "posting*@4"],
    "kol": ["bible", "facts", "script", "review", "start-images", "frame-check@1", "flow-clips", "clip-check@3",
            "post", "final-check*", "fix*", "caption*", "posting*@4"],
    # faceless review (skills/phong/references/review.md): the audit waits at Cổng 0 for the owner's files from intake
    # (`gate <slug>-audit 0`), the shot plan stops at Cổng 0 with the gaps; gap-shots is dropped when nothing is generated.
    "review": ["facts", "trend*", "audit", "shot-plan@0", "script", "review@2", "voice", "gap-shots", "master@3",
               "edit*", "final-check*", "fix*", "caption*", "posting*@4"],
}
# Per-mode agent for a stage whose default agent (eta.STAGES) differs in that mode: the review cut is dung's.
FLOW_AGENTS = {"review": {"master": "dung"}}

# ArtifactData collections of the phone board page (contract: skills/phong/references/van-hanh.md):
# "bang"/"hien-tai" = this export (+ capNhat); "tra-loi" = owner answers written by the page.
PHONE_COLLECTIONS = {"state": "bang", "answers": "tra-loi"}
PHONE_STATE_DOC = "hien-tai"


class BoardError(Exception):
    pass


# ---------------------------------------------------------------- time, paths, io

def _now() -> datetime:
    fixed = os.environ.get("PHONG_NOW")
    if fixed:
        dt = datetime.fromisoformat(fixed)
        return dt if dt.tzinfo else dt.astimezone()
    return datetime.now().astimezone()


def _iso(dt: datetime | None) -> str | None:
    return dt.isoformat(timespec="seconds") if dt else None


def _dt(s: str | None) -> datetime | None:
    if not s:
        return None
    dt = datetime.fromisoformat(s)
    return dt if dt.tzinfo else dt.astimezone()


def workspace(home=None) -> Path:
    return eta_mod.workspace(home)


def phong_dir(home=None) -> Path:
    return workspace(home) / ".phong"


def board_path(home=None) -> Path:
    return phong_dir(home) / "board.json"


def read_config(home=None) -> dict:
    p = phong_dir(home) / "config.json"
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}


def new_state(home=None) -> dict:
    cfg = read_config(home)
    return {
        "version": 1,
        "maxProducts": int(cfg.get("max_products", MAX_PRODUCTS) or MAX_PRODUCTS),
        "agents": {k: {"label": v["label"], "capacity": len(v["lanes"]), "lanes": list(v["lanes"])}
                   for k, v in AGENTS.items()},
        "jobs": [],
        "updatedAt": None,
    }


def load(home=None) -> dict:
    p = board_path(home)
    if not p.exists():
        return new_state(home)
    st = json.loads(p.read_text(encoding="utf-8-sig"))
    base = new_state(home)
    for k, v in base.items():
        st.setdefault(k, v)
    st["agents"] = {**base["agents"], **{k: v for k, v in st.get("agents", {}).items() if k in base["agents"]}}
    return st


def save(st: dict, home=None) -> None:
    p = board_path(home)
    p.parent.mkdir(parents=True, exist_ok=True)
    _archive_old(st, home)
    st["updatedAt"] = _iso(_now())
    tmp = p.with_name(f"board.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    for i in range(20):
        try:
            os.replace(tmp, p)
            return
        except PermissionError:  # Windows: a reader has the file open for a moment
            time.sleep(0.05 * (i + 1))
    os.replace(tmp, p)


@contextlib.contextmanager
def _lock(home=None, timeout: float = 15.0, stale: float = 60.0, name: str = "board.lock"):
    d = phong_dir(home)
    d.mkdir(parents=True, exist_ok=True)
    lock = d / name
    t0 = time.monotonic()
    while True:
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            break
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > stale:
                    lock.unlink()
                    continue
            except OSError:
                pass
            if time.monotonic() - t0 > timeout:
                raise BoardError(f"Bảng đang bị khoá ({name}). Thử lại sau.")
            time.sleep(0.05)
    try:
        yield
    finally:
        with contextlib.suppress(OSError):
            lock.unlink()


@contextlib.contextmanager
def open_board(home=None):
    """Lock, load, yield the state, save on success."""
    with _lock(home):
        st = load(home)
        yield st
        save(st, home)


def _archive_old(st: dict, home=None) -> None:
    now = _now()
    by_slug: dict[str, list] = {}
    for j in st["jobs"]:
        by_slug.setdefault(j["slug"], []).append(j)
    old = []
    for slug, jobs in by_slug.items():
        if all(j["status"] == "done" for j in jobs):
            last = max((_dt(j.get("finishedAt")) or now) for j in jobs)
            if now - last > timedelta(hours=ARCHIVE_AFTER_H):
                old.append(slug)
    if not old:
        return
    arch = phong_dir(home) / "board-archive.jsonl"
    with arch.open("a", encoding="utf-8", newline="\n") as fh:
        for j in st["jobs"]:
            if j["slug"] in old:
                fh.write(json.dumps(j, ensure_ascii=False) + "\n")
    st["jobs"] = [j for j in st["jobs"] if j["slug"] not in old]


# ---------------------------------------------------------------- core logic

def get_job(st: dict, job_id: str) -> dict:
    for j in st["jobs"]:
        if j["id"] == job_id:
            return j
    raise BoardError(f"Không thấy việc '{job_id}'.")


def _slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "job"


def _unique_id(st: dict, base: str) -> str:
    ids = {j["id"] for j in st["jobs"]}
    if base not in ids:
        return base
    n = 2
    while f"{base}-{n}" in ids:
        n += 1
    return f"{base}-{n}"


def _platform_list(p) -> list[str]:
    if p is None:
        return []
    if isinstance(p, str):
        p = [x for x in re.split(r"[,\s]+", p) if x]
    return [x.strip().lower() for x in p if x and x.strip()]


def _norm_due(due) -> str | None:
    """An ISO deadline (string or datetime) in local time with offset; None/""/"none" clears it."""
    if due is None or (isinstance(due, str) and due.strip().lower() in ("", "none", "khong")):
        return None
    try:
        dt = due if isinstance(due, datetime) else datetime.fromisoformat(str(due).strip())
    except ValueError:
        raise BoardError(f"Hạn '{due}' không đúng dạng ISO (vd 2026-12-07T18:00).")
    return _iso(dt if dt.tzinfo else dt.astimezone())


def _gate_set(gates) -> set[str] | None:
    """Which planned gate stops to keep: None = all; "none"/"" = none; "4" or "0,4" = those ("0" is Cổng 0)."""
    if gates is None:
        return None
    vals = _platform_list(gates) if isinstance(gates, str) else [str(g) for g in gates]
    if not vals or any(v in ("none", "khong") for v in vals):
        return set()
    bad = [v for v in vals if v not in GATES]
    if bad:
        raise BoardError(f"--gates chỉ nhận 0-4 hoặc none, không nhận: {', '.join(bad)}.")
    return set(vals)


def add_job(st: dict, slug: str, stage: str, product: str | None = None, mode: str | None = None,
            platforms=None, agent: str | None = None, after=None, note: str | None = None,
            job_id: str | None = None, due=None, slot: str | None = None) -> dict:
    slug = _slugify(slug)
    same = [j for j in st["jobs"] if j["slug"] == slug]
    ref = same[-1] if same else {}
    mode = mode or ref.get("mode") or "gon"
    if mode not in MODE_VI:
        raise BoardError(f"mode phải là gon, kol hoặc review, không phải '{mode}'.")
    plats = _platform_list(platforms) if platforms is not None else list(ref.get("platforms") or [])
    info = eta_mod.stage_info(stage)
    agent = agent or info.get("agent")
    if agent not in AGENTS:
        raise BoardError(f"Không rõ agent cho bước '{stage}'. Dùng --agent ({', '.join(AGENTS)}).")
    deps = _platform_list(after) if isinstance(after, str) else list(after or [])
    deps = [(same[-1]["id"] if (d == "prev" and same) else d) for d in deps if d != "prev" or same]
    for d in deps:
        get_job(st, d)
    base = job_id or f"{slug}-{stage}" + (f"-{plats[0]}" if len(plats) == 1 and info.get("per_platform") else "")
    job = {
        "id": _unique_id(st, _slugify(base)),
        "slug": slug,
        "product": product or ref.get("product") or slug,
        "mode": mode,
        "platforms": plats,
        "stage": stage,
        "stageLabel": info.get("label", stage),
        "agent": agent,
        "lane": None,
        "status": "queued",
        "gate": None,
        "gateAt": None,
        "note": note,
        "after": deps,
        "createdAt": _iso(_now()),
        "startedAt": None,
        "eta": None,
        "etaMin": None,
        "progress": None,
        "waitedSec": 0,
        "finishedAt": None,
        "resume": False,
        "seq": max([j.get("seq", 0) for j in st["jobs"]] + [0]) + 1,
        "due": _norm_due(due),
        "slot": slot or None,
    }
    st["jobs"].append(job)
    return job


def _parse_step(step: str) -> tuple[str, bool, str | None]:
    stage, _, gate = step.partition("@")
    return stage.rstrip("*"), stage.endswith("*"), (gate or None)


def plan_product(st: dict, slug: str, product: str, mode: str, platforms, skip=None, gates=None,
                 due=None, slot: str | None = None) -> list[dict]:
    """Queue the standard flow of one product, with dependencies and gate stops.
    gates: keep only these gate stops (None = all, "none" = no stop; the weekly schedule keeps only 4 or none).
    due/slot: the deadline and schedule slot every job of this product carries (queue order, lateness)."""
    plats = _platform_list(platforms) or ["tiktok"]
    keep = _gate_set(gates)
    due = _norm_due(due)
    if mode not in FLOWS:
        raise BoardError("mode phải là gon, kol hoặc review.")
    skip = set(_platform_list(skip) if isinstance(skip, str) else (skip or []))
    unknown = skip - {_parse_step(x)[0] for x in FLOWS[mode]}
    if unknown:
        raise BoardError(f"--skip có bước không có trong luồng {mode}: {', '.join(sorted(unknown))}.")
    made: list[dict] = []
    prev_shared: list[str] = []
    prev_by_plat: dict[str, str] = {}
    for step in FLOWS[mode]:
        stage, per, gate = _parse_step(step)
        if stage in skip:
            continue
        if per:
            for p in plats:
                deps = [prev_by_plat[p]] if p in prev_by_plat else list(prev_shared)
                j = add_job(st, slug, stage, product, mode, [p], agent=FLOW_AGENTS.get(mode, {}).get(stage),
                            after=deps, due=due, slot=slot)
                j["gateAfter"] = gate if (keep is None or gate in keep) else None
                prev_by_plat[p] = j["id"]
                made.append(j)
        else:
            deps = list(prev_by_plat.values()) or list(prev_shared)
            j = add_job(st, slug, stage, product, mode, plats, agent=FLOW_AGENTS.get(mode, {}).get(stage),
                        after=deps, due=due, slot=slot)
            j["gateAfter"] = gate if (keep is None or gate in keep) else None
            prev_shared = [j["id"]]
            prev_by_plat = {}
            made.append(j)
    return made


def products_in_flight(st: dict) -> set[str]:
    out = set()
    by_slug: dict[str, list] = {}
    for j in st["jobs"]:
        by_slug.setdefault(j["slug"], []).append(j)
    for slug, jobs in by_slug.items():
        statuses = {j["status"] for j in jobs}
        if statuses & {"running", "waiting_gate", "blocked"}:
            out.add(slug)
        elif "done" in statuses and "queued" in statuses:
            out.add(slug)
    return out


def _used_lanes(st: dict, agent: str) -> set[str]:
    return {j["lane"] for j in st["jobs"] if j["agent"] == agent and j["status"] == "running" and j["lane"]}


def _pick_lane(job: dict, lanes: list[str], used: set[str]) -> str | None:
    free = [lane for lane in lanes if lane not in used]
    if not free:
        return None
    plats = job.get("platforms") or []
    if job["agent"] == "dung" and len(plats) == 1 and plats[0] in lanes:
        return plats[0] if plats[0] in free else None
    return free[0]


def _deps_done(st: dict, job: dict) -> bool:
    done = {j["id"] for j in st["jobs"] if j["status"] == "done"}
    known = {j["id"] for j in st["jobs"]}
    return all(d in done or d not in known for d in job.get("after") or [])


def _due_key(job: dict) -> tuple:
    d = _dt(job.get("due"))
    return (0, d.timestamp()) if d else (1, 0.0)


def _queue_order(st: dict) -> list[dict]:
    """Jobs with a due date first (earliest first), then review gap shots after every other job (they queue behind
    KOL Flow work on the one Chrome), then resumed jobs, products in flight, arrival order."""
    inflight = products_in_flight(st)
    q = [j for j in st["jobs"] if j["status"] == "queued"]
    return sorted(q, key=lambda j: (_due_key(j), j["stage"] == "gap-shots", not j.get("resume"),
                                    j["slug"] not in inflight, j.get("seq", 0)))


def set_due(st: dict, slug: str, due, slot: str | None = None) -> list[dict]:
    """Move the deadline (and optionally the slot) of every unfinished job of one product."""
    slug = _slugify(slug)
    jobs = [j for j in st["jobs"] if j["slug"] == slug and j["status"] != "done"]
    if not jobs:
        raise BoardError(f"Không có việc nào chưa xong của '{slug}'.")
    due = _norm_due(due)
    for j in jobs:
        j["due"] = due
        if slot is not None:
            j["slot"] = slot or None
    return jobs


def _job_minutes(st: dict, job: dict, home=None, rows=None) -> float:
    plats = job.get("platforms") or []
    return eta_mod.estimate(job["stage"], job["mode"], len(plats) or 1, home, rows=rows, names=plats or None)


def can_start(st: dict, job: dict) -> tuple[bool, str]:
    if job["status"] != "queued":
        return False, f"Việc '{job['id']}' đang ở trạng thái {job['status']}, không phải queued."
    if not _deps_done(st, job):
        return False, f"Việc '{job['id']}' còn chờ: {', '.join(job['after'])}."
    inflight = products_in_flight(st)
    if job["slug"] not in inflight and len(inflight) >= st.get("maxProducts", MAX_PRODUCTS):
        return False, f"Đã có {len(inflight)} sản phẩm đang làm (tối đa {st.get('maxProducts', MAX_PRODUCTS)})."
    lane = _pick_lane(job, st["agents"][job["agent"]]["lanes"], _used_lanes(st, job["agent"]))
    if lane is None:
        return False, f"{AGENTS[job['agent']]['label']} đang bận hết làn."
    return True, lane


def start_job(st: dict, job_id: str, force: bool = False, home=None) -> dict:
    job = get_job(st, job_id)
    ok, why = can_start(st, job)
    lane = why if ok else None
    if not ok:
        if not force or job["status"] != "queued":
            raise BoardError(why)
        lane = _pick_lane(job, st["agents"][job["agent"]]["lanes"], set()) or st["agents"][job["agent"]]["lanes"][0]
    now = _now()
    job["status"] = "running"
    job["lane"] = lane
    if job.get("resume") and job.get("startedAt"):
        job["resume"] = False
        _push_eta(job, now)
    else:
        job["startedAt"] = _iso(now)
        src = _last_handoff_source(st, job)
        if src is None:
            _flow(st, "ban", job["agent"], "Link sản phẩm", job)
        elif src["agent"] != job["agent"]:
            _flow(st, src["agent"], job["agent"], DELIVERABLE.get(src["stage"], "Kết quả"), job)
        job["etaMin"] = _job_minutes(st, job, home)
        job["eta"] = _iso(now + timedelta(minutes=job["etaMin"]))
    return job


def _push_eta(job: dict, now: datetime) -> None:
    """After a pause, the ETA moves by the paused time."""
    started = _dt(job["startedAt"]) or now
    job["eta"] = _iso(started + timedelta(minutes=job.get("etaMin") or 0, seconds=job.get("waitedSec", 0)))


def set_progress(st: dict, job_id: str, pct: float, note: str | None = None) -> dict:
    job = get_job(st, job_id)
    job["progress"] = max(0, min(100, int(round(pct))))
    if note is not None:
        job["note"] = note
    return job


def _pause(job: dict, status: str, now: datetime) -> None:
    job["status"] = status
    job["lane"] = None
    job["gateAt"] = _iso(now)


def gate_job(st: dict, job_id: str, gate: str, note: str | None = None) -> dict:
    job = get_job(st, job_id)
    if job["status"] in ("done",):
        raise BoardError(f"Việc '{job_id}' đã xong.")
    name = GATES.get(str(gate).strip(), None)
    if name is None:
        m = re.search(r"([0-4])", str(gate))
        name = GATES[m.group(1)] if m else str(gate)
    now = _now()
    if job["status"] == "queued" and not job.get("startedAt"):
        job["gateBeforeStart"] = True  # e.g. Cổng 0 round A: the job waits for the owner's files before it ever starts
        job["etaMin"] = _job_minutes(st, job)
    _pause(job, "waiting_gate", now)
    job["gate"] = name
    if note is not None:
        job["note"] = note
    return job


def _resume(st: dict, job: dict, now: datetime) -> dict:
    if job.pop("gateBeforeStart", False):  # never started: back to the queue as a fresh job (ETA and history clean)
        job.update(status="queued", gate=None, gateAt=None, resume=False)
        return job
    since = _dt(job.get("gateAt"))
    if since:
        job["waitedSec"] = int(job.get("waitedSec", 0) + max(0, (now - since).total_seconds()))
    job["gateAt"] = None
    job["gate"] = None
    job["status"] = "queued"
    job["resume"] = True
    ok, lane = can_start(st, job)
    if ok:
        job["status"] = "running"
        job["lane"] = lane
        job["resume"] = False
        _push_eta(job, now)
    return job


def pass_gate(st: dict, job_id: str, answer: str | None = None) -> dict:
    """The owner answered. A job whose work was already finished (planned gate stop) becomes done;
    a job paused mid-work goes back to running, or to the front of the queue."""
    job = get_job(st, job_id)
    if job["status"] != "waiting_gate":
        raise BoardError(f"Việc '{job_id}' không chờ cổng nào.")
    if answer is not None:
        job["answer"] = answer
    _flow(st, "ban", job["agent"], (answer or "Đã duyệt")[:40], job)
    now = _now()
    if job.get("workDone"):
        job.update(status="done", gate=None, gateAt=None, gatePassed=True, finishedAt=_iso(now), progress=100)
        return job
    return _resume(st, job, now)


def block_job(st: dict, job_id: str, reason: str) -> dict:
    job = get_job(st, job_id)
    if job["status"] == "done":
        raise BoardError(f"Việc '{job_id}' đã xong.")
    _pause(job, "blocked", _now())
    job["note"] = reason
    return job


def unblock_job(st: dict, job_id: str) -> dict:
    job = get_job(st, job_id)
    if job["status"] != "blocked":
        raise BoardError(f"Việc '{job_id}' không bị kẹt.")
    if not job.get("startedAt"):
        job["status"], job["gateAt"] = "queued", None
        return job
    return _resume(st, job, _now())


def finish_job(st: dict, job_id: str, home=None, record: bool = True, skip_gate: bool = False) -> dict:
    """Work finished. A job planned with a gate stop (gateAfter) waits at that gate instead of closing,
    unless skip_gate. ETA history is recorded once, when the work ends (owner time is not work time)."""
    job = get_job(st, job_id)
    if job["status"] == "done" or (job.get("workDone") and job["status"] == "waiting_gate" and not skip_gate):
        return job
    now = _now()
    already = bool(job.get("workDone"))
    if job["status"] in ("waiting_gate", "blocked") and job.get("gateAt") and not already:
        job["waitedSec"] = int(job.get("waitedSec", 0) + max(0, (now - _dt(job["gateAt"])).total_seconds()))
    started = _dt(job.get("startedAt"))
    if not already:
        job["finishedWorkAt"] = _iso(now)
    if job.get("gateAfter") and not job.get("gatePassed") and not skip_gate:
        job.update(status="waiting_gate", lane=None, gate=GATES.get(str(job["gateAfter"]), str(job["gateAfter"])),
                   gateAt=_iso(now), progress=100, workDone=True)
        _flow(st, job["agent"], "ban", job["gate"], job)
    else:
        job.update(status="done", lane=None, gate=None, gateAt=None, progress=100, finishedAt=_iso(now))
    if record and started and not already:
        active_min = max(0.0, (now - started).total_seconds() - job.get("waitedSec", 0)) / 60.0
        if active_min >= 0.5:  # ignore jobs closed by mistake right after start
            plats = job.get("platforms") or []
            eta_mod.record(job["stage"], job["mode"], len(plats) or 1, active_min,
                           home, slug=job["slug"], job_id=job["id"], finished_at=_iso(now),
                           platform=plats[0] if len(plats) == 1 else None)
    return job


def drop_job(st: dict, job_id: str) -> dict:
    job = get_job(st, job_id)
    st["jobs"].remove(job)
    for j in st["jobs"]:
        if job_id in (j.get("after") or []):
            j["after"] = [d for d in j["after"] if d != job_id] + list(job.get("after") or [])
    return job


def next_assignments(st: dict) -> list[dict]:
    """Queued jobs that can start now, each with the agent lane it would take."""
    used = {a: set(_used_lanes(st, a)) for a in st["agents"]}
    inflight = set(products_in_flight(st))
    limit = st.get("maxProducts", MAX_PRODUCTS)
    out = []
    for j in _queue_order(st):
        if not _deps_done(st, j):
            continue
        if j["slug"] not in inflight and len(inflight) >= limit:
            continue
        lane = _pick_lane(j, st["agents"][j["agent"]]["lanes"], used[j["agent"]])
        if lane is None:
            continue
        used[j["agent"]].add(lane)
        inflight.add(j["slug"])
        out.append({"id": j["id"], "agent": j["agent"], "lane": lane, "slug": j["slug"],
                    "stage": j["stage"], "platforms": j["platforms"], "resume": bool(j.get("resume"))})
    return out


# ---------------------------------------------------------------- projection + view

def project(st: dict, home=None) -> dict[str, tuple[datetime, datetime]]:
    """Rough schedule for every unfinished job: earliest start and end, given lanes and deps.
    The 2-product limit is approximated by queue order (products in flight first)."""
    now = _now()
    rows = eta_mod.load_history(home)
    lane_free = {(a, lane): now for a, info in st["agents"].items() for lane in info["lanes"]}
    ends: dict[str, datetime] = {}
    out: dict[str, tuple[datetime, datetime]] = {}
    for j in st["jobs"]:
        if j["status"] == "done":
            ends[j["id"]] = _dt(j.get("finishedAt")) or now
        elif j["status"] == "running":
            end = max(_dt(j.get("eta")) or now, now + timedelta(minutes=1))
            ends[j["id"]] = end
            out[j["id"]] = (_dt(j.get("startedAt")) or now, end)
            if j.get("lane"):
                lane_free[(j["agent"], j["lane"])] = end
        elif j["status"] in ("waiting_gate", "blocked"):
            total = j.get("etaMin") or _job_minutes(st, j, home, rows)
            left = total * (1 - (j.get("progress") or 0) / 100.0)
            end = now + timedelta(minutes=max(1.0, left))
            ends[j["id"]] = end
            out[j["id"]] = (now, end)
    pending = _queue_order(st)
    for _ in range(len(pending) + 1):
        progressed = False
        rest = []
        for j in pending:
            deps = [d for d in j.get("after") or [] if any(x["id"] == d for x in st["jobs"])]
            if any(d not in ends for d in deps):
                rest.append(j)
                continue
            ready = max([now] + [ends[d] for d in deps])
            lanes = st["agents"][j["agent"]]["lanes"]
            plats = j.get("platforms") or []
            if j["agent"] == "dung" and len(plats) == 1 and plats[0] in lanes:
                lanes = [plats[0]]
            lane = min(lanes, key=lambda ln: lane_free[(j["agent"], ln)])
            start = max(ready, lane_free[(j["agent"], lane)])
            end = start + timedelta(minutes=_job_minutes(st, j, home, rows))
            lane_free[(j["agent"], lane)] = end
            ends[j["id"]] = end
            out[j["id"]] = (start, end)
            progressed = True
        pending = rest
        if not pending or not progressed:
            break
    return out


def _progress(job: dict, now: datetime) -> int | None:
    if job["status"] == "done":
        return 100
    if job.get("progress") is not None:
        return int(job["progress"])
    if job["status"] == "running" and job.get("startedAt") and job.get("etaMin"):
        active = (now - _dt(job["startedAt"])).total_seconds() - job.get("waitedSec", 0)
        return int(max(0, min(95, active / 60.0 / job["etaMin"] * 100)))
    return None


def _clock(dt: datetime | None, now: datetime) -> str:
    if not dt:
        return "-"
    loc = dt.astimezone()
    s = loc.strftime("%H:%M")
    if loc.date() != now.astimezone().date():
        s += loc.strftime(" %d/%m")
    return s


def _dur(minutes: float) -> str:
    m = int(round(minutes))
    if m < 60:
        return f"{m} phút"
    h, m = divmod(m, 60)
    return f"{h} giờ {m} phút" if m else f"{h} giờ"


def _due_info(job: dict, end: datetime | None, now: datetime) -> dict:
    """slot, deadline and how late the job (projected end, or finish time) is against it."""
    d = _dt(job.get("due"))
    if not d:
        return {"slot": job.get("slot"), "due": None, "dueLabel": None, "lateMin": None, "lateLabel": None}
    if job.get("status") == "done":
        end = _dt(job.get("finishedWorkAt")) or _dt(job.get("finishedAt")) or end
    ref = end or now
    late = max(0, round((ref - d).total_seconds() / 60))
    lab = _clock(d, now)
    return {"slot": job.get("slot"), "due": _iso(d), "dueLabel": lab, "lateMin": late,
            "lateLabel": f"trễ {_dur(late)} so với hạn {lab}" if late else f"kịp hạn {lab}"}


def _job_text(j: dict) -> str:
    plats = j.get("platforms") or []
    where = f" ({', '.join(plats)})" if plats and (eta_mod.is_per_platform(j["stage"]) or j["agent"] == "dung") else ""
    return f"{j['product']} · {j['stageLabel']}{where}"


def view(st: dict, home=None) -> dict:
    """One model for render, status and export."""
    now = _now()
    proj = project(st, home)
    inflight = sorted(products_in_flight(st))
    agents = []
    for name, info in st["agents"].items():
        running = {j["lane"]: j for j in st["jobs"] if j["agent"] == name and j["status"] == "running"}
        waiting = [j for j in st["jobs"] if j["agent"] == name and j["status"] == "waiting_gate"]
        blocked = [j for j in st["jobs"] if j["agent"] == name and j["status"] == "blocked"]
        parked = waiting + blocked
        multi = len(info["lanes"]) > 1
        for lane in info["lanes"]:
            j = running.get(lane)
            if j is None and parked:
                j = parked.pop(0)
            label = info["label"] + ((" · " + lane if not lane.isdigit() else f" {lane}") if multi else "")
            status = j["status"] if j else "idle"
            row = {"agent": name, "agentLabel": label, "role": AGENTS.get(name, {}).get("role", ""), "lane": lane, "status": status,
                   "statusLabel": STATUS_VI[status], "job": None, "jobText": "-", "detail": None, "progress": None,
                   "eta": None, "etaLabel": "-", "gate": None,
                   "slot": None, "due": None, "dueLabel": None, "lateMin": None, "lateLabel": None}
            if j:
                end = proj.get(j["id"], (None, _dt(j.get("eta"))))[1]
                overdue = j["status"] == "running" and _dt(j.get("eta")) and _dt(j["eta"]) < now
                row.update(job=j["id"], jobText=_job_text(j), detail=j.get("note"), progress=_progress(j, now), eta=_iso(end),
                           etaLabel=_clock(end, now) + (" (trễ)" if overdue else ""), gate=j.get("gate"),
                           **_due_info(j, end, now))
            agents.append(row)
        for j in parked:  # more parked jobs than lanes
            end = proj.get(j["id"], (None, None))[1]
            agents.append({"agent": name, "agentLabel": info["label"], "role": AGENTS.get(name, {}).get("role", ""), "detail": j.get("note"), "lane": "-", "status": j["status"],
                           "statusLabel": STATUS_VI[j["status"]], "job": j["id"], "jobText": _job_text(j),
                           "progress": _progress(j, now), "eta": _iso(end), "etaLabel": _clock(end, now),
                           "gate": j.get("gate"), **_due_info(j, end, now)})
    gates = [{"id": j["id"], "slug": j["slug"], "product": j["product"], "gate": j["gate"],
              "agent": j["agent"], "since": j.get("gateAt"), "sinceLabel": _clock(_dt(j.get("gateAt")), now),
              "waitMin": round(((now - _dt(j["gateAt"])).total_seconds() / 60) if j.get("gateAt") else 0),
              "note": j.get("note"), "job": _job_text(j), **_due_info(j, proj.get(j["id"], (None, None))[1], now)}
             for j in st["jobs"] if j["status"] == "waiting_gate"]
    blocked = [{"id": j["id"], "product": j["product"], "job": _job_text(j), "agent": j["agent"],
                "reason": j.get("note")} for j in st["jobs"] if j["status"] == "blocked"]
    queue = [{"id": j["id"], "slug": j["slug"], "job": _job_text(j), "agent": j["agent"],
              "agentLabel": AGENTS[j["agent"]]["label"], "after": j.get("after") or [],
              "resume": bool(j.get("resume")),
              "eta": _iso(proj.get(j["id"], (None, None))[1]),
              "etaLabel": _clock(proj.get(j["id"], (None, None))[1], now),
              **_due_info(j, proj.get(j["id"], (None, None))[1], now)} for j in _queue_order(st)]
    products = []
    seen = []
    for j in st["jobs"]:
        if j["slug"] not in seen:
            seen.append(j["slug"])
    for slug in seen:
        jobs = [j for j in st["jobs"] if j["slug"] == slug]
        ends = [proj[j["id"]][1] for j in jobs if j["id"] in proj]
        end = max(ends) if ends else None
        dued = next((j for j in jobs if j.get("due")), None)
        if dued:  # the product is late when its whole chain ends after the deadline
            done_ends = [_dt(j.get("finishedWorkAt")) or _dt(j.get("finishedAt")) for j in jobs if j["status"] == "done"]
            chain_end = end or max([d for d in done_ends if d] or [now])
            due_view = _due_info({"due": dued["due"], "slot": dued.get("slot")}, chain_end, now)
        else:
            due_view = _due_info({}, None, now)
        products.append({**due_view, "slug": slug, "product": jobs[0]["product"], "mode": jobs[0]["mode"],
                         "modeLabel": MODE_VI.get(jobs[0]["mode"], jobs[0]["mode"]),
                         "platforms": list(dict.fromkeys(p for j in jobs for p in (j.get("platforms") or []))),
                         "done": sum(j["status"] == "done" for j in jobs), "total": len(jobs),
                         "inFlight": slug in inflight, "eta": _iso(end), "etaLabel": _clock(end, now),
                         "remainingMin": round((end - now).total_seconds() / 60) if end and end > now else 0})
    return {"generatedAt": _iso(now), "capNhat": _iso(now), "workspace": workspace(home).name, "maxProducts": st.get("maxProducts"),
            "flows": list(st.get("flows", [])[-FLOW_KEEP:]),
            "roster": [{"agent": k, "label": v["label"], "role": v["role"], "lanes": len(v["lanes"])} for k, v in AGENTS.items()],
            "productsInFlight": inflight, "agents": agents, "gates": gates, "blocked": blocked,
            "queue": queue, "products": products, "next": next_assignments(st), "updatedAt": st.get("updatedAt")}


# ---------------------------------------------------------------- text output

def _w(s: str) -> int:
    s = unicodedata.normalize("NFC", s)
    return sum(0 if unicodedata.combining(c) else (2 if unicodedata.east_asian_width(c) in "WF" else 1) for c in s)


def _fit(s: str, width: int) -> str:
    s = unicodedata.normalize("NFC", s or "")
    if _w(s) > width:
        while s and _w(s) > width - 1:
            s = s[:-1]
        s += "…"
    return s + " " * (width - _w(s))


def _bar(p: int | None) -> str:
    if p is None:
        return "-"
    n = int(round(p / 10))
    return "█" * n + "░" * (10 - n) + f" {p:>3}%"


def render(st: dict, home=None) -> str:
    v = view(st, home)
    now = _now()
    head = (f"PHÒNG STUDIO · {now.strftime('%H:%M %d/%m')} · "
            f"{len(v['productsInFlight'])}/{v['maxProducts']} sản phẩm đang làm · "
            f"{len(v['gates'])} cổng chờ bạn · {len(v['queue'])} việc trong hàng")
    cols = [("Agent", 22), ("Trạng thái", 10), ("Đang làm gì", 56), ("Tiến độ", 15), ("Xong dự kiến", 14)]
    lines = [head, "", "Đội trong phòng:"]
    for key, info in AGENTS.items():
        lanes = f" ({len(info['lanes'])} làn)" if len(info["lanes"]) > 1 else ""
        lines.append(f"  • {info['label']}{lanes}: {info['role']}")
    lines.append("")
    lines.append("  ".join(_fit(c, w) for c, w in cols).rstrip())
    lines.append("  ".join("-" * w for _, w in cols))
    for r in v["agents"]:
        cells = [r["agentLabel"], r["statusLabel"],
                 r["jobText"] + (f" · trễ {_dur(r['lateMin'])}" if r.get("lateMin") else "")
                 + (f" — {r['detail']}" if r.get("detail") else "")
                 + (f" · {r['gate'].split(' ·')[0]}" if r.get("gate") else ""),
                 _bar(r["progress"]), r["etaLabel"]]
        lines.append("  ".join(_fit(c, w) for c, (_, w) in zip(cells, cols)).rstrip())
    if v["gates"]:
        lines += ["", "Chờ bạn:"]
        for g in v["gates"]:
            extra = f" — {g['note']}" if g.get("note") else ""
            lines.append(f"  • {g['gate']} · {g['job']} · từ {g['sinceLabel']} ({_dur(g['waitMin'])}) [{g['id']}]{extra}")
    if v["blocked"]:
        lines += ["", "Kẹt:"]
        for b in v["blocked"]:
            lines.append(f"  • {b['job']} [{b['id']}] — {b.get('reason') or 'chưa rõ lý do'}")
    if v["queue"]:
        lines += ["", "Hàng chờ:"]
        for i, q in enumerate(v["queue"][:12], 1):
            due = f" · lịch {q['slot'] or '-'}, {q['lateLabel']}" if q.get("due") else ""
            lines.append(f"  {i}. {q['job']} → {q['agentLabel']} · dự kiến xong {q['etaLabel']}{due} [{q['id']}]")
        if len(v["queue"]) > 12:
            lines.append(f"  … và {len(v['queue']) - 12} việc nữa")
    if v["products"]:
        lines += ["", "Sản phẩm:"]
        for p in v["products"]:
            state = "xong" if p["done"] == p["total"] else (
                f"còn ~{_dur(p['remainingMin'])}, xong dự kiến {p['etaLabel']}" if p["eta"] else "chờ")
            plats = ", ".join(p["platforms"]) or "-"
            due = f" · lịch {p['slot'] or '-'}, {p['lateLabel']}" if p.get("due") else ""
            lines.append(f"  • {p['product']} ({p['modeLabel']} · {plats}): {p['done']}/{p['total']} việc xong · {state}{due}")
    if not st["jobs"]:
        lines += ["", "Chưa có việc nào. Gửi /video <link>, /review <tên sản phẩm> hoặc /kol <nv> <link…> để bắt đầu."]
    return "\n".join(lines)


def status_text(st: dict, home=None, short: bool = False) -> str:
    v = view(st, home)
    running = [r for r in v["agents"] if r["status"] == "running"]
    idle = [AGENTS[a]["label"] for a in AGENTS if any(r["agent"] == a and r["status"] == "idle" for r in v["agents"])]
    parts = [f"{len(running)} việc đang làm", f"{len(v['gates'])} cổng chờ bạn",
             f"{len(v['queue'])} việc trong hàng", f"{len(v['blocked'])} việc kẹt"]
    out = ["Phòng studio: " + ", ".join(parts) + "."]
    for g in v["gates"]:
        out.append(f"- Chờ bạn: {g['gate']} · {g['job']} [{g['id']}]")
    for b in v["blocked"]:
        out.append(f"- Kẹt: {b['job']} [{b['id']}] — {b.get('reason') or ''}")
    if not short:
        for r in running:
            out.append(f"- {r['agentLabel']}: {r['jobText']} · xong dự kiến {r['etaLabel']}")
        if v["next"]:
            out.append("- Có thể giao ngay: " + ", ".join(f"{n['id']} → {n['agent']}" for n in v["next"]))
        out.append("- Agent rảnh: " + (", ".join(idle) or "không"))
    return "\n".join(out)


# ---------------------------------------------------------------- cli

def _utf8_stdout() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def _print(obj) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=1))


def _add_opts(p: argparse.ArgumentParser, need: bool) -> None:
    p.add_argument("--slug", required=need)
    p.add_argument("--stage", required=need)
    p.add_argument("--product")
    p.add_argument("--mode", choices=list(MODE_VI))
    p.add_argument("--platforms")
    p.add_argument("--agent", choices=list(AGENTS))
    p.add_argument("--after", help="ID,ID or 'prev'")
    p.add_argument("--note")
    p.add_argument("--due", help="ISO deadline the product must be ready by (weekly schedule)")
    p.add_argument("--slot", help="schedule slot, e.g. 2026-W50/T2-1")


def main(argv=None) -> int:
    _utf8_stdout()
    ap = argparse.ArgumentParser(prog="board.py", description="Bảng của phòng studio")
    ap.add_argument("--home", help="workspace (default: $PHONG_HOME or the current folder)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--slug", required=True)
    p.add_argument("--product", required=True)
    p.add_argument("--mode", choices=list(MODE_VI), required=True)
    p.add_argument("--platforms", required=True)
    p.add_argument("--skip", help="stages to leave out, e.g. bible,trend,fix")
    p.add_argument("--gates", help="gate stops to keep, e.g. 4, or none (default: all)")
    p.add_argument("--due", help="ISO deadline every job carries (weekly schedule)")
    p.add_argument("--slot", help="schedule slot, e.g. 2026-W50/T2-1")
    _add_opts(sub.add_parser("add"), True)
    p = sub.add_parser("start")
    p.add_argument("id", nargs="?")
    p.add_argument("--force", action="store_true")
    _add_opts(p, False)
    p = sub.add_parser("due")
    p.add_argument("--slug", required=True)
    p.add_argument("--at", required=True, help="ISO deadline, or none")
    p.add_argument("--slot")
    p = sub.add_parser("progress")
    p.add_argument("id")
    p.add_argument("pct", type=float)
    p.add_argument("--note")
    p = sub.add_parser("gate")
    p.add_argument("id")
    p.add_argument("gate", nargs="?")
    p.add_argument("--pass", dest="passed", action="store_true")
    p.add_argument("--answer")
    p.add_argument("--note")
    p = sub.add_parser("finish")
    p.add_argument("id")
    p.add_argument("--skip-gate", action="store_true", help="close now even if the plan stops this job at a gate")
    p = sub.add_parser("block")
    p.add_argument("id")
    p.add_argument("--reason", required=True)
    p = sub.add_parser("unblock")
    p.add_argument("id")
    p = sub.add_parser("drop")
    p.add_argument("id")
    p = sub.add_parser("next")
    p.add_argument("--start", action="store_true")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("status")
    p.add_argument("--short", action="store_true")
    p.add_argument("--json", action="store_true")
    sub.add_parser("render")
    sub.add_parser("init")
    p = sub.add_parser("export")
    p.add_argument("--out")
    p.add_argument("--artifact-doc", action="store_true",
                   help="wrap as {collection, doc_id, data} for ArtifactData set (phone board page)")
    a = ap.parse_args(argv)
    home = a.home

    try:
        if a.cmd in ("render", "status", "export") or (a.cmd == "next" and not a.start):
            st = load(home)
            if a.cmd == "render":
                print(render(st, home))
            elif a.cmd == "status":
                if not board_path(home).exists() and not a.json:
                    print("Phòng studio: chưa có bảng ở thư mục này (chạy /phong-setup nếu đây là workspace).")
                elif a.json:
                    _print({k: v for k, v in view(st, home).items() if k != "products"})
                else:
                    print(status_text(st, home, a.short))
            elif a.cmd == "export":
                payload = view(st, home)
                if a.artifact_doc:
                    payload = {"collection": PHONE_COLLECTIONS["state"], "doc_id": PHONE_STATE_DOC, "data": payload}
                data = json.dumps(payload, ensure_ascii=False, indent=1)
                if a.out:
                    Path(a.out).write_text(data, encoding="utf-8", newline="\n")
                    print(a.out)
                else:
                    print(data)
            else:
                nxt = next_assignments(st)
                if a.json:
                    _print(nxt)
                else:
                    print("\n".join(f"{n['id']} → {n['agent']} (làn {n['lane']})" for n in nxt) or "Không có việc nào giao được lúc này.")
            return 0

        if a.cmd == "init":
            if board_path(home).exists():
                print(f"Đã có bảng: {board_path(home)}")
            else:
                with open_board(home):
                    pass
                print(f"Đã tạo bảng: {board_path(home)}")
            return 0

        with open_board(home) as st:
            if a.cmd == "plan":
                _print([j["id"] + (f" @Cổng {j['gateAfter']}" if j.get("gateAfter") else "")
                        for j in plan_product(st, a.slug, a.product, a.mode, a.platforms, a.skip, a.gates,
                                              a.due, a.slot)])
            elif a.cmd == "add":
                _print(add_job(st, a.slug, a.stage, a.product, a.mode, a.platforms, a.agent, a.after, a.note,
                               due=a.due, slot=a.slot))
            elif a.cmd == "due":
                _print([{"id": j["id"], "due": j["due"], "slot": j.get("slot")} for j in set_due(st, a.slug, a.at, a.slot)])
            elif a.cmd == "start":
                if a.id:
                    _print(start_job(st, a.id, a.force, home))
                else:
                    if not (a.slug and a.stage):
                        raise BoardError("start cần ID, hoặc --slug và --stage.")
                    j = add_job(st, a.slug, a.stage, a.product, a.mode, a.platforms, a.agent, a.after, a.note,
                                due=a.due, slot=a.slot)
                    _print(start_job(st, j["id"], a.force, home))
            elif a.cmd == "progress":
                _print(set_progress(st, a.id, a.pct, a.note))
            elif a.cmd == "gate":
                if a.passed:
                    _print(pass_gate(st, a.id, a.answer))
                else:
                    if not a.gate:
                        raise BoardError("gate cần số cổng (0-4) hoặc --pass.")
                    _print(gate_job(st, a.id, a.gate, a.note))
            elif a.cmd == "finish":
                _print(finish_job(st, a.id, home, skip_gate=a.skip_gate))
            elif a.cmd == "block":
                _print(block_job(st, a.id, a.reason))
            elif a.cmd == "unblock":
                _print(unblock_job(st, a.id))
            elif a.cmd == "drop":
                _print(drop_job(st, a.id))
            elif a.cmd == "next":
                started = [start_job(st, n["id"], home=home) for n in next_assignments(st)]
                _print([{"id": j["id"], "agent": j["agent"], "lane": j["lane"], "eta": j["eta"]} for j in started])
        return 0
    except BoardError as e:
        print(f"Lỗi: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
