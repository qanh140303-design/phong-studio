"""Unit tests for scripts/lich_tuan.py, the weekly schedule (stdlib unittest; also runs under pytest).

    python -X utf8 -m unittest discover -s plugins/phong-studio/tests -p "test_lich_tuan.py" -v
"""
from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import board  # noqa: E402
import lich_tuan as L  # noqa: E402

T0 = datetime(2026, 12, 2, 9, 0, 0).astimezone()  # Wednesday of ISO week 49; next week = 2026-W50 (07–13/12)
GON_CHAIN = 15 + 8 + 8 + 40 + 30 + 20 + 5 + 10 + 4 + 5     # script … posting, seeds, one platform = 145
KOL_CHAIN = 20 + 10 + 25 + 5 + 60 + 10 + 30 + 8 + 10 + 4 + 5  # script … posting, seeds, one platform = 187


class LichCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.home = self._tmp.name
        self._env = {k: os.environ.get(k) for k in ("PHONG_HOME", "PHONG_NOW")}
        os.environ["PHONG_HOME"] = self.home
        self.at(T0)

    def tearDown(self):
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        self._tmp.cleanup()

    def at(self, dt: datetime) -> datetime:
        os.environ["PHONG_NOW"] = dt.isoformat()
        return dt

    def local(self, *args) -> datetime:
        return datetime(*args).astimezone()

    def config(self, **kw):
        d = Path(self.home, ".phong")
        d.mkdir(exist_ok=True)
        (d / "config.json").write_text(json.dumps(kw), encoding="utf-8")

    def cli(self, *args) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = L.main(["--home", self.home, *args])
        return code, out.getvalue(), err.getvalue()

    def week(self, wid="2026-W50") -> dict:
        return L.load_week(wid, self.home)

    def make(self, plats="tiktok", **kw) -> dict:
        week, _ = L.create_week(self.home, nen_tang=plats, **kw)
        return week

    def fill(self, slots: list[dict], wid="2026-W50", **extra) -> dict:
        with L.open_weeks(self.home, [wid]) as weeks:
            return L.fill_week(weeks[wid], {"slots": slots, **extra})

    def fill_all(self, mode="gon", wid="2026-W50"):
        ids = [s["id"] for s in self.week(wid)["slots"]]
        self.fill([{"id": i, "sanPham": "Miến Gà", "tenSanPham": "Miến gà", "cheDo": mode, "goc": "tiện",
                    "hook": f"hook {i}", "creditDuKien": 100} for i in ids], wid)

    def do(self, fn, *args, wid="2026-W50", **kw):
        with L.open_weeks(self.home, [wid]) as weeks:
            return fn(weeks[wid], *args, **kw)


class TestCreate(LichCase):
    def test_default_is_next_week_with_21_slots(self):
        week = self.make("tiktok,facebook")
        self.assertEqual((week["tuan"], week["tuNgay"], week["denNgay"]), ("2026-W50", "2026-12-07", "2026-12-13"))
        self.assertEqual(len(week["slots"]), 21)
        first, last = week["slots"][0], week["slots"][-1]
        self.assertEqual((first["id"], first["ngay"], first["gio"]), ("T2-1", "2026-12-07", "12:00"))
        self.assertEqual((last["id"], last["ngay"], last["gio"]), ("CN-3", "2026-12-13", "21:15"))
        self.assertEqual(first["nenTang"], ["tiktok", "facebook"])
        self.assertTrue(all(s["trangThai"] == "ke-hoach" for s in week["slots"]))
        self.assertTrue(Path(self.home, ".phong", "lich", "2026-W50.json").exists())
        with self.assertRaises(L.LichError):
            self.make()
        self.assertEqual(len(L.create_week(self.home, nen_tang="tiktok", overwrite=True)[0]["slots"]), 21)

    def test_config_times_and_posts_per_day(self):
        self.config(lich_khung_gio=["20:00", "12:00"], bai_moi_ngay=2, duyet_hang_ngay=False)
        week = self.make()
        self.assertEqual(len(week["slots"]), 14)
        self.assertEqual(week["khungGio"], ["12:00", "20:00"])
        self.assertFalse(L.settings(self.home, week)["duyet_hang_ngay"])
        with self.assertRaises(L.LichError):
            L.create_week(self.home, tuan="2026-W51", nen_tang="tiktok", gio="9:00,12h30", bai_moi_ngay=3)
        w51, _ = L.create_week(self.home, tuan="2026-W51", nen_tang="tiktok", gio="9:00,12h30", bai_moi_ngay=2)
        self.assertEqual(w51["khungGio"], ["09:00", "12:30"])
        with self.assertRaises(L.LichError):
            L.create_week(self.home, tuan="2026-W52", nen_tang="myspace")

    def test_defaults_live_in_phong_paths(self):
        d = L._config_defaults()
        self.assertEqual(d["lich_khung_gio"], ["12:00", "19:30", "21:15"])
        self.assertEqual((d["lich_han_gio"], d["duyet_hang_ngay"], d["bai_moi_ngay"]), ("18:00", True, 3))

    def test_current_week_skips_past_slots(self):
        week, skipped = L.create_week(self.home, tuan="2026-W49", nen_tang="tiktok")
        self.assertEqual(skipped, 6)  # Monday and Tuesday are over at Wednesday 09:00
        self.assertEqual(len(week["slots"]), 15)
        self.assertEqual(week["slots"][0]["id"], "T4-1")


class TestYoutube(LichCase):
    """YouTube Shorts ("youtube") is optional: off unless the week's platforms include it."""

    def test_default_platforms_leave_youtube_off(self):
        week, _ = L.create_week(self.home)
        self.assertEqual(week["nenTang"], ["tiktok", "facebook", "instagram", "threads"])
        self.assertFalse(L.week_view(week, self.home)["coYoutube"])
        with self.assertRaises(L.LichError):  # a Shorts slot in a week without Shorts
            self.fill([{"id": "T2-1", "nenTang": "youtube"}])
        self.config(nen_tang_mac_dinh=["tiktok", "youtube"])
        w51, _ = L.create_week(self.home, tuan="2026-W51")
        self.assertEqual(w51["nenTang"], ["tiktok", "youtube"])

    def test_youtube_week_and_short_chain(self):
        week = self.make("tiktok,youtube")
        self.assertTrue(L.week_view(week, self.home)["coYoutube"])
        self.fill([{"id": "T2-1", "nenTang": "tiktok", "sanPham": "x", "cheDo": "gon"},
                   {"id": "T3-1", "nenTang": "youtube", "nguon": "T2-1"}])
        self.do(L.approve, ["T2-1", "T3-1"], answer="ok")
        # the Shorts cut adds edit 6 + final-check 3 + fix 4 + caption 3 + posting 3, not a full platform's 44
        self.assertEqual(L.chain_minutes("gon", ["tiktok", "youtube"], self.home), GON_CHAIN + 19)
        self.assertEqual(L.chain_minutes("gon", 2, self.home), GON_CHAIN + 44)
        with L.open_weeks(self.home) as weeks:
            r = L.due_report(weeks, self.home, trong_h=200)["denHan"][0]
        self.assertIn("--platforms tiktok,youtube", r["lenhBoard"])
        self.assertEqual(r["chuoiPhut"], GON_CHAIN + 19)


class TestReviewSlots(LichCase):
    """Mode review in a week: one Cổng 0 per product per week, shared by all its review slots."""

    def test_one_cong0_per_product_then_the_slots_start(self):
        self.make()
        self.fill([{"id": "T3-1", "sanPham": "son-moi", "cheDo": "review"},
                   {"id": "T4-1", "sanPham": "son-moi", "cheDo": "review"},
                   {"id": "T3-2", "sanPham": "x", "cheDo": "gon"}])
        self.do(L.approve, day="2026-12-08", answer="ok")
        self.do(L.approve, ["T4-1"], answer="ok")
        self.assertEqual(L.chain_minutes("review", ["tiktok"], self.home),
                         15 + 8 + 8 + 30 + 30 + 20 + 5 + 10 + 4 + 5)  # script … posting, no audit/shot-plan per slot
        self.at(self.local(2026, 12, 7, 17, 0))  # Tuesday's slots are due by Monday 18:00
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home)
        self.assertEqual(rep["hoiTaiNguyen"], [{"tuan": "2026-W50", "sanPham": "son-moi", "slots": ["T3-1", "T4-1"]}])
        self.assertEqual([r["slot"] for r in rep["choTaiNguyen"]], ["2026-W50/T3-1"])
        self.assertEqual([r["slot"] for r in rep["denHan"]], ["2026-W50/T3-2"])  # the Gọn slot goes on
        code, out, _ = self.cli("cong0", "son-moi", "--tuan", "2026-W50", "--hoi")
        self.assertEqual(json.loads(out)["slots"], ["T3-1", "T4-1"])
        v = L.week_view(self.week(), self.home)
        t31 = next(s for d in v["ngay"] for s in d["slots"] if s["id"] == "T3-1")
        self.assertTrue(t31["choBan"])
        self.assertIn("một lần cho cả tuần", t31["buocTiep"])
        self.assertEqual(v["taiNguyen"]["son-moi"]["trangThai"], "da-hoi")
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home)
        self.assertEqual(rep["hoiTaiNguyen"], [])
        self.assertIn("CHỜ TÀI NGUYÊN 2026-W50/T3-1", L.due_text(rep))
        code, out, _ = self.cli("cong0", "son-moi", "--tuan", "2026-W50", "--xong", "--tra-loi", "S04 Flow")
        self.assertEqual(json.loads(out)["cong0"]["trangThai"], "xong")
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home)
        r = next(x for x in rep["denHan"] if x["slot"] == "2026-W50/T3-1")
        self.assertIn("--mode review", r["lenhBoard"])
        self.assertIn("--skip facts,trend,audit,shot-plan", r["lenhBoard"])
        self.assertIn("--gates 4", r["lenhBoard"])
        code, _, err = self.cli("cong0", "x", "--tuan", "2026-W50", "--hoi")
        self.assertEqual(code, 2)
        self.assertIn("không có bài review", err)


class TestFillAndApprove(LichCase):
    def test_fill_validates_and_adds(self):
        self.make()
        out = self.fill([{"id": "T2-1", "sanPham": "Miến Gà", "cheDo": "KOL", "nhanVat": "linh", "goc": "đêm khuya",
                          "hook": "3 phút có bát miến", "yTuongCaption": "ăn khuya", "creditDuKien": 150},
                         {"ngay": "2026-12-12", "gio": "8:00", "sanPham": "lotte", "cheDo": "gon"}],
                        nganSach=2000)
        self.assertEqual((out["doi"], out["them"]), (["T2-1"], ["T7-4"]))
        week = self.week()
        s = next(x for x in week["slots"] if x["id"] == "T2-1")
        self.assertEqual((s["sanPham"], s["cheDo"], s["creditDuKien"]), ("mien-ga", "kol", 150))
        self.assertEqual(L.run_slug(s), "mien-ga-0712-1")
        new = next(x for x in week["slots"] if x["id"] == "T7-4")
        self.assertEqual((new["gio"], new["luc"][:16]), ("08:00", "2026-12-12T08:00"))
        self.assertEqual(week["nganSach"]["credit"], 2000)
        for bad in ({"id": "T9-1"}, {"id": "T2-1", "cheDo": "ugc"}, {"id": "T2-1", "nenTang": "myspace"},
                    {"ngay": "2026-12-20", "gio": "10:00"}, {"gio": "10:00"}):
            with self.assertRaises(L.LichError):
                self.fill([bad])

    def test_approve_week_then_change_resets_slot(self):
        self.make()
        self.fill_all()
        self.fill([{"id": "CN-3", "sanPham": None}])  # one slot left unfilled
        with L.open_weeks(self.home, ["2026-W50"]) as weeks:
            weeks["2026-W50"]["nganSach"]["credit"] = 2000
            out = L.approve(weeks["2026-W50"], all_=True, answer="ok cả tuần")
        self.assertEqual(len(out["duyet"]), 20)
        self.assertEqual(out["boQua"][0]["id"], "CN-3")
        week = self.week()
        self.assertTrue(week["nganSach"]["daDuyet"])
        self.assertEqual(week["duyet"]["lichSu"][-1]["phamVi"], "tuan")
        out = self.fill([{"id": "T2-1", "hook": "hook mới"}])
        self.assertEqual(out["veKeHoach"], ["T2-1"])
        self.fill([{"id": "T2-2", "creditDuKien": 120}])  # not content: stays approved
        week = self.week()
        st = {s["id"]: s["trangThai"] for s in week["slots"]}
        self.assertEqual((st["T2-1"], st["T2-2"]), ("ke-hoach", "da-duyet"))
        out = self.do(L.approve, ["T2-1"], answer="ok")
        self.assertEqual(out["duyet"], ["T2-1"])
        with self.assertRaises(L.LichError):
            self.do(L.approve, ["CN-3"], answer="ok")  # unfilled
        out = self.do(L.approve, day="2026-12-08", answer="ok")
        self.assertEqual(out["duyet"], [])  # already approved: nothing to do, no error

    def test_video_approval_only_for_finished_videos(self):
        self.make()
        self.fill_all()
        self.do(L.approve, all_=True, answer="ok")
        out = self.do(L.approve, day="2026-12-07", answer="đăng", video=True)
        self.assertEqual(out["duyet"], [])
        with self.assertRaises(L.LichError):
            self.do(L.approve, ["T2-1"], answer="đăng", video=True)


class TestDeadlines(LichCase):
    def test_deadline_is_evening_before_minus_chain(self):
        self.make()
        self.fill([{"id": "T3-2", "sanPham": "mien-ga", "cheDo": "kol", "creditDuKien": 150}])
        self.do(L.approve, ["T3-2"], answer="ok")
        s = next(x for x in self.week()["slots"] if x["id"] == "T3-2")
        self.assertEqual(L.deadline(s, L.settings(self.home)), self.local(2026, 12, 7, 18, 0))
        self.assertEqual(L.chain_minutes("kol", 1, self.home), KOL_CHAIN)
        self.assertEqual(L.chain_minutes("gon", 2, self.home), GON_CHAIN + 20 + 5 + 10 + 4 + 5)
        start = self.local(2026, 12, 7, 18, 0) - timedelta(minutes=60 + KOL_CHAIN)  # 13:53
        self.at(start - timedelta(minutes=1))
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home)
        self.assertEqual(rep["denHan"], [])
        self.assertEqual(rep["sapToi"][0]["batDau"], L._iso(start))
        with L.open_weeks(self.home) as weeks:
            self.assertEqual(len(L.due_report(weeks, self.home, trong_h=1)["denHan"]), 1)  # look-ahead
        self.at(start)
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home)
        r = rep["denHan"][0]
        self.assertEqual((r["slot"], r["runSlug"], r["treMin"]), ("2026-W50/T3-2", "mien-ga-0812-2", 0))
        self.assertIn("--gates 4", r["lenhBoard"])
        self.assertIn("--skip bible,facts", r["lenhBoard"])
        self.assertIn("--slot 2026-W50/T3-2", r["lenhBoard"])
        self.assertIn("--due 2026-12-07T18:00:00", r["lenhBoard"])

    def test_config_deadline_hour_and_no_daily_review(self):
        self.config(lich_han_gio="15:00", duyet_hang_ngay=False)
        self.make()
        self.fill([{"id": "T3-1", "sanPham": "x", "cheDo": "gon"}])
        self.do(L.approve, ["T3-1"], answer="ok")
        self.at(self.local(2026, 12, 7, 15, 0) - timedelta(minutes=GON_CHAIN))
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home, du_phong=0)
        self.assertEqual(rep["denHan"][0]["slot"], "2026-W50/T3-1")
        self.assertIn("--gates none", rep["denHan"][0]["lenhBoard"])

    def test_two_at_a_time_pushes_the_third_slot_earlier(self):
        self.make()
        self.fill([{"id": f"T3-{i}", "sanPham": "x", "cheDo": "gon"} for i in (1, 2, 3)])
        self.do(L.approve, day="2026-12-08", answer="ok")
        with L.open_weeks(self.home) as weeks:
            starts = L.plan_starts(weeks, self.home, du_phong=0)
        han = self.local(2026, 12, 7, 18, 0)
        got = sorted(v["batDau"] for v in starts.values())
        self.assertEqual(got, [han - timedelta(minutes=2 * GON_CHAIN), han - timedelta(minutes=GON_CHAIN),
                               han - timedelta(minutes=GON_CHAIN)])
        self.assertEqual(starts["2026-W50/T3-1"]["batDau"], han - timedelta(minutes=2 * GON_CHAIN))  # earliest post

    def test_budget_flag_on_due_slots(self):
        self.make()
        self.fill([{"id": "T3-1", "sanPham": "x", "cheDo": "gon", "creditDuKien": 300},
                   {"id": "T3-2", "sanPham": "y", "cheDo": "gon", "creditDuKien": 300}], nganSach=500)
        self.do(L.approve, day="2026-12-08", answer="ok")
        self.at(self.local(2026, 12, 7, 17, 0))
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home)
        self.assertEqual([r["duNganSach"] for r in rep["denHan"]], [True, False])

    def test_missed_slot_is_reported(self):
        self.make()
        self.fill([{"id": "T2-1", "sanPham": "x", "cheDo": "gon"}])
        self.do(L.approve, ["T2-1"], answer="ok")
        self.at(self.local(2026, 12, 7, 12, 0))
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home)
        self.assertEqual([r["slot"] for r in rep["lo"]], ["2026-W50/T2-1"])
        self.assertIn("Đã qua giờ đăng", L.render(self.week(), self.home))


class TestProductionAndPosting(LichCase):
    def plan_on_board(self, ref="T3-1", mode="gon", plats="tiktok", gates="4") -> list[str]:
        s = next(x for x in self.week()["slots"] if x["id"] == ref)
        st = board.load(self.home)
        jobs = board.plan_product(st, L.run_slug(s), s["sanPham"], mode, plats, skip=L.WEEKLY_SKIP[mode], gates=gates,
                                  due=L.deadline(s, L.settings(self.home)), slot=f"2026-W50/{ref}")
        board.save(st, self.home)
        return [j["id"] for j in jobs]

    def run_all(self):
        st = board.load(self.home)
        for j in sorted(st["jobs"], key=lambda x: x["seq"]):
            if j["status"] == "queued":
                board.start_job(st, j["id"], force=True, home=self.home)
            if j["status"] == "running":
                board.finish_job(st, j["id"], self.home, record=False)
        board.save(st, self.home)

    def test_link_needs_approval_then_follows_the_board(self):
        self.make()
        self.fill([{"id": "T3-1", "sanPham": "mien-ga", "cheDo": "gon", "creditDuKien": 200}], nganSach=1000)
        with self.assertRaises(L.LichError):
            self.do(lambda w: L.link_slot(w, L.find_slot({"2026-W50": w}, "T3-1", "2026-W50")[1], self.home,
                                          jobs="x"))
        self.do(L.approve, ["T3-1"], answer="ok")
        ids = self.plan_on_board()
        code, out, _ = self.cli("gan", "T3-1", "--tuan", "2026-W50", "--slug", "mien-ga-0812-1", "--credit", "120")
        self.assertEqual(code, 0)
        res = json.loads(out)
        self.assertEqual((res["trangThai"], res["jobs"]), ("dang-lam", ids))
        self.assertEqual(res["nganSach"]["daDung"], 120)
        self.assertEqual(res["nganSach"]["dangGiu"], 80)
        st = board.load(self.home)
        board.start_job(st, "mien-ga-0812-1-script", home=self.home)
        board.save(st, self.home)
        week = self.week()
        with L.open_weeks(self.home, ["2026-W50"]) as weeks:
            s = weeks["2026-W50"]["slots"][[x["id"] for x in week["slots"]].index("T3-1")]
            self.assertIn("Biên kịch · Kịch bản", s["buoc"])
        self.run_all()
        with L.open_weeks(self.home, ["2026-W50"]) as weeks:
            s = L.find_slot(weeks, "T3-1", "2026-W50")[1]
            self.assertEqual((s["trangThai"], s["buoc"]), ("cho-duyet-video", "Video xong, chờ Cổng 4"))
        v = L.week_view(self.week(), self.home)
        slot = next(x for d in v["ngay"] for x in d["slots"] if x["id"] == "T3-1")
        self.assertTrue(slot["choBan"])
        self.assertIn("Chờ bạn duyệt video (Cổng 4) lúc 20:00 07/12", slot["buocTiep"])

    def test_schedule_needs_cong4_when_daily(self):
        self.make("tiktok,facebook")
        self.fill([{"id": "T3-1", "sanPham": "mien-ga", "cheDo": "gon"}])
        self.do(L.approve, ["T3-1"], answer="ok")
        self.plan_on_board(plats="tiktok,facebook")
        self.cli("gan", "T3-1", "--tuan", "2026-W50", "--slug", "mien-ga-0812-1")
        self.run_all()
        code, _, err = self.cli("len-lich", "T3-1", "--tuan", "2026-W50", "--buffer-id", "b1", "--nen-tang", "tiktok")
        self.assertEqual(code, 2)
        self.assertIn("Cổng 4", err)
        code, out, _ = self.cli("duyet", "--tuan", "2026-W50", "--ngay", "2026-12-08", "--video", "--tra-loi", "đăng")
        self.assertEqual(json.loads(out)["duyet"], ["T3-1"])
        code, out, _ = self.cli("len-lich", "2026-W50/T3-1", "--buffer-id", "b1", "--nen-tang", "tiktok")
        self.assertEqual(json.loads(out)["trangThai"], "cho-duyet-video")  # facebook not yet
        code, out, _ = self.cli("len-lich", "2026-W50/T3-1", "--goi-dang-tay", "--thu-muc", "results/facebook/x",
                                "--nen-tang", "facebook")
        res = json.loads(out)
        self.assertEqual((res["trangThai"], res["dang"]["facebook"]["cach"]), ("da-len-lich", "goi-dang-tay"))
        self.assertIn("Buffer + gói đăng tay", L.render(self.week(), self.home))
        code, out, _ = self.cli("da-dang", "2026-W50/T3-1", "--nen-tang", "tiktok", "--url", "https://x")
        self.assertEqual(json.loads(out)["trangThai"], "da-len-lich")
        code, out, _ = self.cli("da-dang", "2026-W50/T3-1", "--nen-tang", "facebook")
        self.assertEqual(json.loads(out)["trangThai"], "da-dang")

    def test_without_daily_review_schedule_after_final_check(self):
        self.config(duyet_hang_ngay=False)
        self.make()
        self.fill([{"id": "T3-1", "sanPham": "mien-ga", "cheDo": "kol"}])
        self.do(L.approve, ["T3-1"], answer="ok")
        ids = self.plan_on_board(mode="kol", gates="none")
        self.assertFalse(any(j.get("gateAfter") for j in board.load(self.home)["jobs"]))
        self.cli("gan", "T3-1", "--tuan", "2026-W50", "--jobs", ",".join(ids))
        self.run_all()
        code, out, _ = self.cli("len-lich", "T3-1", "--tuan", "2026-W50", "--buffer-id", "b9")
        self.assertEqual(json.loads(out)["trangThai"], "da-len-lich")

    def test_cut_slot_rides_on_its_source(self):
        self.make("tiktok,facebook")
        self.fill([{"id": "T2-3", "sanPham": "mien-ga", "cheDo": "kol", "nhanVat": "linh", "hook": "h1"},
                   {"id": "T3-3", "nenTang": "facebook", "nguon": "T2-3"}])
        cut = next(x for x in self.week()["slots"] if x["id"] == "T3-3")
        self.assertEqual((cut["nguon"], cut["sanPham"], cut["hook"]), ("2026-W50/T2-3", "mien-ga", "h1"))
        with self.assertRaises(L.LichError):
            self.fill([{"id": "T2-1", "nguon": "T3-3"}])                  # a cut of a cut
        with self.assertRaises(L.LichError):
            self.fill([{"id": "T2-1", "nenTang": "facebook", "nguon": "T2-3"}])  # source must post first
        self.do(L.approve, ["T2-3", "T3-3"], answer="ok")
        out = self.fill([{"id": "T2-3", "hook": "h2"}])                   # the source changes: its cut too
        self.assertEqual(sorted(out["veKeHoach"]), ["T2-3", "T3-3"])
        self.do(L.approve, ["T2-3", "T3-3"], answer="ok")
        self.at(self.local(2026, 12, 6, 15, 0))
        with L.open_weeks(self.home) as weeks:
            rep = L.due_report(weeks, self.home, trong_h=24)
        self.assertEqual([r["slot"] for r in rep["denHan"]], ["2026-W50/T2-3"])  # one production for both
        r = rep["denHan"][0]
        self.assertEqual(r["kemBanCat"], ["2026-W50/T3-3"])
        self.assertIn("--platforms tiktok,facebook", r["lenhBoard"])
        self.assertEqual(r["chuoiPhut"], KOL_CHAIN + 8 + 10 + 4 + 5)
        st = board.load(self.home)
        board.plan_product(st, "mien-ga-0712-3", "mien-ga", "kol", "tiktok,facebook", skip=L.WEEKLY_SKIP["kol"],
                           gates="4", slot="2026-W50/T2-3")
        board.save(st, self.home)
        code, out, _ = self.cli("gan", "T2-3", "--tuan", "2026-W50", "--slug", "mien-ga-0712-3")
        self.assertEqual(json.loads(out)["kemBanCat"], ["T3-3"])
        self.run_all()
        with L.open_weeks(self.home, ["2026-W50"]) as weeks:
            st = {x["id"]: x["trangThai"] for x in weeks["2026-W50"]["slots"]}
        self.assertEqual((st["T2-3"], st["T3-3"]), ("cho-duyet-video", "cho-duyet-video"))
        self.assertIn("cắt từ T2-3", L.render(self.week(), self.home))

    def test_error_retry_and_drop(self):
        self.make()
        self.fill([{"id": "T3-1", "sanPham": "mien-ga", "cheDo": "gon"}, {"id": "T3-2", "sanPham": "x", "cheDo": "gon"}])
        self.do(L.approve, day="2026-12-08", answer="ok")
        ids = self.plan_on_board()
        self.cli("gan", "T3-1", "--tuan", "2026-W50", "--slug", "mien-ga-0812-1")
        code, out, _ = self.cli("loi", "T3-1", "--tuan", "2026-W50", "--ly-do", "Flow hỏng")
        self.assertEqual(json.loads(out)["trangThai"], "loi")
        code, out, _ = self.cli("gan", "T3-1", "--tuan", "2026-W50", "--jobs", ids[0])
        self.assertEqual(json.loads(out)["trangThai"], "dang-lam")
        code, out, _ = self.cli("huy", "T3-1", "T3-2", "--tuan", "2026-W50", "--ly-do", "đổi kế hoạch")
        res = json.loads(out)
        self.assertEqual(res[0]["boViecBang"], ids)
        self.assertEqual(res[1]["trangThai"], "bo")


class TestViewsAndCli(LichCase):
    def test_render_export_and_artifact_doc(self):
        self.make("tiktok,facebook")
        self.fill([{"id": "T2-1", "sanPham": "mien-ga", "tenSanPham": "Miến gà", "cheDo": "kol", "nhanVat": "linh",
                    "goc": "ăn khuya", "hook": "3 phút có bát miến"}])
        out = L.render(self.week(), self.home)
        for word in ("LỊCH TUẦN 2026-W50", "07/12 – 13/12", "Thứ 2 · 07/12", "Chủ nhật · 13/12", "Miến gà (KOL · linh)",
                     "ăn khuya · 3 phút có bát miến", "!Kế hoạch", "Chờ bạn duyệt kế hoạch", "Chờ soạn nội dung",
                     "Nhớ bật nhãn AI trên nền tảng"):
            self.assertIn(word, out)
        code, out, _ = self.cli("export", "--tuan", "2026-W50", "--artifact-doc")
        doc = json.loads(out)
        self.assertEqual((doc["collection"], doc["doc_id"]), ("lich", "2026-W50"))
        data = doc["data"]
        self.assertEqual([len(d["slots"]) for d in data["ngay"]], [3] * 7)
        self.assertEqual(data["ngay"][0]["slots"][0]["choBan"], True)
        self.assertEqual(data["ngay"][0]["slots"][1]["choBan"], False)
        self.assertEqual((data["duyet"]["trangThai"], data["choBan"], data["duyetHangNgay"]), ("chua", 1, True))
        for key in ("tuan", "tuNgay", "denNgay", "capNhat", "nganSach", "dem", "trangThaiNhan", "gioCong4", "hanGio"):
            self.assertIn(key, data)

    def test_cli_roundtrip(self):
        code, out, _ = self.cli("tao", "--nen-tang", "tiktok", "--ngan-sach", "1500")
        self.assertEqual((code, json.loads(out)["baiMoi"]), (0, 21))
        f = Path(self.home, "de-xuat.json")
        f.write_text(json.dumps({"tuan": "2026-W50", "slots": [
            {"id": "T2-1", "sanPham": "mien-ga", "cheDo": "gon", "goc": "a", "hook": "b"}]}), encoding="utf-8")
        code, out, _ = self.cli("dien", str(f))
        self.assertEqual(json.loads(out)["doi"], ["T2-1"])
        code, out, _ = self.cli("duyet", "T2-1", "--tuan", "2026-W50", "--tra-loi", "ok")
        self.assertEqual(json.loads(out)["duyet"], ["T2-1"])
        code, out, _ = self.cli("den-han", "--json")
        rep = json.loads(out)
        self.assertEqual(rep["sapToi"][0]["slot"], "2026-W50/T2-1")
        code, out, _ = self.cli("den-han")
        self.assertIn("Chưa có bài nào đến hạn làm. Bài kế tiếp: 2026-W50/T2-1", out)
        code, out, _ = self.cli("trang-thai", "--tuan", "2026-W50", "--ngay", "2026-12-07")
        self.assertIn("Thứ 2 · 07/12:", out)
        self.assertIn("12:00 T2-1 tiktok", out)
        code, out, _ = self.cli("render", "--tuan", "2026-W50")
        self.assertIn("LỊCH TUẦN", out)
        code, _, err = self.cli("duyet", "T9-9", "--tuan", "2026-W50", "--tra-loi", "ok")
        self.assertEqual(code, 2)
        self.assertIn("không có bài", err)
        self.assertFalse(Path(self.home, ".phong", "lich.lock").exists())

    def test_no_files_without_a_week(self):
        code, out, _ = self.cli("den-han")
        self.assertIn("Chưa có lịch tuần", out)
        code, out, _ = self.cli("render")
        self.assertIn("Chưa có lịch tuần", out)
        self.assertFalse(Path(self.home, ".phong", "lich").exists())
        self.assertIsNone(L.hook_line(self.home))

    def test_hook_line(self):
        self.make()
        self.fill([{"id": "T2-1", "sanPham": "x", "cheDo": "gon"}])
        line = L.hook_line(self.home)
        self.assertIn("2026-W50", line)
        self.assertIn("1 bài chờ bạn", line)
        self.assertIn("tạo lại", line)


if __name__ == "__main__":
    unittest.main()
