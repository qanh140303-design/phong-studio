"""Unit tests for scripts/board.py and scripts/eta.py (stdlib unittest; also runs under pytest).

    python -m unittest discover -s plugins/phong-studio/tests -p "test_board.py" -v
"""
from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import datetime, timedelta
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import board  # noqa: E402
import eta  # noqa: E402

T0 = datetime(2026, 12, 2, 9, 0, 0).astimezone()


class BoardTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.home = self._tmp.name
        self._env = {k: os.environ.get(k) for k in ("PHONG_HOME", "PHONG_NOW")}
        os.environ["PHONG_HOME"] = self.home
        self.at(0)
        self.st = board.new_state(self.home)

    def tearDown(self):
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        self._tmp.cleanup()

    def at(self, minutes: float) -> datetime:
        now = T0 + timedelta(minutes=minutes)
        os.environ["PHONG_NOW"] = now.isoformat()
        return now

    def cli(self, *args) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = board.main(["--home", self.home, *args])
        return code, buf.getvalue()


class TestAgentsAndPlan(BoardTestCase):
    def test_capacities_match_spec(self):
        caps = {a: v["capacity"] for a, v in self.st["agents"].items()}
        self.assertEqual(caps, {"nghien-cuu": 2, "noi-dung": 1, "bien-kich": 1, "kiem-duyet": 1,
                                "san-xuat-hinh": 1, "dung": 4, "dang-bai": 1})
        self.assertEqual(self.st["maxProducts"], 2)

    def test_plan_gon_splits_per_platform_with_deps(self):
        jobs = board.plan_product(self.st, "mien-ga", "Miến gà", "gon", "tiktok,facebook")
        ids = [j["id"] for j in jobs]
        self.assertEqual(ids[:9], ["mien-ga-research", "mien-ga-trend-tiktok", "mien-ga-trend-facebook",
                                   "mien-ga-teardown", "mien-ga-script", "mien-ga-review", "mien-ga-voice",
                                   "mien-ga-assets", "mien-ga-master"])
        for stage in ("edit", "final-check", "fix", "caption", "posting"):
            self.assertIn(f"mien-ga-{stage}-tiktok", ids)
            self.assertIn(f"mien-ga-{stage}-facebook", ids)
        by = {j["id"]: j for j in jobs}
        self.assertEqual(by["mien-ga-teardown"]["after"], ["mien-ga-trend-tiktok", "mien-ga-trend-facebook"])
        self.assertEqual(by["mien-ga-edit-tiktok"]["after"], ["mien-ga-master"])
        self.assertEqual(by["mien-ga-fix-tiktok"]["after"], ["mien-ga-final-check-tiktok"])
        self.assertEqual(by["mien-ga-edit-facebook"]["agent"], "dung")
        self.assertEqual(by["mien-ga-caption-tiktok"]["agent"], "noi-dung")
        gates = {j["id"]: j["gateAfter"] for j in jobs if j.get("gateAfter")}
        self.assertEqual(gates, {"mien-ga-teardown": "1", "mien-ga-review": "2", "mien-ga-master": "3",
                                 "mien-ga-posting-tiktok": "4", "mien-ga-posting-facebook": "4"})
        self.assertTrue(all(j["status"] == "queued" for j in jobs))

    def test_plan_kol_flow(self):
        jobs = board.plan_product(self.st, "lotte", "Lotte", "kol", ["tiktok"])
        stages = [j["stage"] for j in jobs]
        self.assertEqual(stages, ["bible", "facts", "script", "review", "start-images", "frame-check",
                                  "flow-clips", "clip-check", "post", "final-check", "fix", "caption", "posting"])
        self.assertEqual(next(j for j in jobs if j["stage"] == "flow-clips")["agent"], "san-xuat-hinh")
        gates = {j["stage"]: j["gateAfter"] for j in jobs if j.get("gateAfter")}
        self.assertEqual(gates, {"frame-check": "1", "clip-check": "3", "posting": "4"})
        for j in jobs:
            self.assertIn(j["stage"], eta.STAGES)  # every planned stage has a seed ETA

    def test_plan_skip(self):
        jobs = board.plan_product(self.st, "lotte", "Lotte", "kol", "tiktok", skip="bible,fix")
        stages = [j["stage"] for j in jobs]
        self.assertNotIn("bible", stages)
        self.assertNotIn("fix", stages)
        self.assertEqual(jobs[0]["after"], [])
        caption = next(j for j in jobs if j["stage"] == "caption")
        self.assertEqual(caption["after"], ["lotte-final-check-tiktok"])
        with self.assertRaises(board.BoardError):
            board.plan_product(self.st, "x", "X", "gon", "tiktok", skip="nope")

    def test_unknown_stage_needs_agent(self):
        with self.assertRaises(board.BoardError):
            board.add_job(self.st, "x", "mystery-stage")
        j = board.add_job(self.st, "x", "mystery-stage", agent="noi-dung")
        self.assertEqual(j["agent"], "noi-dung")

    def test_ids_unique_and_after_prev(self):
        a = board.add_job(self.st, "Miến Gà", "research", "Miến gà")
        b = board.add_job(self.st, "Miến Gà", "research")
        c = board.add_job(self.st, "Miến Gà", "teardown", after="prev")
        self.assertEqual(a["slug"], "mien-ga")
        self.assertEqual(b["id"], "mien-ga-research-2")
        self.assertEqual(c["after"], [b["id"]])
        self.assertEqual(c["product"], "Miến gà")


class TestScheduling(BoardTestCase):
    def test_research_has_two_lanes(self):
        for slug in ("a", "b"):
            board.add_job(self.st, slug, "research")
        board.add_job(self.st, "a", "trend")
        nxt = board.next_assignments(self.st)
        self.assertEqual(sorted(n["lane"] for n in nxt), ["1", "2"])
        self.assertEqual(len(nxt), 2)

    def test_deps_block_until_done(self):
        board.plan_product(self.st, "p", "P", "gon", "tiktok")
        self.assertEqual([n["id"] for n in board.next_assignments(self.st)], ["p-research"])
        board.start_job(self.st, "p-research")
        with self.assertRaises(board.BoardError):
            board.start_job(self.st, "p-teardown")
        self.at(20)
        board.finish_job(self.st, "p-research", self.home)
        self.assertEqual([n["id"] for n in board.next_assignments(self.st)], ["p-trend-tiktok"])

    def test_planned_gate_stop(self):
        board.plan_product(self.st, "p", "P", "gon", "tiktok", skip="research,trend")
        board.start_job(self.st, "p-teardown")
        self.at(12)
        j = board.finish_job(self.st, "p-teardown", self.home)
        self.assertEqual((j["status"], j["gate"], j["progress"]), ("waiting_gate", "Cổng 1 · Chọn hướng", 100))
        self.assertEqual([r["minutes"] for r in eta.load_history(self.home)], [12.0])
        self.assertEqual(board.next_assignments(self.st), [])  # script waits for the owner's choice
        self.assertIn("p", board.products_in_flight(self.st))
        self.at(50)
        self.assertEqual(board.finish_job(self.st, "p-teardown", self.home)["status"], "waiting_gate")  # no-op
        j = board.pass_gate(self.st, "p-teardown", answer="B")
        self.assertEqual((j["status"], j["answer"]), ("done", "B"))
        self.assertEqual(len(eta.load_history(self.home)), 1)  # recorded once, owner time excluded
        self.assertEqual([n["id"] for n in board.next_assignments(self.st)], ["p-script"])

    def test_skip_gate_closes_directly(self):
        board.plan_product(self.st, "p", "P", "gon", "tiktok", skip="research,trend")
        board.start_job(self.st, "p-teardown")
        self.at(5)
        self.assertEqual(board.finish_job(self.st, "p-teardown", self.home, skip_gate=True)["status"], "done")

    def test_max_two_products_in_flight(self):
        for slug in ("a", "b", "c"):
            board.add_job(self.st, slug, "script" if slug != "c" else "research")
        board.start_job(self.st, "a-script")
        board.add_job(self.st, "b", "research")
        board.start_job(self.st, "b-research")
        self.assertEqual(board.products_in_flight(self.st), {"a", "b"})
        ids = [n["id"] for n in board.next_assignments(self.st)]
        self.assertNotIn("c-research", ids)
        with self.assertRaises(board.BoardError):
            board.start_job(self.st, "c-research")
        forced = board.start_job(self.st, "c-research", force=True)
        self.assertEqual(forced["status"], "running")

    def test_finished_product_frees_a_slot(self):
        board.add_job(self.st, "a", "research")
        board.add_job(self.st, "b", "research")
        board.add_job(self.st, "c", "research")
        board.start_job(self.st, "a-research")
        board.start_job(self.st, "b-research")
        self.assertNotIn("c-research", [n["id"] for n in board.next_assignments(self.st)])
        self.at(10)
        board.finish_job(self.st, "a-research", self.home)
        self.assertIn("c-research", [n["id"] for n in board.next_assignments(self.st)])

    def test_dung_one_lane_per_platform(self):
        board.add_job(self.st, "a", "edit", platforms="tiktok")
        board.add_job(self.st, "b", "edit", platforms="tiktok")
        board.add_job(self.st, "a", "edit", platforms="facebook")
        nxt = board.next_assignments(self.st)
        self.assertEqual(sorted((n["id"], n["lane"]) for n in nxt),
                         [("a-edit-facebook", "facebook"), ("a-edit-tiktok", "tiktok")])

    def test_in_flight_product_goes_first(self):
        board.add_job(self.st, "new", "script")
        board.add_job(self.st, "old", "research")
        board.start_job(self.st, "old-research")
        self.at(5)
        board.finish_job(self.st, "old-research", self.home)
        board.add_job(self.st, "old", "script")
        self.assertEqual(board.next_assignments(self.st)[0]["id"], "old-script")

    def test_single_lane_agent_busy(self):
        board.add_job(self.st, "a", "flow-clips", mode="kol")
        board.add_job(self.st, "b", "start-images", mode="kol")
        board.start_job(self.st, "a-flow-clips")
        ok, why = board.can_start(self.st, board.get_job(self.st, "b-start-images"))
        self.assertFalse(ok)
        self.assertIn("bận", why)


class TestGatesAndEta(BoardTestCase):
    def test_gate_frees_lane_and_pass_extends_eta(self):
        board.add_job(self.st, "a", "teardown")
        j = board.start_job(self.st, "a-teardown")
        eta0 = board._dt(j["eta"])
        self.assertEqual(j["etaMin"], 15.0)  # seed gon teardown
        self.at(5)
        board.gate_job(self.st, "a-teardown", "1", note="A/B/C")
        self.assertEqual(j["status"], "waiting_gate")
        self.assertEqual(j["gate"], "Cổng 1 · Chọn hướng")
        self.assertIsNone(j["lane"])
        board.add_job(self.st, "b", "teardown")
        self.assertEqual([n["id"] for n in board.next_assignments(self.st)], ["b-teardown"])
        self.at(35)
        board.pass_gate(self.st, "a-teardown", answer="B")
        self.assertEqual(j["status"], "running")
        self.assertEqual(j["waitedSec"], 30 * 60)
        self.assertEqual(board._dt(j["eta"]) - eta0, timedelta(minutes=30))

    def test_pass_gate_when_lane_taken_goes_to_front_of_queue(self):
        board.add_job(self.st, "a", "script")
        board.start_job(self.st, "a-script")
        self.at(3)
        board.gate_job(self.st, "a-script", "Cổng 2 · Duyệt chi phí")
        board.add_job(self.st, "b", "script")
        board.start_job(self.st, "b-script")
        self.at(10)
        j = board.pass_gate(self.st, "a-script")
        self.assertEqual(j["status"], "queued")
        self.assertTrue(j["resume"])
        board.add_job(self.st, "b", "script")  # another queued job, older product order
        self.at(20)
        board.finish_job(self.st, "b-script", self.home)
        self.assertEqual(board.next_assignments(self.st)[0]["id"], "a-script")

    def test_finish_records_active_minutes_without_gate_wait(self):
        board.add_job(self.st, "a", "research")
        board.start_job(self.st, "a-research")
        self.at(10)
        board.gate_job(self.st, "a-research", 2)
        self.at(70)
        board.pass_gate(self.st, "a-research")
        self.at(80)
        board.finish_job(self.st, "a-research", self.home)
        rows = eta.load_history(self.home)
        self.assertEqual(len(rows), 1)
        self.assertAlmostEqual(rows[0]["minutes"], 20.0)
        self.assertEqual(rows[0]["stage"], "research")

    def test_eta_seed_then_median_of_last_five(self):
        self.assertEqual(eta.estimate("edit", "gon", 3, self.home), 60.0)  # seed 20 x 3 platforms
        self.assertEqual(eta.estimate("script", "kol", 3, self.home), 20.0)  # not per-platform
        self.assertEqual(eta.estimate("no-such-stage", "gon", 1, self.home), eta.DEFAULT_MINUTES)
        for m in (100, 10, 12, 14, 16, 18):  # the 100 falls out of the last five
            eta.record("edit", "gon", 2, m * 2, self.home)
        self.assertEqual(eta.unit_minutes("edit", "gon", self.home), (14.0, "history:5"))
        self.assertEqual(eta.estimate("edit", "gon", 3, self.home), 42.0)
        self.assertEqual(eta.estimate("edit", "kol", 1, self.home), 15.0)  # other mode keeps its seed

    def test_history_skips_torn_line(self):
        eta.record("review", "gon", 1, 9, self.home)
        with eta.history_path(self.home).open("a", encoding="utf-8") as fh:
            fh.write('{"stage": "review", "mo\n')
        eta.record("review", "gon", 1, 11, self.home)
        self.assertEqual(eta.estimate("review", "gon", 1, self.home), 10.0)

    def test_block_and_unblock(self):
        board.add_job(self.st, "a", "assets")
        board.start_job(self.st, "a-assets")
        self.at(5)
        board.block_job(self.st, "a-assets", "Hết credit")
        self.assertEqual(board.get_job(self.st, "a-assets")["status"], "blocked")
        self.assertEqual(board.next_assignments(self.st), [])  # nothing else queued
        self.at(15)
        j = board.unblock_job(self.st, "a-assets")
        self.assertEqual(j["status"], "running")
        self.assertEqual(j["waitedSec"], 600)

    def test_drop_rewires_deps(self):
        board.plan_product(self.st, "p", "P", "gon", "tiktok")
        board.drop_job(self.st, "p-teardown")
        self.assertEqual(board.get_job(self.st, "p-script")["after"], ["p-trend-tiktok"])


class TestOutput(BoardTestCase):
    def test_render_vietnamese_table(self):
        board.plan_product(self.st, "mien-ga", "Miến gà", "gon", "tiktok,facebook")
        board.start_job(self.st, "mien-ga-research")
        board.add_job(self.st, "lotte", "teardown", "Lotte", "kol", "tiktok")
        board.start_job(self.st, "lotte-teardown")
        self.at(4)
        board.gate_job(self.st, "lotte-teardown", 1)
        out = board.render(self.st, self.home)
        for word in ("Agent", "Trạng thái", "Đang làm gì", "Đội trong phòng", "Tiến độ", "Xong dự kiến",
                     "Rảnh", "Đang làm", "Chờ bạn", "Cổng 1 · Chọn hướng", "Hàng chờ", "Sản phẩm"):
            self.assertIn(word, out)
        self.assertIn("Dựng · tiktok", out)
        self.assertIn("Nghiên cứu 2", out)
        self.assertIn("12:10", out)  # whole product, two platforms sharing one checker and one poster
        self.assertIn("09:20", out)

    def test_render_empty_board(self):
        out = board.render(self.st, self.home)
        self.assertIn("Chưa có việc nào", out)
        self.assertEqual(out.count("Rảnh"), 11)  # 2+1+1+1+1+4+1 lanes

    def test_progress_from_elapsed_and_explicit(self):
        board.add_job(self.st, "a", "research")
        board.start_job(self.st, "a-research")
        self.at(10)
        row = next(r for r in board.view(self.st, self.home)["agents"] if r["job"] == "a-research")
        self.assertEqual(row["progress"], 50)
        board.set_progress(self.st, "a-research", 80)
        row = next(r for r in board.view(self.st, self.home)["agents"] if r["job"] == "a-research")
        self.assertEqual(row["progress"], 80)
        self.at(40)
        row = next(r for r in board.view(self.st, self.home)["agents"] if r["job"] == "a-research")
        self.assertIn("(trễ)", row["etaLabel"])

    def test_projection_chains_deps_and_lanes(self):
        board.plan_product(self.st, "p", "P", "gon", "tiktok")
        proj = board.project(self.st, self.home)
        self.assertEqual(proj["p-research"][1], T0 + timedelta(minutes=20))
        self.assertEqual(proj["p-teardown"][0], T0 + timedelta(minutes=25))  # after the 5-min trend check
        # research trend teardown script review voice assets master edit final-check fix caption posting
        total = 20 + 5 + 15 + 15 + 8 + 8 + 40 + 30 + 20 + 5 + 10 + 4 + 5
        self.assertEqual(proj["p-posting-tiktok"][1], T0 + timedelta(minutes=total))

    def test_export_shape(self):
        board.plan_product(self.st, "p", "P", "kol", "tiktok")
        v = board.view(self.st, self.home)
        for key in ("generatedAt", "agents", "gates", "queue", "products", "next", "productsInFlight"):
            self.assertIn(key, v)
        json.dumps(v, ensure_ascii=False)
        self.assertEqual(v["products"][0]["total"], 13)

    def test_export_artifact_doc(self):
        board.plan_product(self.st, "p", "P", "gon", "tiktok")
        board.save(self.st, self.home)
        code, out = self.cli("export", "--artifact-doc")
        doc = json.loads(out)
        self.assertEqual((doc["collection"], doc["doc_id"]), ("bang", "hien-tai"))
        self.assertEqual(doc["collection"], board.PHONE_COLLECTIONS["state"])
        self.assertIn("agents", doc["data"])

    def test_cli_roundtrip_and_files(self):
        code, out = self.cli("plan", "--slug", "mien-ga", "--product", "Miến gà", "--mode", "gon",
                             "--platforms", "tiktok")
        self.assertEqual(code, 0)
        self.assertIn("mien-ga-research", json.loads(out))
        code, out = self.cli("next", "--start")
        self.assertEqual(json.loads(out)[0]["id"], "mien-ga-research")
        self.at(12)
        self.assertEqual(self.cli("progress", "mien-ga-research", "60")[0], 0)
        self.assertEqual(self.cli("gate", "mien-ga-research", "1", "--note", "chọn")[0], 0)
        code, out = self.cli("status", "--short")
        self.assertIn("1 cổng chờ bạn", out)
        self.assertEqual(self.cli("gate", "mien-ga-research", "--pass", "--answer", "A")[0], 0)
        self.at(30)
        self.assertEqual(self.cli("finish", "mien-ga-research")[0], 0)
        code, out = self.cli("render")
        self.assertIn("PHÒNG STUDIO", out)
        code, out = self.cli("export", "--out", os.path.join(self.home, "x.json"))
        data = json.loads(Path(self.home, "x.json").read_text(encoding="utf-8"))
        self.assertEqual(data["products"][0]["done"], 1)
        st = json.loads(Path(self.home, ".phong", "board.json").read_text(encoding="utf-8"))
        self.assertEqual(st["version"], 1)
        self.assertFalse(Path(self.home, ".phong", "board.lock").exists())
        self.assertEqual(len(eta.load_history(self.home)), 1)

    def test_cli_error_exit_code(self):
        buf = io.StringIO()
        from contextlib import redirect_stderr
        with redirect_stderr(buf):
            code, _ = self.cli("finish", "nope")
        self.assertEqual(code, 2)
        self.assertIn("Không thấy", buf.getvalue())
        self.assertFalse(Path(self.home, ".phong", "board.lock").exists())

    def test_status_without_board_does_not_create_files(self):
        code, out = self.cli("status")
        self.assertIn("chưa có bảng", out)
        self.assertFalse(Path(self.home, ".phong").exists())

    def test_old_finished_product_is_archived(self):
        board.add_job(self.st, "a", "research")
        board.start_job(self.st, "a-research")
        self.at(10)
        board.finish_job(self.st, "a-research", self.home)
        board.add_job(self.st, "b", "research")
        self.at(10 + 13 * 60)
        board.save(self.st, self.home)
        self.assertEqual([j["slug"] for j in self.st["jobs"]], ["b"])
        arch = Path(self.home, ".phong", "board-archive.jsonl").read_text(encoding="utf-8")
        self.assertIn("a-research", arch)

    def test_stale_lock_is_broken(self):
        d = Path(self.home, ".phong")
        d.mkdir()
        lock = d / "board.lock"
        lock.write_text("1")
        old = (datetime.now() - timedelta(minutes=5)).timestamp()
        os.utime(lock, (old, old))
        with board.open_board(self.home) as st:
            board.add_job(st, "a", "research")
        self.assertFalse(lock.exists())
        self.assertEqual(len(board.load(self.home)["jobs"]), 1)

    def test_lock_name_is_configurable(self):
        with board._lock(self.home, name="lich.lock"):
            self.assertTrue(Path(self.home, ".phong", "lich.lock").exists())
        self.assertFalse(Path(self.home, ".phong", "lich.lock").exists())

    def test_workspace_found_from_subfolder(self):
        os.environ.pop("PHONG_HOME")
        Path(self.home, ".phong").mkdir()
        sub = Path(self.home, "kol", "linh")
        sub.mkdir(parents=True)
        cwd = os.getcwd()
        try:
            os.chdir(sub)
            self.assertEqual(eta.workspace().resolve(), Path(self.home).resolve())
        finally:
            os.chdir(cwd)


class TestYoutube(BoardTestCase):
    """YouTube Shorts: optional platform, borrows a free dung lane, short seeds and its own ETA history."""

    def test_youtube_borrows_a_free_dung_lane(self):
        self.assertIn("youtube", board.PLATFORMS)
        self.assertNotIn("youtube", self.st["agents"]["dung"]["lanes"])  # still 4 lanes (spec)
        board.add_job(self.st, "a", "edit", platforms="tiktok")
        board.add_job(self.st, "a", "edit", platforms="youtube")
        nxt = {n["id"]: n["lane"] for n in board.next_assignments(self.st)}
        self.assertEqual(nxt["a-edit-tiktok"], "tiktok")
        self.assertIn(nxt["a-edit-youtube"], board.DUNG_LANES)
        self.assertNotEqual(nxt["a-edit-youtube"], "tiktok")
        j = board.start_job(self.st, "a-edit-youtube")
        self.assertEqual(j["etaMin"], eta.YOUTUBE_SEED["edit"])

    def test_youtube_history_is_separate(self):
        board.add_job(self.st, "a", "edit", platforms="youtube")
        board.start_job(self.st, "a-edit-youtube")
        self.at(9)
        board.finish_job(self.st, "a-edit-youtube", self.home)
        self.assertEqual(eta.load_history(self.home)[-1]["platform"], "youtube")
        self.assertEqual(eta.unit_minutes("edit", "gon", self.home, platform="youtube"), (9.0, "history:1"))
        self.assertEqual(eta.unit_minutes("edit", "gon", self.home), (20.0, "seed"))  # TikTok & co. untouched
        self.assertEqual(eta.estimate("edit", "gon", 2, self.home, names=["tiktok", "youtube"]), 29.0)
        self.assertEqual(eta.estimate("script", "gon", 2, self.home, names=["tiktok", "youtube"]), 15.0)
        jobs = board.plan_product(self.st, "p", "P", "gon", "tiktok,youtube")
        self.assertIn("p-posting-youtube", [x["id"] for x in jobs])


class TestDue(BoardTestCase):
    """Weekly schedule: jobs carry a deadline (due) and a slot; the queue goes by due date first."""

    def due(self, hours: float) -> str:
        return (T0 + timedelta(hours=hours)).isoformat()

    def test_queue_orders_by_due_earliest_first(self):
        board.add_job(self.st, "a", "research")                         # no due: after every due job
        board.add_job(self.st, "b", "research", due=self.due(30), slot="2026-W50/T3-1")
        board.add_job(self.st, "c", "research", due=self.due(6), slot="2026-W50/T2-1")
        self.assertEqual([j["id"] for j in board._queue_order(self.st)], ["c-research", "b-research", "a-research"])
        nxt = board.next_assignments(self.st)
        self.assertEqual([n["id"] for n in nxt], ["c-research", "b-research"])  # 2 lanes, 2 products in flight

    def test_due_ties_and_no_due_keep_current_order(self):
        board.add_job(self.st, "new", "script")
        board.add_job(self.st, "old", "research")
        board.start_job(self.st, "old-research")
        self.at(5)
        board.finish_job(self.st, "old-research", self.home)
        board.add_job(self.st, "old", "script")
        self.assertEqual(board.next_assignments(self.st)[0]["id"], "old-script")  # in flight first, as before
        d = self.due(10)
        board.add_job(self.st, "x", "teardown", due=d)
        board.add_job(self.st, "y", "teardown", due=d)
        order = [j["id"] for j in board._queue_order(self.st)]
        self.assertEqual(order[:2], ["x-teardown", "y-teardown"])                 # same due: arrival order
        self.assertEqual(order[2:], ["old-script", "new-script"])

    def test_due_beats_resumed_job(self):
        board.add_job(self.st, "a", "script")
        board.start_job(self.st, "a-script")
        self.at(3)
        board.gate_job(self.st, "a-script", 2)
        board.add_job(self.st, "b", "script")
        board.start_job(self.st, "b-script")
        self.at(5)
        board.pass_gate(self.st, "a-script")                                     # resume, lane taken: queued
        board.add_job(self.st, "a", "script", due=self.due(2))
        self.assertEqual(board._queue_order(self.st)[0]["id"], "a-script-2")

    def test_plan_carries_due_slot_and_keeps_listed_gates(self):
        jobs = board.plan_product(self.st, "mien-ga-0812-2", "Miến gà", "kol", "tiktok", skip="bible,facts",
                                  gates="4", due=self.due(30), slot="2026-W50/T3-2")
        self.assertTrue(all(j["due"] == board._iso(T0 + timedelta(hours=30)) for j in jobs))
        self.assertTrue(all(j["slot"] == "2026-W50/T3-2" for j in jobs))
        self.assertEqual({j["stage"]: j["gateAfter"] for j in jobs if j.get("gateAfter")}, {"posting": "4"})
        none = board.plan_product(self.st, "z", "Z", "gon", "tiktok", gates="none")
        self.assertFalse(any(j.get("gateAfter") for j in none))
        with self.assertRaises(board.BoardError):
            board.plan_product(self.st, "w", "W", "gon", "tiktok", gates="5")
        with self.assertRaises(board.BoardError):
            board.add_job(self.st, "w", "research", due="thứ hai")

    def test_view_and_render_show_slot_and_lateness(self):
        # gon chain without research/trend/teardown = 145 min of seeds; a 2-hour deadline is 25 min late
        board.plan_product(self.st, "p", "P", "gon", "tiktok", skip="research,trend,teardown", gates="4",
                           due=self.due(2), slot="2026-W50/T2-1")
        board.add_job(self.st, "q", "research")                                   # no due
        v = board.view(self.st, self.home)
        prod = next(p for p in v["products"] if p["slug"] == "p")
        self.assertEqual((prod["slot"], prod["lateMin"]), ("2026-W50/T2-1", 25))
        self.assertIn("trễ 25 phút so với hạn 11:00", prod["lateLabel"])
        self.assertIsNone(next(p for p in v["products"] if p["slug"] == "q")["due"])
        first = v["queue"][0]
        self.assertEqual((first["id"], first["lateMin"]), ("p-script", 0))
        self.assertEqual(first["lateLabel"], "kịp hạn 11:00")
        out = board.render(self.st, self.home)
        self.assertIn("lịch 2026-W50/T2-1, trễ 25 phút so với hạn 11:00", out)
        board.start_job(self.st, "p-script")
        self.at(150)                                                              # running past its due
        row = next(r for r in board.view(self.st, self.home)["agents"] if r["job"] == "p-script")
        self.assertGreater(row["lateMin"], 0)
        self.assertIn("trễ", board.render(self.st, self.home))

    def test_cli_due_options_and_due_command(self):
        code, out = self.cli("plan", "--slug", "p", "--product", "P", "--mode", "gon", "--platforms", "tiktok",
                             "--skip", "research,trend,teardown", "--gates", "4", "--due", "2026-12-07T18:00",
                             "--slot", "2026-W50/T3-1")
        self.assertEqual(code, 0)
        ids = json.loads(out)
        self.assertIn("p-posting-tiktok @Cổng 4", ids)
        self.assertNotIn("p-master @Cổng 3", ids)
        code, out = self.cli("add", "--slug", "p", "--stage", "hooks", "--due", "2026-12-06T18:00")
        self.assertEqual(json.loads(out)["due"][:16], "2026-12-06T18:00")
        code, out = self.cli("due", "--slug", "p", "--at", "2026-12-08T18:00", "--slot", "2026-W50/T4-1")
        moved = json.loads(out)
        self.assertTrue(all(m["due"].startswith("2026-12-08T18:00") and m["slot"] == "2026-W50/T4-1" for m in moved))
        code, out = self.cli("export")
        self.assertEqual(json.loads(out)["queue"][0]["slot"], "2026-W50/T4-1")


class TestReviewMode(BoardTestCase):
    def test_plan_review_stages_agents_and_gates(self):
        jobs = board.plan_product(self.st, "mien-ga", "Miến gà", "review", "tiktok")
        ids = [j["id"] for j in jobs]
        self.assertEqual(ids[:9], ["mien-ga-facts", "mien-ga-trend-tiktok", "mien-ga-audit", "mien-ga-shot-plan",
                                   "mien-ga-script", "mien-ga-review", "mien-ga-voice", "mien-ga-gap-shots",
                                   "mien-ga-master"])
        by = {j["id"]: j for j in jobs}
        self.assertEqual([by[i]["agent"] for i in ("mien-ga-audit", "mien-ga-shot-plan", "mien-ga-gap-shots",
                                                   "mien-ga-master")], ["dung", "bien-kich", "san-xuat-hinh", "dung"])
        self.assertEqual({j["id"]: j["gateAfter"] for j in jobs if j.get("gateAfter")},
                         {"mien-ga-shot-plan": "0", "mien-ga-review": "2", "mien-ga-master": "3",
                          "mien-ga-posting-tiktok": "4"})
        self.assertEqual(board.GATES["0"], "Cổng 0 · Tài nguyên")

    def test_cong_0_round_a_parks_the_audit_then_queues_it_fresh(self):
        board.plan_product(self.st, "mien-ga", "Miến gà", "review", "tiktok", skip="trend")
        a = board.gate_job(self.st, "mien-ga-audit", "0", note="chờ bạn gửi tài nguyên")
        self.assertEqual((a["status"], a["gate"], a["startedAt"]), ("waiting_gate", "Cổng 0 · Tài nguyên", None))
        self.assertEqual([n["id"] for n in board.next_assignments(self.st)], ["mien-ga-facts"])
        board.start_job(self.st, "mien-ga-facts", home=self.home)
        self.at(120)
        board.pass_gate(self.st, "mien-ga-audit", "đã gửi")
        self.assertEqual((a["status"], a.get("resume")), ("queued", False))
        board.finish_job(self.st, "mien-ga-facts", self.home)
        self.assertEqual([n["id"] for n in board.next_assignments(self.st)], ["mien-ga-audit"])
        board.start_job(self.st, "mien-ga-audit", home=self.home)
        self.at(135)
        board.finish_job(self.st, "mien-ga-audit", self.home)
        rows = [r for r in eta.load_history(self.home) if r["stage"] == "audit"]
        self.assertAlmostEqual(rows[0]["minutes"], 15.0)  # owner time at the gate is not work time
        self.assertEqual(board.get_job(self.st, "mien-ga-shot-plan")["status"], "queued")

    def test_gates_filter_keeps_cong_0_and_gap_shots_queue_last(self):
        jobs = board.plan_product(self.st, "r", "R", "review", "tiktok", gates="0,4")
        self.assertEqual({j["gateAfter"] for j in jobs if j.get("gateAfter")}, {"0", "4"})
        self.assertEqual(board._gate_set("none"), set())
        board.add_job(self.st, "k", "flow-clips", mode="kol")
        gap = board.add_job(self.st, "r", "gap-shots", agent="san-xuat-hinh")
        order = [j["id"] for j in board._queue_order(self.st) if j["agent"] == "san-xuat-hinh"]
        self.assertEqual(order[-1], gap["id"])
        self.assertLess(order.index("k-flow-clips"), order.index(gap["id"]))


if __name__ == "__main__":
    unittest.main()
