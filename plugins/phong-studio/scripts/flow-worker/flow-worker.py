"""Flow worker: run a Google Flow job in the owner's Chrome from a session that has no Chrome tools.

Owner, 01/12/2026: packaged from the landing miến gà run (6 clips, 144 credits, ~50 min) and the canh-1 remake.
The conductor session writes a job file from mau-job.txt, then ($S = <plugin>/scripts):

  python -X utf8 $S/flow-worker/flow-worker.py chay <job.txt>
      Runs `claude -p --chrome` with the job on stdin (cwd = the workspace, so the phong-studio plugin and its flow-browser
      skill load). {DOWNLOADS} and {FLOW_SKILL} in the job are filled from .phong/config.json and the plugin.
      Log: <job>.log, last line "exit N". Start it with run_in_background; it takes 10-60 min.

  python -X utf8 $S/flow-worker/flow-worker.py theo-doi <out dir> <name1.mp4,name2.mp4,...> <job.txt>
      One line per finished file ("CLIP <name> <HH:MM> <bytes>"), "XONG" when all names exist,
      "WORKER THOAT exit N; thieu: ..." when the worker ends first. Use it as the Monitor command.

  python -X utf8 $S/flow-worker/flow-worker.py tien-do <job.txt> [n]
      The worker's last n narration lines (default 15) from its transcript, to answer "xong chưa?".

  python -X utf8 $S/flow-worker/flow-worker.py dang-chay
      Lists running Chrome workers (`-p --chrome`). Never start a second one while one runs: two
      automations in one Chrome fight over the extension and Flow flags "hoạt động bất thường".
"""
import datetime, glob, json, os, re, shutil, subprocess, sys, time

sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import phong_paths as PP  # noqa: E402

TEAM = PP.workspace()
# Claude Code keeps a session's transcripts in ~/.claude/projects/<cwd with every non-alphanumeric character as "-">
TRANSCRIPTS = os.path.join(os.path.expanduser("~"), ".claude", "projects", re.sub(r"[^A-Za-z0-9]", "-", TEAM))
QA = os.path.normpath(os.path.join(HERE, "..", "kol", "qa"))  # same strings as the gate commands lo.py writes
TOOLS = ["mcp__claude-in-chrome", "PowerShell", "Read", "Bash(ffmpeg:*)", "Bash(ffprobe:*)", "Bash(mkdir:*)",
         "Bash(mv:*)", "Bash(cp:*)", "Bash(ls:*)",
         f'Bash(python -X utf8 "{os.path.join(QA, "soat_khung.py")}":*)', f'Bash(python -X utf8 "{os.path.join(QA, "soat_clip.py")}":*)']  # 02/12: gates run by the worker
FILL = {"{DOWNLOADS}": PP.downloads_dir(), "{FLOW_SKILL}": PP.plug("skills", "flow-browser", "SKILL.md")}


def log_path(job):
    return os.path.splitext(job)[0] + ".log"


def chay(job):
    text = open(job, encoding="utf-8").read()
    for k, v in FILL.items():  # machine facts the conductor need not fill
        text = text.replace(k, v)
    left = sorted(set(re.findall(r"\{[A-Z_]+\}", text)))
    if left:
        sys.exit(f"job still has template placeholders {', '.join(left)}: fill them first")
    # Windows: claude is a .cmd shim and a multi-line argument breaks through cmd.exe, so the job goes in on stdin
    exe = PP.claude_exe()
    r = subprocess.run([exe, "-p", "--chrome", "--allowedTools", *TOOLS], cwd=TEAM, input=text,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=PP.child_env())
    with open(log_path(job), "w", encoding="utf-8") as f:
        f.write(r.stdout + "\n" + r.stderr + f"\nexit {r.returncode}\n")
    print(r.stdout[-3000:])
    print(f"exit {r.returncode}")


def theo_doi(out, names, job):
    want = [n.strip() for n in names.split(",") if n.strip()]
    start, seen, log = time.time(), set(), log_path(job)
    while True:
        for n in want:
            p = os.path.join(out, n)
            if n in seen or not os.path.isfile(p) or os.path.getmtime(p) < start - 5:
                continue
            s1 = os.path.getsize(p)
            time.sleep(3)
            if os.path.getsize(p) == s1:
                seen.add(n)
                print(f"CLIP {n} {time.strftime('%H:%M')} {s1} bytes")
        if len(seen) == len(want):
            print("XONG")
            return
        if os.path.isfile(log):
            tail = open(log, encoding="utf-8", errors="replace").read().strip().splitlines()[-1:]
            if tail and tail[0].startswith("exit "):
                print(f"WORKER THOAT {tail[0]}; thieu: {', '.join(n for n in want if n not in seen) or '-'}")
                return
        time.sleep(5)


def started_with(f, marker):
    for row in open(f, encoding="utf-8", errors="replace"):
        try:
            m = json.loads(row).get("message") or {}
        except ValueError:
            continue
        if m.get("role") != "user":
            continue
        c = m.get("content")
        text = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c or [] if isinstance(x, dict))
        return text.lstrip().startswith(marker)
    return False


def tien_do(job, n=15):
    marker = open(job, encoding="utf-8").read().splitlines()[0][:60]
    files = sorted(glob.glob(os.path.join(TRANSCRIPTS, "*.jsonl")), key=os.path.getmtime, reverse=True)[:8]
    for f in files:
        if not started_with(f, marker):  # the worker's own transcript opens with the job; a conductor that wrote the job only quotes it
            continue
        lines = []
        for row in open(f, encoding="utf-8", errors="replace"):
            try:
                j = json.loads(row)
            except ValueError:
                continue
            m = j.get("message") or {}
            if m.get("role") != "assistant" or not isinstance(m.get("content"), list):
                continue
            for c in m["content"]:
                if c.get("type") == "text" and c.get("text", "").strip():
                    ts = j.get("timestamp") or ""
                    t = datetime.datetime.fromisoformat(ts[:19] + "+00:00").astimezone().strftime("%H:%M:%S") if ts else "--:--:--"
                    lines.append(f"{t} {c['text'].strip().splitlines()[0][:300]}")
        print("\n".join(lines[-n:]) or "(no narration yet)")
        return
    print("worker transcript not found (not started yet, or the job's first line changed)")


def dang_chay():
    ps = "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match '-p --chrome' -and $_.Name -match 'claude|node' } | ForEach-Object { \"$($_.ProcessId) $($_.CreationDate.ToString('HH:mm'))\" }"
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout.strip() or "none")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["chay"] and len(a) == 2:
        chay(a[1])
    elif a[:1] == ["theo-doi"] and len(a) == 4:
        theo_doi(a[1], a[2], a[3])
    elif a[:1] == ["tien-do"] and len(a) in (2, 3):
        tien_do(a[1], int(a[2]) if len(a) == 3 else 15)
    elif a[:1] == ["dang-chay"]:
        dang_chay()
    else:
        sys.exit(__doc__)
