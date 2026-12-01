#!/usr/bin/env python3
"""ETA for board jobs. Stdlib only.

History lives in <workspace>/.phong/history.jsonl, one JSON object per finished job:
  {"stage", "mode", "platforms", "perPlatform", "minutes", "unitMinutes", "slug", "jobId", "finishedAt"}

ETA (minutes) = median of the last 5 runs of the same stage + mode, multiplied by the
number of platforms when the stage is done once per platform. Seed values are used
until a stage + mode has history. YouTube Shorts ("youtube") jobs of per-platform stages are
mostly a re-export: they keep their own history (rows with "platform": "youtube") and short seeds.

Workspace = $PHONG_HOME, else the nearest folder at or above the current one that has .phong/, else the current folder.

CLI:
  eta.py estimate --stage edit --mode gon --platforms 3
  eta.py record --stage edit --mode gon --platforms 3 --minutes 41.5 [--slug s] [--job id]
  eta.py stages            # list known stages, their agent, per-platform flag and seeds
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
from datetime import datetime
from pathlib import Path

LAST_N = 5
DEFAULT_MINUTES = 15.0

# stage -> agent, per-platform flag, Vietnamese label, seed minutes per mode.
# Seeds are rough minutes from past studio runs; history replaces them after the first real run.
STAGES: dict[str, dict] = {
    # shared / Gon (product UGC)
    "research":     {"agent": "nghien-cuu",    "per_platform": False, "label": "Nghiên cứu sản phẩm",      "seed": {"gon": 20, "kol": 15}},
    "trend":        {"agent": "nghien-cuu",    "per_platform": True,  "label": "Soát xu hướng",            "seed": {"gon": 5,  "kol": 5}},
    "teardown":     {"agent": "noi-dung",      "per_platform": False, "label": "Mổ xẻ + phương án A/B/C",  "seed": {"gon": 15, "kol": 10}},
    "hooks":        {"agent": "noi-dung",      "per_platform": False, "label": "Biến thể hook",            "seed": {"gon": 8,  "kol": 8}},
    "script":       {"agent": "bien-kich",     "per_platform": False, "label": "Kịch bản",                 "seed": {"gon": 15, "kol": 20}},
    "voice":        {"agent": "bien-kich",     "per_platform": False, "label": "Giọng đọc",                "seed": {"gon": 8,  "kol": 8}},
    "review":       {"agent": "kiem-duyet",    "per_platform": False, "label": "Duyệt kịch bản",           "seed": {"gon": 8,  "kol": 10}},
    "assets":       {"agent": "san-xuat-hinh", "per_platform": False, "label": "Hình + clip Higgsfield",   "seed": {"gon": 40, "kol": 30}},
    "master":       {"agent": "san-xuat-hinh", "per_platform": False, "label": "Bản master",               "seed": {"gon": 30, "kol": 30}},
    # KOL
    "facts":        {"agent": "nghien-cuu",    "per_platform": False, "label": "Thông tin sản phẩm",       "seed": {"gon": 15, "kol": 15}},
    "bible":        {"agent": "san-xuat-hinh", "per_platform": False, "label": "Hồ sơ nhân vật",           "seed": {"gon": 20, "kol": 20}},
    "start-images": {"agent": "san-xuat-hinh", "per_platform": False, "label": "Ảnh khởi đầu",             "seed": {"gon": 20, "kol": 25}},
    "frame-check":  {"agent": "kiem-duyet",    "per_platform": False, "label": "Soát khung",               "seed": {"gon": 5,  "kol": 5}},
    "flow-clips":   {"agent": "san-xuat-hinh", "per_platform": False, "label": "Quay clip Flow",           "seed": {"gon": 60, "kol": 60}},
    "clip-check":   {"agent": "kiem-duyet",    "per_platform": False, "label": "Soát clip + Scribe",       "seed": {"gon": 10, "kol": 10}},
    "post":         {"agent": "dung",          "per_platform": False, "label": "Hậu kỳ",                   "seed": {"gon": 20, "kol": 30}},
    # per platform, both flows
    "edit":         {"agent": "dung",          "per_platform": True,  "label": "Dựng theo nền tảng",       "seed": {"gon": 20, "kol": 15}},
    "variants":     {"agent": "dung",          "per_platform": True,  "label": "Biến thể",                 "seed": {"gon": 10, "kol": 10}},
    "final-check":  {"agent": "kiem-duyet",    "per_platform": True,  "label": "Chấm bản cuối",            "seed": {"gon": 5,  "kol": 8}},
    "fix":          {"agent": "dung",          "per_platform": True,  "label": "Sửa theo danh sách",       "seed": {"gon": 10, "kol": 10}},
    "caption":      {"agent": "noi-dung",      "per_platform": True,  "label": "Caption + mẹo",            "seed": {"gon": 4,  "kol": 4}},
    "posting":      {"agent": "dang-bai",      "per_platform": True,  "label": "Gói đăng bài",             "seed": {"gon": 5,  "kol": 5}},
    # weekly schedule (scripts/lich_tuan.py): noi-dung drafts angle + hook for every slot of a week
    "lich":         {"agent": "noi-dung",      "per_platform": False, "label": "Soạn lịch tuần",           "seed": {"gon": 30, "kol": 30}},
    # mode review (skills/phong/references/review.md); its other stages use the gon seeds until history exists
    "audit":        {"agent": "dung",          "per_platform": False, "label": "Kiểm tài nguyên",          "seed": {"gon": 15, "kol": 15, "review": 15}},
    "shot-plan":    {"agent": "bien-kich",     "per_platform": False, "label": "Danh sách cảnh",           "seed": {"gon": 10, "kol": 10, "review": 10}},
    "gap-shots":    {"agent": "san-xuat-hinh", "per_platform": False, "label": "Bù cảnh thiếu",            "seed": {"gon": 30, "kol": 30, "review": 30}},
}


YOUTUBE = "youtube"
YOUTUBE_SEED = {"trend": 3, "edit": 6, "variants": 4, "final-check": 3, "fix": 4, "caption": 3, "posting": 3}


def workspace(home: str | os.PathLike | None = None) -> Path:
    """--home, else $PHONG_HOME, else the nearest folder at or above cwd that has .phong/, else cwd
    (same rule as scripts/common/phong_paths.py)."""
    if home:
        return Path(home).expanduser()
    env = os.environ.get("PHONG_HOME", "").strip()
    if env:
        return Path(env).expanduser()
    here = Path.cwd().resolve()
    for d in (here, *here.parents):
        if (d / ".phong").is_dir():
            return d
    return here


def history_path(home=None) -> Path:
    return workspace(home) / ".phong" / "history.jsonl"


def stage_info(stage: str) -> dict:
    return STAGES.get(stage, {"agent": None, "per_platform": False, "label": stage, "seed": {}})


def is_per_platform(stage: str, override: bool | None = None) -> bool:
    if override is not None:
        return bool(override)
    return bool(stage_info(stage)["per_platform"])


def seed_minutes(stage: str, mode: str) -> float:
    seed = stage_info(stage).get("seed", {})
    return float(seed.get(mode, seed.get("gon", DEFAULT_MINUTES)) if seed else DEFAULT_MINUTES)


def load_history(home=None) -> list[dict]:
    path = history_path(home)
    if not path.exists():
        return []
    rows = []
    with path.open(encoding="utf-8-sig") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # skip a torn line, keep the rest
    return rows


def unit_minutes(stage: str, mode: str, home=None, rows: list[dict] | None = None,
                 platform: str | None = None) -> tuple[float, str]:
    """Minutes for one unit (one platform when per-platform). Returns (minutes, source).
    platform="youtube" uses the YouTube rows and seeds of per-platform stages; every other platform the rest."""
    rows = load_history(home) if rows is None else rows
    yt = platform == YOUTUBE and is_per_platform(stage)
    same = [r for r in rows if r.get("stage") == stage and r.get("mode") == mode
            and (r.get("platform") == YOUTUBE) == yt
            and isinstance(r.get("unitMinutes"), (int, float)) and r["unitMinutes"] > 0]
    if same:
        last = [float(r["unitMinutes"]) for r in same[-LAST_N:]]
        return float(statistics.median(last)), f"history:{len(last)}"
    if yt and stage in YOUTUBE_SEED:
        return float(YOUTUBE_SEED[stage]), "seed"
    return seed_minutes(stage, mode), "seed"


def estimate(stage: str, mode: str = "gon", platforms: int = 1, home=None,
             per_platform: bool | None = None, rows: list[dict] | None = None, names=None) -> float:
    """names: the platform names; a per-platform stage then sums one unit per platform (YouTube's are shorter)."""
    rows = load_history(home) if rows is None else rows
    if names and is_per_platform(stage, per_platform):
        return round(sum(unit_minutes(stage, mode, home, rows, p)[0] for p in names), 1)
    unit, _ = unit_minutes(stage, mode, home, rows)
    n = max(1, int(platforms or 1))
    return round(unit * (n if is_per_platform(stage, per_platform) else 1), 1)


def record(stage: str, mode: str, platforms: int, minutes: float, home=None,
           slug: str | None = None, job_id: str | None = None,
           per_platform: bool | None = None, finished_at: str | None = None, platform: str | None = None) -> dict:
    n = max(1, int(platforms or 1))
    pp = is_per_platform(stage, per_platform)
    row = {
        "stage": stage,
        "mode": mode,
        "platforms": n,
        "perPlatform": pp,
        "minutes": round(float(minutes), 2),
        "unitMinutes": round(float(minutes) / (n if pp else 1), 2),
        "slug": slug,
        "jobId": job_id,
        "finishedAt": finished_at or datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    if platform and pp:  # only per-platform stages keep a platform's own history (YouTube Shorts)
        row["platform"] = platform
    path = history_path(home)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return row


def _utf8_stdout() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv=None) -> int:
    _utf8_stdout()
    ap = argparse.ArgumentParser(prog="eta.py", description="ETA from .phong/history.jsonl")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("estimate")
    e.add_argument("--stage", required=True)
    e.add_argument("--mode", default="gon", choices=["gon", "kol", "review"])
    e.add_argument("--platforms", type=int, default=1)
    e.add_argument("--json", action="store_true")
    r = sub.add_parser("record")
    r.add_argument("--stage", required=True)
    r.add_argument("--mode", default="gon", choices=["gon", "kol", "review"])
    r.add_argument("--platforms", type=int, default=1)
    r.add_argument("--minutes", type=float, required=True)
    r.add_argument("--slug")
    r.add_argument("--job")
    sub.add_parser("stages")
    a = ap.parse_args(argv)

    if a.cmd == "estimate":
        unit, src = unit_minutes(a.stage, a.mode)
        total = estimate(a.stage, a.mode, a.platforms)
        if a.json:
            print(json.dumps({"stage": a.stage, "mode": a.mode, "platforms": a.platforms,
                              "unitMinutes": unit, "minutes": total, "source": src}))
        else:
            print(f"{total} phút ({src})")
    elif a.cmd == "record":
        print(json.dumps(record(a.stage, a.mode, a.platforms, a.minutes, slug=a.slug, job_id=a.job),
                         ensure_ascii=False))
    else:
        for name, info in STAGES.items():
            pp = "x nền tảng" if info["per_platform"] else ""
            rv = info["seed"].get("review", info["seed"]["gon"])
            yt = f" · youtube {YOUTUBE_SEED[name]}" if name in YOUTUBE_SEED else ""
            print(f"{name:13} {info['agent']:14} gon {info['seed']['gon']:>3} · kol {info['seed']['kol']:>3} · review {rv:>3} phút {pp}{yt}  {info['label']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
