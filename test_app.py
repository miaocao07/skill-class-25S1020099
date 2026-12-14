import unittest
from contextlib import redirect_stdout
from io import StringIO

import app


class TestDangKy(unittest.TestCase):
    def setUp(self):
        # Dat lai du lieu truoc moi bai test
        app.lop = [
            {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
            {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
            {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []}
        ]
        app.HOC_PHI = 100000

    def test_dang_ky_thanh_cong(self):
        self.assertTrue(app.dang_ky("L01", "SV001"))
        self.assertIn("SV001", app.lop[0]["ds_sv"])

    def test_dang_ky_lop_khong_ton_tai(self):
        self.assertFalse(app.dang_ky("L99", "SV001"))

    def test_dang_ky_trung_sinh_vien(self):
        app.lop[0]["ds_sv"] = ["SV001"]
        self.assertFalse(app.dang_ky("L01", "SV001"))

    def test_dang_ky_lop_da_day(self):
        app.lop[0]["ds_sv"] = ["SV001", "SV002"]
        self.assertFalse(app.dang_ky("L01", "SV003"))


class TestXemLop(unittest.TestCase):
    def setUp(self):
        app.lop = [
            {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": ["SV001", "SV002"]},
            {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": ["SV003"]},
            {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []}
        ]
        app.HOC_PHI = 100000

    def test_tinh_tong_hoc_phi(self):
        output = StringIO()
        with redirect_stdout(output):
            tong = app.xem_lop()
        self.assertEqual(tong, 300000)

    def test_in_thong_tin_cac_lop(self):
        output = StringIO()
        with redirect_stdout(output):
            app.xem_lop()
        noi_dung = output.getvalue()
        self.assertIn("L01", noi_dung)
        self.assertIn("Kỹ năng thuyết trình", noi_dung)
        self.assertIn("Số sinh viên đã đăng ký:", noi_dung)
        self.assertIn("Sĩ số:", noi_dung)


class TestChuyenLop(unittest.TestCase):
    def setUp(self):
        app.lop = [
            {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": ["SV001"]},
            {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": ["SV002"]},
            {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []}
        ]

    def test_chuyen_lop_thanh_cong(self):
        self.assertTrue(app.chuyen_lop("SV001", "L01", "L02"))
        self.assertNotIn("SV001", app.lop[0]["ds_sv"])
        self.assertIn("SV001", app.lop[1]["ds_sv"])

    def test_lop_cu_khong_ton_tai(self):
        truoc_do = [l["ds_sv"][:] for l in app.lop]
        self.assertFalse(app.chuyen_lop("SV001", "L99", "L02"))
        self.assertEqual([l["ds_sv"] for l in app.lop], truoc_do)

    def test_lop_moi_khong_ton_tai(self):
        truoc_do = [l["ds_sv"][:] for l in app.lop]
        self.assertFalse(app.chuyen_lop("SV001", "L01", "L99"))
        self.assertEqual([l["ds_sv"] for l in app.lop], truoc_do)

    def test_sinh_vien_khong_co_trong_lop_cu(self):
        truoc_do = [l["ds_sv"][:] for l in app.lop]
        self.assertFalse(app.chuyen_lop("SV999", "L01", "L02"))
        self.assertEqual([l["ds_sv"] for l in app.lop], truoc_do)

    def test_lop_moi_da_day(self):
        app.lop[1]["si_so"] = 1
        truoc_do = [l["ds_sv"][:] for l in app.lop]
        self.assertFalse(app.chuyen_lop("SV001", "L01", "L02"))
        self.assertEqual([l["ds_sv"] for l in app.lop], truoc_do)

    def test_sinh_vien_da_co_trong_lop_moi(self):
        app.lop[1]["ds_sv"].append("SV001")
        truoc_do = [l["ds_sv"][:] for l in app.lop]
        self.assertFalse(app.chuyen_lop("SV001", "L01", "L02"))
        self.assertEqual([l["ds_sv"] for l in app.lop], truoc_do)


if __name__ == "__main__":
    unittest.main(verbosity=2)
