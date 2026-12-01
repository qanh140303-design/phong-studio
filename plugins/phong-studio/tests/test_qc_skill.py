"""Smoke tests for the tools vendored on 02/12/2026: qc-skill (import, CLI, the house rules parse),
qc_kiem.py's caption conversion, and the Scribe default in kol.py. No ffmpeg, no network.

    python -X utf8 -m unittest discover -s plugins/phong-studio/tests -p "test_qc_skill.py" -v
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the plugin from these tests
PLUGIN = Path(__file__).resolve().parent.parent
QC_SRC = PLUGIN / "skills" / "qc-skill" / "src"
PLATFORMS = ("tiktok", "facebook", "instagram", "threads", "youtube-shorts")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class VendoredQcSkill(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(QC_SRC))
        cls.qk = load("qc_kiem", PLUGIN / "scripts" / "edit" / "qc_kiem.py")

    def test_imports_the_vendored_copy(self):
        import qc_skill
        self.assertEqual(Path(qc_skill.__file__).resolve().parent, (QC_SRC / "qc_skill").resolve())
        self.assertEqual(qc_skill.VERSION, "1.4.5")  # read from the vendored pyproject.toml
        for f in ("SKILL.md", "LICENSE", "pyproject.toml", "docs/checks.md"):
            self.assertTrue((PLUGIN / "skills" / "qc-skill" / f).is_file(), f)

    def test_cli_runs_as_a_module(self):
        env = dict(os.environ, PYTHONPATH=str(QC_SRC), PYTHONDONTWRITEBYTECODE="1")
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([sys.executable, "-m", "qc_skill.cli", "contract", "--json"], cwd=tmp, env=env,
                               capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        doc = json.loads(r.stdout)
        self.assertEqual((doc["skill_id"], doc["version"]), ("qc", "1.4.5"))

    def test_house_rules_are_valid_qc_requests(self):
        from qc_skill.schemas import parse_request
        raw = json.loads((PLUGIN / "skills" / "kiem-duyet" / "references" / "qc-rules.json").read_text(encoding="utf-8"))
        for plat in PLATFORMS:
            for kol in (False, True):
                r = self.qk.merge(raw["chung"], raw["nen_tang"][plat])
                if kol:
                    r = self.qk.merge(r, raw["kol"].get(plat, {}))
                r = self.qk.strip_notes(r)
                areas, params = r.pop("vung_chu"), r.pop("tham_so")
                self.assertEqual(set(areas), {"hook", "cta", "caption", "term"}, plat)
                sub = dict(r["subtitle"], transcript="stt.json")
                req = {"operation": "check", "kind": "delivery", "input": "final.mp4", "subtitle": "c.srt", "parameters": params,
                       "rules": {"delivery": {"video": dict(r["video"], text_regions=[{"t": 1.0, "box": [70, 1240, 780, 180], "role": "caption"}]),
                                              "audio": r["audio"], "subtitle": sub}}}
                parse_request(req)  # raises on an unknown field or a bad value
        self.assertEqual(self.qk.merge(raw["chung"], raw["kol"]["tiktok"])["subtitle"]["max_total_chars"], 38)

    def test_text_area_check(self):
        tiktok = json.loads((PLUGIN / "skills" / "kiem-duyet" / "references" / "qc-rules.json").read_text(encoding="utf-8"))["nen_tang"]["tiktok"]["vung_chu"]
        ok = lambda role, box: any(self.qk.inside(box, rect) for rect in tiktok[role])
        self.assertTrue(ok("caption", [70, 1240, 860, 180]))   # captions may use the whole box
        self.assertFalse(ok("cta", [70, 1240, 860, 180]))      # a CTA there crosses the action rail
        self.assertTrue(ok("cta", [70, 1000, 700, 200]))       # left of x 780, above y 1260

    def test_captions_html_to_srt(self):
        with tempfile.TemporaryDirectory() as tmp:
            h, s = Path(tmp, "captions.html"), Path(tmp, "c.srt")
            h.write_text('<div class="cap clip" id="cap-1" data-start="0.00" data-duration="1.49"><b>9 giờ tối</b>, cả phòng</div>\n'
                         '<div class="cap clip" id="cap-2" data-start="1.49" data-duration="1.58">mà em &amp; chưa xong</div>', encoding="utf-8")
            self.assertEqual(self.qk.html_to_srt(h, s), 2)
            self.assertEqual(s.read_text(encoding="utf-8"),
                             "1\n00:00:00,000 --> 00:00:01,490\n9 giờ tối, cả phòng\n\n2\n00:00:01,490 --> 00:00:03,070\nmà em & chưa xong\n\n")


class ScribeDefault(unittest.TestCase):
    def test_v1_unchanged_and_override(self):
        sys.path[:0] = [str(PLUGIN / "scripts" / "kol"), str(PLUGIN / "scripts" / "common")]
        try:
            kol = load("kol_for_test", PLUGIN / "scripts" / "kol" / "kol.py")
        except ImportError as e:  # numpy missing on this machine
            self.skipTest(str(e))
        seen = []
        kol.key = lambda: "fake-key-for-tests-0000"
        kol.subprocess = type("S", (), {"run": staticmethod(lambda cmd, check=True: seen.append(cmd))})
        kol.J = lambda f: {"words": []}
        old = os.environ.pop("PHONG_SCRIBE_MODEL", None)
        try:
            kol.stt("a.wav", "o.json", ["Miến Gà"])
            os.environ["PHONG_SCRIBE_MODEL"] = "scribe_v3"
            kol.stt("a.wav", "o.json", ["Miến Gà"])
        finally:
            os.environ.pop("PHONG_SCRIBE_MODEL", None)
            if old is not None:
                os.environ["PHONG_SCRIBE_MODEL"] = old
        v1, v3 = seen
        self.assertIn("model_id=scribe_v1", v1)
        self.assertFalse(any("keyterms" in x or "numbers_format" in x for x in v1))
        self.assertIn("model_id=scribe_v3", v3)
        self.assertIn("numbers_format=words", v3)
        self.assertIn("keyterms=Miến Gà", v3)
        self.assertEqual(v3[v3.index("keyterms=Miến Gà") - 1], "--form-string")


if __name__ == "__main__":
    unittest.main()
