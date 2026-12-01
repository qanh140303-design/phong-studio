"""Dry-run smoke tests for the ported KOL scripts: no network, no credits, no Chrome, no ffmpeg render.

Runs every step that spends nothing against a throwaway workspace built from templates/workspace (the sample character
kol/_vi-du and the miến gà example product san-pham/_vi-du-mien-ga), plus the shared path/key helper.

    python -X utf8 -m unittest discover -s plugins/phong-studio/tests -p "test_kol_dry_run.py" -v
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the plugin from these tests
PLUGIN = Path(__file__).resolve().parent.parent
S = PLUGIN / "scripts"
TEMPLATE_WS = PLUGIN / "templates" / "workspace"
NV, SP = "_vi-du", "_vi-du-mien-ga"
RUN = f"kol/{NV}/thu-mien-ga"
LO = f"kol/{NV}/lo/thu.json"
FAKE_KEY = "fake-key-for-tests-0000"  # not a real key; the tests check it is never printed


def py(*args, ws, env_extra=None, check=True):
    env = {k: v for k, v in os.environ.items() if k not in ("SCRAPECREATORS_API_KEY", "GEMINI_API_KEY", "ELEVENLABS_API_KEY", "HIGGSFIELD_API_KEY")}
    env.update(PHONG_HOME=str(ws), CLAUDE_PLUGIN_ROOT=str(PLUGIN), PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1", **(env_extra or {}))
    r = subprocess.run([sys.executable, "-X", "utf8", *map(str, args)], cwd=ws, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=120)
    if check and r.returncode != 0:
        raise AssertionError(f"{args[0]} exited {r.returncode}\nSTDOUT:\n{r.stdout[-2000:]}\nSTDERR:\n{r.stderr[-2000:]}")
    return r


class Workspace(unittest.TestCase):
    """A fresh workspace per test: the template data, a .phong/config.json with key files inside the temp folder."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="phong-ws-")
        self.ws = Path(self._tmp.name)
        shutil.copytree(TEMPLATE_WS, self.ws, dirs_exist_ok=True)
        (self.ws / ".phong").mkdir(exist_ok=True)
        keydir = self.ws / "keys"
        keydir.mkdir()
        (keydir / "elevenlabs").write_text(FAKE_KEY, encoding="utf-8")
        cfg = {"keys": {"elevenlabs_file": str(keydir / "elevenlabs"), "higgsfield_file": str(keydir / "khong-co")},
               "downloads_dir": str(self.ws / "tai-ve")}
        (self.ws / ".phong" / "config.json").write_text(json.dumps(cfg), encoding="utf-8")

    def tearDown(self):
        self._tmp.cleanup()

    def read(self, rel):
        return (self.ws / rel).read_text(encoding="utf-8")

    def fake_start_images(self):
        kb = json.loads(self.read(f"{RUN}/kich-ban.json"))
        for c in kb["canh"]:
            p = self.ws / c["khung"]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"\x89PNG\r\n\x1a\n")  # a placeholder, never looked at by the dry runs


class TestPaths(Workspace):
    def load_pp(self):
        os.environ["PHONG_HOME"] = str(self.ws)
        os.environ["CLAUDE_PLUGIN_ROOT"] = str(PLUGIN)
        spec = importlib.util.spec_from_file_location("phong_paths_t", S / "common" / "phong_paths.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m

    def tearDown(self):
        for k in ("PHONG_HOME", "CLAUDE_PLUGIN_ROOT"):
            os.environ.pop(k, None)
        super().tearDown()

    def test_roots_config_and_layout(self):
        PP = self.load_pp()
        self.assertEqual(Path(PP.workspace()), self.ws)
        self.assertEqual(Path(PP.plugin_root()), PLUGIN)
        self.assertEqual(Path(PP.downloads_dir()), self.ws / "tai-ve")
        self.assertTrue(Path(PP.template_ugc("index.html")).is_file())
        self.assertTrue(Path(PP.bo_cong_cu("fonts", "font-face.css")).is_file())
        self.assertEqual(Path(PP.tracker("tiktok")), self.ws / "results" / "creative-tracker" / "tiktok.csv")
        self.assertEqual(Path(PP.chan_dung(NV)), self.ws / "kol" / NV / "ho-so" / "chan-dung.png")
        self.assertEqual(PP.nv_of(str(self.ws / RUN / "qa" / "lien-mach")), NV)
        sp = PP.san_pham(SP)
        self.assertEqual(sp["trang_thai"]["thu_tu"][0], "khong")
        self.assertEqual(Path(PP.kho_xen(SP, sp)), self.ws / "san-pham" / SP / "kho-xen")

    def test_workspace_found_from_a_subfolder(self):
        os.environ.pop("PHONG_HOME", None)
        sub = self.ws / RUN
        old = os.getcwd()
        try:
            os.chdir(sub)
            spec = importlib.util.spec_from_file_location("phong_paths_t2", S / "common" / "phong_paths.py")
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            self.assertEqual(Path(m.workspace()), self.ws)
        finally:
            os.chdir(old)
            os.environ.pop("PHONG_HOME", None)

    def test_keys_read_never_printed(self):
        PP = self.load_pp()
        self.assertEqual(PP.key("elevenlabs"), FAKE_KEY)
        self.assertFalse(PP.has_key("higgsfield"))
        os.environ.pop("GEMINI_API_KEY", None)
        with self.assertRaises(KeyError) as cm:
            PP.key("gemini")
        self.assertIn("GEMINI_API_KEY", str(cm.exception))
        os.environ["SCRAPECREATORS_API_KEY"] = FAKE_KEY
        try:
            self.assertEqual(PP.key("scrapecreators"), FAKE_KEY)
        finally:
            os.environ.pop("SCRAPECREATORS_API_KEY")


class TestTrangThai(Workspace):
    def setUp(self):
        super().setUp()
        sys.path.insert(0, str(S / "kol"))
        import trang_thai
        self.TT = trang_thai
        self.TT.nap_san_pham(json.loads(self.read(f"san-pham/{SP}/san-pham.json")))
        self.nv = json.loads(self.read(f"kol/{NV}/nhan-vat.json"))
        self.kb = json.loads(self.read(f"{RUN}/kich-ban.json"))

    def test_states_come_from_the_product_file(self):
        self.assertEqual(self.TT.ORDER, ["khong", "dong", "mo_kho", "dang_rot", "cho", "chin"])
        self.assertIn("Miến Gà", self.TT.HOP_EN["dong"])
        self.assertEqual(self.TT.kiem_truoc(self.kb, self.nv), [])

    def test_story_never_goes_back(self):
        kb = json.loads(json.dumps(self.kb))
        kb["canh"][3]["trang_thai"]["hop"] = "dong"  # closed again after it was cooked
        loi = self.TT.kiem_truoc(kb, self.nv)
        self.assertTrue(any("quay lại trạng thái trước" in x for x in loi), loi)

    def test_night_room_must_be_night(self):
        kb = json.loads(json.dumps(self.kb))
        kb["canh"][1]["trang_thai"]["phong"] = "R4"  # a night picture with gio = ngay
        self.assertTrue(any("R4" in x for x in self.TT.kiem_truoc(kb, self.nv)))

    def test_character_parts(self):
        tay = {"trang_thai": {"goc": "tay", "phong": "R3"}}
        self.assertIn("Lan", self.TT.chu_the_en(tay, self.nv))
        self.assertEqual(self.TT.am_nen_en(tay, self.nv), "soft kitchen ambience")
        self.assertEqual(self.TT.am_nen_en({"trang_thai": {"phong": "R6"}}, self.nv), "soft quiet room ambience")

    def test_a_product_without_states_is_refused(self):
        with self.assertRaises(KeyError):
            self.TT.nap_san_pham({"ten": "x"})


class TestKolDryRun(Workspace):
    def test_prompt_writes_flow_prompts(self):
        py(S / "kol" / "kol.py", "prompt", RUN, ws=self.ws)
        md = self.read(f"{RUN}/flow-prompts.md")
        self.assertEqual(len(re.findall(r"^## Cảnh \d", md, re.M)), 4)
        self.assertIn("Use the young woman from the first reference image", md)
        self.assertIn("The square Miến Gà paper bowl is closed", md)  # product state from san-pham.json
        self.assertIn("printed label of the product reference", md)  # product sentence from san-pham.json
        self.assertIn("soft kitchen ambience", md)
        self.assertNotRegex(md, r"Huyền|[\/]studio[\/]")

    def test_lo_kiem_checks_and_writes_the_image_prompts(self):
        p = self.ws / RUN / "kich-ban.json"
        kb = json.loads(p.read_text(encoding="utf-8"))
        kb["canh"][3]["trang_thai"].update(goc="tay")  # a hands-only cooked scene: room, product sheet, cooked-state photo
        kb["canh"][3]["trang_thai"].pop("mat")
        p.write_text(json.dumps(kb, ensure_ascii=False), encoding="utf-8")
        r = py(S / "kol" / "lo.py", "kiem", LO, ws=self.ws)
        self.assertIn("thu-mien-ga: 4 cảnh · OK", r.stdout)
        kb = json.loads(self.read(f"{RUN}/kich-ban.json"))
        self.assertEqual([c["khung"] for c in kb["canh"]], [f"{RUN}/khung/khung-{i}.png" for i in range(1, 5)])
        anh = self.read(f"{RUN}/anh-prompts.md")
        blocks = re.findall(r"^## Khung (\d) -> (.+)$\nTham chiếu: (.*)$", anh, re.M)
        self.assertEqual([b[0] for b in blocks], ["1", "2", "3", "4"])
        refs = {int(b[0]): b[2] for b in blocks}
        self.assertIn("mat-360", refs[1])  # face seen: the face reference
        self.assertNotIn("san-pham-sheet", refs[1])  # no product in scene 1
        self.assertIn("san-pham-sheet.jpg", refs[2])  # the product sheet from san-pham.json
        self.assertIn("hop-da-pha.jpg", refs[4])  # the cooked-state reference (ref.theo_trang_thai.chin)
        self.assertNotIn("mat-360", refs[3])  # hands only
        self.assertTrue((self.ws / RUN / "flow-prompts.md").is_file())

    def test_lo_kiem_flags_a_script_problem(self):
        p = self.ws / RUN / "kich-ban.json"
        kb = json.loads(p.read_text(encoding="utf-8"))
        kb["canh"][2]["trang_thai"]["hop"] = "dong"  # scene 3 goes back to a closed bowl
        p.write_text(json.dumps(kb, ensure_ascii=False), encoding="utf-8")
        r = py(S / "kol" / "lo.py", "kiem", LO, ws=self.ws, check=False)
        self.assertEqual(r.returncode, 1)
        self.assertIn("lỗi", r.stdout)

    def test_lo_anh_dry_run_writes_the_job_only(self):
        r = py(S / "kol" / "lo.py", "anh", LO, "--dry-run", ws=self.ws)
        self.assertIn("dry run", r.stdout)
        job = self.read(f"kol/{NV}/lo/thu-anh.txt")
        self.assertIn("AI character Lan", job)
        self.assertIn(str(PLUGIN / "skills" / "flow-browser" / "SKILL.md"), job)
        self.assertIn(str(S / "kol" / "qa" / "soat_khung.py"), job)
        self.assertIn("the bowl and label match the product reference", job)  # kiem_en.anh_them
        self.assertFalse((self.ws / "kol" / NV / "lo" / "thu-anh.log").exists())  # no worker ran
        self.assertNotRegex(job, r"Huyền|[\/]studio[\/]|workflow/|memory note")

    def test_lo_clip_dry_run_and_the_worker_allows_its_gate(self):
        py(S / "kol" / "lo.py", "kiem", LO, ws=self.ws)
        r = py(S / "kol" / "lo.py", "clip", LO, "--dry-run", ws=self.ws, check=False)
        self.assertNotEqual(r.returncode, 0)  # start images missing: refuses before any job
        self.assertIn("start images missing", r.stderr + r.stdout)
        self.fake_start_images()
        py(S / "kol" / "lo.py", "clip", LO, "--dry-run", ws=self.ws)
        job = self.read(f"kol/{NV}/lo/thu-clip.txt")
        self.assertIn("Owner-approved Flow credit cap for this whole task: 120", job)
        self.assertIn("a peeled lid never closes again", job)  # kiem_en.clip
        # the flow worker's allow list must match the gate command the job tells it to run
        env = dict(os.environ, PHONG_HOME=str(self.ws), CLAUDE_PLUGIN_ROOT=str(PLUGIN), PYTHONDONTWRITEBYTECODE="1")
        out = subprocess.run([sys.executable, "-X", "utf8", "-c",
                              "import importlib.util,sys,json;s=importlib.util.spec_from_file_location('fw',sys.argv[1]);m=importlib.util.module_from_spec(s);"
                              "s.loader.exec_module(m);print(json.dumps({'tools':m.TOOLS,'fill':m.FILL,'tr':m.TRANSCRIPTS}))",
                              str(S / "flow-worker" / "flow-worker.py")], env=env, cwd=self.ws, capture_output=True, text=True, encoding="utf-8")
        fw = json.loads(out.stdout)
        gates = [t[len("Bash("):-len(":*)")] for t in fw["tools"] if "soat_" in t]
        self.assertEqual(len(gates), 2)
        self.assertTrue(any(g in job for g in gates), (gates, job[:400]))
        self.assertEqual(Path(fw["fill"]["{DOWNLOADS}"]), self.ws / "tai-ve")
        self.assertTrue(fw["tr"].endswith(re.sub(r"[^A-Za-z0-9]", "-", str(self.ws))))  # the worker's transcripts: this workspace

    def test_flow_job_template_has_only_conductor_placeholders(self):
        txt = (S / "flow-worker" / "mau-job.txt").read_text(encoding="utf-8")
        self.assertIn("{DOWNLOADS}", txt)
        self.assertIn("{FLOW_SKILL}", txt)
        self.assertNotIn("Users", txt)

    def test_fix_list_without_findings(self):
        py(S / "kol" / "qa" / "tong_hop_sua.py", RUN, ws=self.ws)
        sua = self.read(f"{RUN}/qa/sua.md")
        self.assertIn("## A · Sửa miễn phí", sua)
        self.assertIn("**Tổng credit nếu làm lại hết mục B:** 0", sua)


class TestOtherScriptsOffline(Workspace):
    def test_meta_ads_without_a_key_stops_before_any_request(self):
        r = py(S / "research" / "meta-ads-nhanh.py", "--slug", SP, "--terms", "miến gà", ws=self.ws, check=False)
        self.assertEqual(r.returncode, 3)
        self.assertIn("SCRAPECREATORS_API_KEY is not set", r.stdout + r.stderr)

    def test_phone_page_builds_from_an_empty_results_folder(self):
        cfg = json.loads(self.read(".phong/config.json"))
        cfg["phone_page_url"] = "https://claude.ai/artifact/example"
        (self.ws / ".phong" / "config.json").write_text(json.dumps(cfg), encoding="utf-8")
        r = py("-I", S / "phone" / "trang-dien-thoai.py", "--missing", ws=self.ws, check=False)
        self.assertEqual(r.returncode, 0, r.stderr[-800:])
        py("-I", S / "phone" / "trang-dien-thoai.py", ws=self.ws)
        self.assertTrue((self.ws / ".phong" / "trang-dien-thoai.html").is_file())

    def test_auto_qa_reads_the_workspace_layout(self):
        bash = shutil.which("bash")
        if not bash:
            self.skipTest("no bash")
        env = dict(os.environ, PHONG_HOME=str(self.ws), CLAUDE_PLUGIN_ROOT=str(PLUGIN), MSYS_NO_PATHCONV="1")
        r = subprocess.run([bash, str(S / "edit" / "qa-tu-dong.sh").replace("\\", "/"), "tiktok", "vi-du", str(self.ws / "qa-out").replace("\\", "/")],
                           cwd=self.ws, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        self.assertEqual(r.returncode, 1)  # nothing rendered yet: every file is missing
        self.assertIn("missing or empty: san-pham/vi-du/dung/tiktok/final/tiktok.mp4", r.stdout)
        self.assertIn("missing or empty: san-pham/vi-du/kich-ban/script.md", r.stdout)

    def test_content_counter_reads_the_workspace_voice_guide(self):
        (self.ws / "giong-doc.md").write_text("| Giọng | Tốc độ |\n|---|---|\n| Mẫu | time scripts at about 3.2/s |\n", encoding="utf-8")
        sc = self.ws / "script.md"
        sc.write_text("| Thời gian | Cảnh | Lời | Chữ |\n|---|---|---|---|\n| 0-3 s | 1 | Chủ nhật dậy muộn đói bụng | Chủ nhật |\n", encoding="utf-8")
        r = py(S / "content" / "kiem-tra-noi-dung.py", "script", sc, "--platform", "tiktok", ws=self.ws, check=False)
        self.assertIn("3.2", r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
