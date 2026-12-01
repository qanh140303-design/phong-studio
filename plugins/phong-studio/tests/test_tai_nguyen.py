"""Unit tests for scripts/tai_nguyen.py (mode review: inventory, tags, match, owner messages, reminders).

Tiny fixtures are generated in a temp workspace; the ffmpeg parts are skipped when ffmpeg/ffprobe are absent.

    python -X utf8 -m unittest discover -s plugins/phong-studio/tests -p "test_tai_nguyen.py" -v
"""
from __future__ import annotations

import io
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import tai_nguyen as tn  # noqa: E402

HAS_FF = bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))
SLUG = "mien-ga"


# ---------------------------------------------------------------- fixtures

def png_bytes(w: int, h: int) -> bytes:
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + b"\xff\x00\x00" * w for _ in range(h))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def jpeg_header(w: int, h: int, orientation: int = 1) -> bytes:
    """SOI + APP1 Exif (orientation) + SOF0 + EOI: enough for the size reader, not a decodable picture."""
    ifd = struct.pack("<H", 1) + struct.pack("<HHI", 0x0112, 3, 1) + struct.pack("<HH", orientation, 0) + struct.pack("<I", 0)
    tiff = b"II*\x00" + struct.pack("<I", 8) + ifd
    app1 = b"Exif\x00\x00" + tiff
    sof = b"\x08" + struct.pack(">HH", h, w) + b"\x03" + b"\x01\x11\x00\x02\x11\x01\x03\x11\x01"
    return (b"\xff\xd8" + b"\xff\xe1" + struct.pack(">H", len(app1) + 2) + app1
            + b"\xff\xc0" + struct.pack(">H", len(sof) + 2) + sof + b"\xff\xd9")


def webp_vp8x(w: int, h: int) -> bytes:
    body = b"VP8X" + struct.pack("<I", 10) + b"\x00\x00\x00\x00" + (w - 1).to_bytes(3, "little") + (h - 1).to_bytes(3, "little")
    return b"RIFF" + struct.pack("<I", 4 + len(body)) + b"WEBP" + body


def ff_video(path: Path, w: int, h: int, dur: float, audio: bool = True) -> None:
    args = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=red:s={w}x{h}:d={dur}:r=30"]
    if audio:
        args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-shortest", "-c:a", "aac"]
    args += ["-c:v", "libx264", "-pix_fmt", "yuv420p", str(path)]
    subprocess.run(args, check=True, capture_output=True, timeout=60)


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="phong-tn-")
        self.home = self._tmp.name
        self._env = {k: os.environ.get(k) for k in ("PHONG_HOME", "PHONG_NOW", "TAI_NGUYEN_KHONG_FFMPEG")}
        os.environ.pop("PHONG_HOME", None)
        os.environ.pop("PHONG_NOW", None)
        os.environ.pop("TAI_NGUYEN_KHONG_FFMPEG", None)
        (Path(self.home) / ".phong").mkdir()
        self.tn = Path(self.home) / "san-pham" / SLUG / "tai-nguyen"
        self.tn.mkdir(parents=True)

    def tearDown(self):
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        self._tmp.cleanup()

    def put(self, rel: str, data: bytes) -> Path:
        p = self.tn / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        return p

    def shots(self, shots, name="shot-list.json") -> Path:
        p = Path(self.home) / "san-pham" / SLUG / "kich-ban" / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"slug": SLUG, "nganh": "do-an", "canh": shots}, ensure_ascii=False), encoding="utf-8")
        return p

    def cli(self, *args) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = tn.main(["--home", self.home, *args])
        return code, out.getvalue(), err.getvalue()

    def no_ff(self):
        os.environ["TAI_NGUYEN_KHONG_FFMPEG"] = "1"

    def set_cfg(self, **cfg):
        (Path(self.home) / ".phong" / "config.json").write_text(json.dumps(cfg), encoding="utf-8")


# ---------------------------------------------------------------- inventory

class TestInventory(Base):
    def test_photo_sizes_from_headers(self):
        self.no_ff()
        self.assertEqual(tn.photo_size(self.put("a.png", png_bytes(3, 5))), (3, 5))
        self.assertEqual(tn.photo_size(self.put("b.jpg", jpeg_header(40, 30))), (40, 30))
        self.assertEqual(tn.photo_size(self.put("c.jpg", jpeg_header(40, 30, orientation=6))), (30, 40))
        self.assertEqual(tn.photo_size(self.put("d.webp", webp_vp8x(1080, 1920))), (1080, 1920))

    def test_kiem_without_ffmpeg_sources_and_skips(self):
        self.no_ff()
        self.put("mo-hop.mp4", b"not really a video")
        self.put("anh-san/01.png", png_bytes(1200, 1600))
        self.put("_ai/S04-flow-v1.mp4", b"x")
        self.put("_ai/S05-higgsfield-v2.mp4", b"x")
        self.put("_contact/old.jpg", jpeg_header(10, 10))
        self.put("_bo/skip.mp4", b"x")
        self.put("ghi-chu.txt", b"text")
        res = tn.kiem(SLUG, self.home, nganh="food", ten="Miến gà")
        st = res["state"]
        by = {e["file"]: e for e in st["tep"]}
        self.assertEqual(set(by), {"mo-hop.mp4", "anh-san/01.png", "_ai/S04-flow-v1.mp4", "_ai/S05-higgsfield-v2.mp4"})
        self.assertEqual(by["anh-san/01.png"]["nguon"], "san")
        self.assertEqual(by["_ai/S04-flow-v1.mp4"]["nguon"], "flow")
        self.assertEqual(by["_ai/S05-higgsfield-v2.mp4"]["nguon"], "higgsfield")
        self.assertEqual(by["mo-hop.mp4"]["nguon"], "owner")
        self.assertTrue(by["mo-hop.mp4"]["chua_do"])
        self.assertIn("chưa đo được (máy không có ffprobe)", by["mo-hop.mp4"]["canh_bao"])
        self.assertEqual(by["anh-san/01.png"]["huong"], "doc")
        self.assertEqual(st["nganh"], "do-an")
        self.assertTrue((Path(self.home) / "san-pham" / SLUG / "tai-nguyen.json").exists())
        sheets = tn.contact(SLUG, None, self.home)
        self.assertTrue(all(s["contact"] is None and "ffmpeg" in s["ly_do"] for s in sheets))

    def test_kiem_keeps_tags_and_new_files_count_as_answer(self):
        self.no_ff()
        self.put("bao-bi.png", png_bytes(1080, 1920))
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "bao-bi.png", ["bao-bi"], self.home)
        tn.yeu_cau(SLUG, self.home, kieu="checklist", ghi=True)
        self.assertIsNone(tn.load(SLUG, self.home)["hoi"]["tra_loi"])
        self.put("mo-hop.png", png_bytes(1080, 1920))
        res = tn.kiem(SLUG, self.home)
        self.assertEqual(res["moi"], ["mo-hop.png"])
        by = {e["file"]: e for e in res["state"]["tep"]}
        self.assertEqual(by["bao-bi.png"]["canh"][0]["loai"], ["bao-bi"])
        self.assertIsNotNone(res["state"]["hoi"]["tra_loi"])
        (self.tn / "bao-bi.png").unlink()
        self.assertEqual(tn.kiem(SLUG, self.home)["mat"], ["bao-bi.png"])

    def test_empty_folder_is_created(self):
        shutil.rmtree(self.tn)
        code, out, _ = self.cli("kiem", SLUG)
        self.assertEqual(code, 0)
        self.assertTrue(self.tn.is_dir())
        self.assertIn("Thư mục trống", out)


# ---------------------------------------------------------------- tags

class TestTag(Base):
    def setUp(self):
        super().setUp()
        self.no_ff()
        self.put("dai.mp4", b"v")
        self.put("anh.png", png_bytes(1080, 1920))
        tn.kiem(SLUG, self.home)

    def test_segments_replace_and_clear(self):
        tn.tag(SLUG, "dai.mp4", ["mo-hop"], self.home, doan="0-8", tot=3)
        tn.tag(SLUG, "dai.mp4", ["dang-dung", "dang-dung"], self.home, doan="8-15")
        e = tn.tag(SLUG, "dai.mp4", ["can-chat-lieu"], self.home, doan="0-8")
        self.assertEqual([(c["tu"], c["den"], c["loai"]) for c in e["canh"]],
                         [(0.0, 8.0, ["can-chat-lieu"]), (8.0, 15.0, ["dang-dung"])])
        e = tn.tag(SLUG, "dai.mp4", [], self.home, doan="8-15", xoa=True)
        self.assertEqual(len(e["canh"]), 1)
        e = tn.tag(SLUG, "dai.mp4", [], self.home, xoa=True)
        self.assertEqual(e["canh"], [])

    def test_them_adds_types_to_a_segment(self):
        tn.tag(SLUG, "anh.png", ["bao-bi"], self.home, tot=3)
        e = tn.tag(SLUG, "anh.png", ["hook"], self.home, them=True)
        self.assertEqual((e["canh"][0]["loai"], e["canh"][0]["tot"]), (["bao-bi", "hook"], 3))
        e = tn.tag(SLUG, "anh.png", ["mo-hop"], self.home)
        self.assertEqual(e["canh"][0]["loai"], ["mo-hop"])

    def test_photo_ignores_segment_and_whole_video_tag(self):
        e = tn.tag(SLUG, "anh.png", ["bao-bi"], self.home, doan="2-4")
        self.assertEqual((e["canh"][0]["tu"], e["canh"][0]["den"]), (None, None))
        e = tn.tag(SLUG, "dai.mp4", ["hook"], self.home)
        self.assertEqual((e["canh"][0]["tu"], e["canh"][0]["den"]), (0.0, None))

    def test_validation_errors(self):
        with self.assertRaises(tn.Loi):
            tn.tag(SLUG, "dai.mp4", ["unboxing"], self.home)
        with self.assertRaises(tn.Loi):
            tn.tag(SLUG, "dai.mp4", ["hook"], self.home, doan="8-3")
        with self.assertRaises(tn.Loi):
            tn.tag(SLUG, "dai.mp4", ["hook"], self.home, loi="ugly")
        with self.assertRaises(tn.Loi):
            tn.tag(SLUG, "khong-co.mp4", ["hook"], self.home)
        with self.assertRaises(tn.Loi):
            tn.tag(SLUG, "dai.mp4", ["hook"], self.home, nguon="pinterest")
        code, _, err = self.cli("tag", SLUG, "dai.mp4", "unboxing")
        self.assertEqual(code, 2)
        self.assertIn("Loại cảnh không có", err)

    def test_tag_adds_a_file_dropped_after_kiem(self):
        self.put("_ai/S03-higgsfield-v1.mp4", b"v")
        e = tn.tag(SLUG, "_ai/S03-higgsfield-v1.mp4", ["can-chat-lieu"], self.home)
        self.assertEqual(e["nguon"], "higgsfield")
        self.assertEqual(len(tn.load(SLUG, self.home)["tep"]), 3)


# ---------------------------------------------------------------- match

FULL = [
    {"id": "S01", "loai": "hook", "giay": 2.5, "mo_ta": "Tô miến bốc khói"},
    {"id": "S02", "loai": "mo-hop", "giay": 3, "mo_ta": "Xé gói"},
    {"id": "S03", "loai": "can-chat-lieu", "giay": 3, "mo_ta": "Cận sợi"},
    {"id": "S04", "loai": "dang-dung", "giay": 4, "mo_ta": "Đổ nước sôi"},
    {"id": "S05", "loai": "ket-qua-that", "giay": 4, "mo_ta": "Gắp sợi"},
    {"id": "S06", "loai": "bao-bi", "giay": 2, "mo_ta": "Mặt sau"},
    {"id": "S07", "loai": "gia-cta", "giay": 3, "mo_ta": "Giá"},
    {"id": "S08", "loai": "b-roll", "giay": 8, "mo_ta": "Bếp"},
]


class TestMatch(Base):
    def setUp(self):
        super().setUp()
        self.no_ff()

    def _inv(self):
        self.put("mo-hop.mp4", b"v")
        self.put("anh-san/hop.png", png_bytes(1080, 1920))
        self.put("bao-bi.png", png_bytes(1080, 1920))
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "anh-san/hop.png", ["mo-hop", "hook"], self.home)
        tn.tag(SLUG, "mo-hop.mp4", ["mo-hop"], self.home, doan="0-4")
        tn.tag(SLUG, "bao-bi.png", ["bao-bi"], self.home)

    def test_owner_video_first_gaps_and_estimates(self):
        self._inv()
        self.shots(FULL)
        res = tn.khop(SLUG, None, self.home)
        by = {r["id"]: r for r in res["canh"]}
        self.assertEqual((by["S02"]["file"], by["S02"]["nguon"]), ("mo-hop.mp4", "owner"))
        self.assertEqual(by["S01"]["file"], "anh-san/hop.png")
        self.assertIn("ảnh tĩnh: dựng chuyển động Ken Burns", by["S01"]["canh_bao"])
        self.assertEqual(by["S06"]["trang_thai"], "khop")
        self.assertEqual(by["S07"]["trang_thai"], "dung-trong-edit")
        self.assertEqual(res["thieu"], ["S03", "S04", "S05"])
        self.assertEqual(res["tuy_chon_thieu"], ["S08"])
        self.assertEqual(res["chi_quay_that"], ["S05"])
        u = by["S04"]["uoc_tinh"]
        self.assertEqual((u["flow"]["du_kien"], u["flow"]["tran"]), (24.0, 48.0))
        self.assertEqual((u["higgsfield"]["du_kien"], u["higgsfield"]["tran"]), (10.0, 20.0))
        self.assertAlmostEqual(u["higgsfield"]["usd"], 0.625)
        self.assertEqual(by["S08"]["uoc_tinh"]["higgsfield"]["du_kien"], 18.5)  # an 8 s shot needs a 10 s clip
        self.assertEqual(by["S04"]["de_xuat"], "flow")
        self.assertEqual(by["S03"]["de_xuat"], "higgsfield")
        self.assertNotIn("uoc_tinh", by["S05"])
        self.assertEqual(by["S05"]["cach_bu"], ["quay-them", "bo"])
        self.assertIn("anh-dong", by["S03"]["cach_bu"])
        t = res["uoc_tinh_tong"]
        self.assertEqual((t["flow"]["canh"], t["flow"]["du_kien"], t["flow"]["tran"]), (2, 48.0, 96.0))
        self.assertEqual((t["higgsfield"]["du_kien"], t["higgsfield"]["tran"]), (20.0, 40.0))
        self.assertEqual(res["giay_cua_ban"], 5.0)  # S02 (video, owner) + S06 (photo, owner)
        self.assertIn("canh_bao", res)  # under half of the runtime is the owner's own footage
        self.assertEqual(tn.load(SLUG, self.home)["khop"]["thieu"], ["S03", "S04", "S05"])

    def test_ai_never_counts_as_a_real_result(self):
        self.put("_ai/S05-flow-v1.mp4", b"v")
        self.put("_ai/S04-flow-v1.mp4", b"v")
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "_ai/S05-flow-v1.mp4", ["ket-qua-that"], self.home)
        tn.tag(SLUG, "_ai/S04-flow-v1.mp4", ["dang-dung"], self.home)
        shots = [dict(FULL[3]), dict(FULL[4], cho_phep_ai=True), dict(FULL[5], cho_phep_ai=True)]
        self.shots(shots)
        res = tn.khop(SLUG, None, self.home)
        by = {r["id"]: r for r in res["canh"]}
        self.assertEqual(by["S05"]["trang_thai"], "thieu")
        self.assertEqual(by["S04"]["trang_thai"], "khop")
        self.assertEqual(res["canh_ai"], ["S04"])
        joined = " ".join(res["vi_pham"])
        self.assertIn("không được dùng làm kết quả thật", joined)
        self.assertIn("S06: 'bao-bi' không bao giờ được dựng bằng AI", joined)
        with self.assertRaises(tn.Loi):
            tn.chon(SLUG, "flow", self.home, canh="S05")

    def test_ai_shot_forbidden_by_the_script(self):
        self.put("_ai/S04-flow-v1.mp4", b"v")
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "_ai/S04-flow-v1.mp4", ["dang-dung"], self.home)
        self.shots([dict(FULL[3], cho_phep_ai=False)])
        res = tn.khop(SLUG, None, self.home)
        self.assertEqual(res["thieu"], ["S04"])
        self.assertNotIn("uoc_tinh", res["canh"][0])

    def test_faces_and_other_brands_block_unless_croppable(self):
        self.put("a.png", png_bytes(1080, 1920))
        self.put("b.png", png_bytes(1080, 1920))
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "a.png", ["hook"], self.home, loi="co-mat")
        self.shots([FULL[0]])
        res = tn.khop(SLUG, None, self.home)
        self.assertEqual(res["thieu"], ["S01"])
        self.assertIn("lộ mặt", res["canh"][0]["canh_bao"][0])
        tn.tag(SLUG, "b.png", ["hook"], self.home, loi="hang-khac", cat_duoc=True)
        res = tn.khop(SLUG, None, self.home)
        self.assertEqual(res["canh"][0]["file"], "b.png")
        self.assertTrue(any("cần cắt khung hoặc che" in w for w in res["canh"][0]["canh_bao"]))

    def test_short_segment_reuse_and_pin(self):
        self.put("x.mp4", b"v")
        self.put("y.mp4", b"v")
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "x.mp4", ["dang-dung"], self.home, doan="0-2", tot=3)
        tn.tag(SLUG, "y.mp4", ["dang-dung"], self.home, doan="0-6", tot=1)
        self.shots([dict(FULL[3], id="S04"), dict(FULL[3], id="S05", chon="y.mp4")])
        by = {r["id"]: r for r in tn.khop(SLUG, None, self.home)["canh"]}
        self.assertEqual(by["S04"]["file"], "x.mp4")  # better rating first, even though short
        self.assertTrue(any("cần 4,0 s" in w for w in by["S04"]["canh_bao"]))
        self.assertEqual(by["S05"]["file"], "y.mp4")
        tn.tag(SLUG, "y.mp4", ["dang-dung"], self.home, doan="6-9")
        self.shots([dict(FULL[3], id="S04", chon="y.mp4@6-9")])
        r = tn.khop(SLUG, None, self.home)["canh"][0]
        self.assertEqual((r["file"], r["doan"]), ("y.mp4", [6.0, 9.0]))

    def test_bad_shot_lists(self):
        self.shots([{"id": "S01", "loai": "unboxing", "giay": 2}])
        with self.assertRaises(tn.Loi):
            tn.khop(SLUG, None, self.home)
        self.shots([{"id": "S01", "loai": "hook", "giay": 2}, {"id": "S01", "loai": "hook", "giay": 2}])
        with self.assertRaises(tn.Loi):
            tn.khop(SLUG, None, self.home)
        self.shots([{"id": "S01", "loai": "hook", "giay": 0}])
        with self.assertRaises(tn.Loi):
            tn.khop(SLUG, None, self.home)
        code, _, err = self.cli("khop", SLUG, "khong-co.json")
        self.assertEqual(code, 2)

    def test_credit_prices_from_config(self):
        self.set_cfg(gia_credit={"flow_clip": 20, "higgs_giay": 2.0, "lam_lai": 0})
        self.shots([FULL[3]])
        r = tn.khop(SLUG, None, self.home)["canh"][0]
        self.assertEqual((r["uoc_tinh"]["flow"]["du_kien"], r["uoc_tinh"]["flow"]["tran"]), (20.0, 20.0))
        self.assertEqual(r["uoc_tinh"]["higgsfield"]["du_kien"], 11.5)

    def test_khop_text_cli(self):
        self._inv()
        p = self.shots(FULL, "kb.json")
        code, out, _ = self.cli("khop", SLUG, str(p))
        self.assertEqual(code, 0)
        self.assertIn("Khớp 4/8 cảnh", out)
        self.assertIn("S05 Kết quả thật (4,0 s) THIẾU", out)


# ---------------------------------------------------------------- owner messages

class TestMessages(Base):
    def setUp(self):
        super().setUp()
        self.no_ff()

    def test_food_checklist_has_the_owner_items_tips_and_fields(self):
        tn.kiem(SLUG, self.home, nganh="do-an", ten="Miến gà")
        text = tn.yeu_cau(SLUG, self.home, kieu="checklist")
        for item in ("Mở gói", "Cận sợi", "Đang nấu", "Gắp ăn", "Bao bì mặt sau"):
            self.assertIn(item, text)
        for tip in ("9:16", "Ánh sáng ban ngày", "4–8 giây", "Tay chắc", "Không lộ mặt", "hãng khác"):
            self.assertIn(tip, text)
        for field in ("Ghi chú trải nghiệm thật", "voucher", "affiliate", f"san-pham/{SLUG}/tai-nguyen/"):
            self.assertIn(field, text)
        self.assertTrue(text.startswith("Để làm video review không lộ mặt cho Miến gà"))

    def test_every_category_has_all_required_shot_types(self):
        required = {k for k, v in tn.LOAI.items()}
        for key, n in tn.NGANH.items():
            self.assertEqual({m[0] for m in n["muc"]}, required, key)
        self.assertEqual(tn.nganh_of("Đồ ăn"), "do-an")
        self.assertEqual(tn.nganh_of("skincare"), "my-pham")
        with self.assertRaises(tn.Loi):
            tn.nganh_of("xe-hoi")
        self.assertIn("không quay mặt, giọng hay thông tin của bé", tn.yeu_cau(SLUG, self.home, "checklist", "me-be"))

    def test_checklist_ticks_real_tagged_items_only(self):
        self.put("_ai/S05-flow-v1.mp4", b"v")
        self.put("mo.png", png_bytes(1080, 1920))
        tn.kiem(SLUG, self.home, nganh="do-an")
        tn.tag(SLUG, "_ai/S05-flow-v1.mp4", ["ket-qua-that"], self.home)
        tn.tag(SLUG, "mo.png", ["mo-hop"], self.home)
        text = tn.yeu_cau(SLUG, self.home, kieu="checklist")
        self.assertIn("☑ 1. Mở gói", text)
        self.assertIn("☐ 4. Gắp ăn", text)

    def test_gap_message_is_cong_0_with_the_four_options(self):
        self.put("mo.mp4", b"v")
        tn.kiem(SLUG, self.home, nganh="do-an", ten="Miến gà")
        tn.tag(SLUG, "mo.mp4", ["mo-hop"], self.home)
        self.shots(FULL[1:6])
        tn.khop(SLUG, None, self.home)
        text = tn.yeu_cau(SLUG, self.home)
        self.assertTrue(text.startswith("Cổng 0 · Tài nguyên — Miến gà"))
        for opt in ("A. Tôi quay thêm", "B. Dựng bằng Flow", "C. Dựng bằng Higgsfield", "D. Làm với cái đang có"):
            self.assertIn(opt, text)
        self.assertIn("dự kiến 48 credit Flow, trần 96", text)
        self.assertIn("Quyền sử dụng hình ảnh này", text)
        self.assertIn("dự kiến 20 credit (≈1,25 US$), trần 40", text)
        self.assertIn("S05 · Kết quả thật", text)
        self.assertIn("Chỉ quay thật được", text)
        self.assertIn("Gắp đưa về phía máy", text)  # the category tip for the missing shot
        self.assertIn("không bao giờ làm bằng chứng kết quả", text)

    def test_no_gap_message_and_errors(self):
        with self.assertRaises(tn.Loi):
            tn.yeu_cau(SLUG, self.home, kieu="thieu")
        self.put("mo.mp4", b"v")
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "mo.mp4", ["mo-hop"], self.home)
        self.shots([FULL[1], FULL[6]])
        tn.khop(SLUG, None, self.home)
        text = tn.yeu_cau(SLUG, self.home, ghi=True)
        self.assertIn("Đủ cảnh để dựng, không cần bù", text)
        self.assertIsNone(tn.load(SLUG, self.home)["hoi"]["lan_cuoi"])  # nothing to wait for: no reminder clock


# ---------------------------------------------------------------- reminder and answers

class TestReminder(Base):
    def at(self, iso):
        os.environ["PHONG_NOW"] = iso

    def test_reminder_timing_quiet_hours_max_and_answer(self):
        self.no_ff()
        self.set_cfg(nhac_tai_nguyen_sau_gio=6, nhac_tai_nguyen_toi_da=2, gio_yen_lang="22-7")
        tn.kiem(SLUG, self.home, nganh="do-an", ten="Miến gà")
        self.at("2026-12-02T09:00:00+07:00")
        self.assertFalse(tn.nhac(SLUG, self.home)["nhac"])  # never asked
        tn.yeu_cau(SLUG, self.home, kieu="checklist", ghi=True)
        self.at("2026-12-02T14:00:00+07:00")
        self.assertFalse(tn.nhac(SLUG, self.home)["nhac"])
        self.at("2026-12-02T15:30:00+07:00")
        r = tn.nhac(SLUG, self.home, ghi=True)
        self.assertTrue(r["nhac"])
        self.assertLessEqual(len(r["tin"]), 200)
        self.assertIn("Miến gà", r["tin"])
        self.at("2026-12-02T23:00:00+07:00")
        r = tn.nhac(SLUG, self.home)
        self.assertFalse(r["nhac"])
        self.assertIn("yên lặng", r["ly_do"])
        self.at("2026-12-03T08:00:00+07:00")
        self.assertTrue(tn.nhac(SLUG, self.home, ghi=True)["nhac"])
        self.at("2026-12-03T20:00:00+07:00")
        r = tn.nhac(SLUG, self.home)
        self.assertFalse(r["nhac"])
        self.assertIn("tối đa 2", r["ly_do"])

    def test_answer_stops_the_reminder_and_cli_json(self):
        self.no_ff()
        self.put("mo.mp4", b"v")
        tn.kiem(SLUG, self.home, ten="Miến gà")
        tn.tag(SLUG, "mo.mp4", ["mo-hop"], self.home)
        self.shots([FULL[1], FULL[3], FULL[4]])
        tn.khop(SLUG, None, self.home)
        self.set_cfg(gio_yen_lang="")  # no quiet hours: 21:30 is fine
        self.at("2026-12-02T09:00:00+07:00")
        tn.yeu_cau(SLUG, self.home, ghi=True)
        self.at("2026-12-02T21:30:00+07:00")
        code, out, _ = self.cli("nhac", SLUG, "--json")
        self.assertEqual(code, 0)
        r = json.loads(out)
        self.assertTrue(r["nhac"])
        self.assertIn("Cổng 0 · Tài nguyên (thiếu 2 cảnh)", r["tin"])
        res = tn.chon(SLUG, "flow", self.home, canh="S04")
        self.assertEqual(res["chon"], {"S04": "flow"})
        self.assertFalse(tn.nhac(SLUG, self.home)["nhac"])
        st = tn.load(SLUG, self.home)
        self.assertEqual(st["chon"]["S04"]["phuong_an"], "flow")
        with self.assertRaises(tn.Loi):
            tn.chon(SLUG, "midjourney", self.home)
        with self.assertRaises(tn.Loi):
            tn.chon(SLUG, "quay-them", self.home, canh="S99")


# ---------------------------------------------------------------- with ffmpeg

@unittest.skipUnless(HAS_FF, "ffmpeg/ffprobe not on PATH")
class TestWithFfmpeg(Base):
    def test_probe_orientation_duration_audio_and_contact_sheet(self):
        ff_video(self.tn / "mo hộp.mp4", 108, 192, 2.0)
        ff_video(self.tn / "ngang.mp4", 192, 108, 1.0, audio=False)
        res = tn.kiem(SLUG, self.home)
        by = {e["file"]: e for e in res["state"]["tep"]}
        v = by["mo hộp.mp4"]
        self.assertEqual((v["rong"], v["cao"], v["huong"]), (108, 192, "doc"))
        self.assertAlmostEqual(v["thoi_luong"], 2.0, delta=0.15)
        self.assertTrue(v["am_thanh"])
        self.assertEqual(by["ngang.mp4"]["huong"], "ngang")
        self.assertFalse(by["ngang.mp4"]["am_thanh"])
        self.assertTrue(any("quay ngang" in w for w in by["ngang.mp4"]["canh_bao"]))
        self.assertTrue(any("dưới 3 giây" in w for w in v["canh_bao"]))
        sheets = tn.contact(SLUG, ["mo hộp.mp4"], self.home)
        self.assertEqual(len(sheets), 1)
        self.assertIsNotNone(sheets[0]["contact"])
        self.assertTrue((Path(self.home) / "san-pham" / SLUG / sheets[0]["contact"]).stat().st_size > 0)
        self.assertEqual(len(sheets[0]["thoi_diem"]), 12)
        self.assertEqual(tn.load(SLUG, self.home)["tep"][0]["contact"], sheets[0]["contact"])

    def test_segment_length_uses_probed_duration(self):
        ff_video(self.tn / "x.mp4", 108, 192, 2.0, audio=False)
        tn.kiem(SLUG, self.home)
        tn.tag(SLUG, "x.mp4", ["dang-dung"], self.home)
        self.shots([FULL[3]])
        r = tn.khop(SLUG, None, self.home)["canh"][0]
        self.assertEqual(r["trang_thai"], "khop")
        self.assertTrue(any("cần 4,0 s" in w for w in r["canh_bao"]))


class TestHygiene(unittest.TestCase):
    def test_no_user_folder_or_keys_in_the_script(self):
        src = (SCRIPTS / "tai_nguyen.py").read_text(encoding="utf-8")
        self.assertNotRegex(src, r"(?i)[a-z]:\\\\users\\\\|/c/users/")
        self.assertNotRegex(src, r"(?i)(api[_-]?key|secret)\s*=")


if __name__ == "__main__":
    unittest.main()
