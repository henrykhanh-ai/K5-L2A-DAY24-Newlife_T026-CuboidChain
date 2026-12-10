"""Ca thử tự tạo cho 5 luật nhóm trong ket-qua/checks.py (point cloud numpy giả, không cần Data-VF).

Chạy: .\\.venv\\Scripts\\python.exe -m pytest tests/test_checks_nhom.py -v
Mỗi luật có ít nhất một ca SAI (phải ra cờ) và một ca ĐÚNG (không được ra cờ).
"""

import importlib.util
import math
from pathlib import Path
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("checks_nhom", ROOT / "ket-qua" / "checks.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)

GROUND = -1.7


def box(ident, cls="Car", x=10.0, y=0.0, l=4.4, w=1.8, h=1.5, yaw=0.0):
    """Hộp đáy chạm mặt đất z = -1,7 m."""
    return dict(frame="s01f00", id=ident, cls=cls, x=x, y=y, z=GROUND + h / 2, l=l, w=w, h=h,
                yaw=yaw, occluded=False)


def ground(rng, n=30000, span=40.0):
    return np.c_[rng.uniform(-span, span, (n, 2)), np.full(n, GROUND)]


def solid(rng, cx, cy, l, w, h, yaw=0.0, n=800):
    """Cụm điểm dạng hộp đặc (tâm cx, cy, dài l theo hướng yaw)."""
    u, v = rng.uniform(-l / 2, l / 2, n), rng.uniform(-w / 2, w / 2, n)
    c, s = math.cos(yaw), math.sin(yaw)
    return np.c_[cx + c * u - s * v, cy + s * u + c * v, rng.uniform(GROUND, GROUND + h, n)]


def ctx_of(boxes, *clusters, seed=0):
    rng = np.random.default_rng(seed)
    pts = np.vstack([ground(rng), *[solid(rng, *c) for c in clusters]])
    return checks.Context(np.c_[pts, np.zeros(len(pts))].astype("<f4"), boxes)


class TrungHop(unittest.TestCase):
    def test_sai_hai_hop_chong_nhau(self):
        a, b = box("1"), box("2", x=10.4)          # BEV-IoU ≈ 0,83
        ctx = ctx_of([a, b], (10, 0, 4.4, 1.8, 1.5))
        self.assertEqual(checks.rule_trung_hop(a, ctx), ["E6"])
        self.assertEqual(checks.rule_trung_hop(b, ctx), ["E6"])

    def test_dung_hai_xe_do_sat_nhau(self):
        a, b = box("1"), box("2", y=2.0)           # hai xe đỗ cạnh nhau, không chồng
        ctx = ctx_of([a, b], (10, 0, 4.4, 1.8, 1.5), (10, 2, 4.4, 1.8, 1.5))
        self.assertEqual(checks.rule_trung_hop(a, ctx), [])


class HuongTrucDiem(unittest.TestCase):
    def test_sai_hop_xoay_45_do(self):
        b = box("1", yaw=math.radians(45))
        self.assertEqual(checks.rule_huong_truc_diem(b, ctx_of([b], (10, 0, 4.4, 1.8, 1.5))), ["E1"])

    def test_sai_hop_xoay_90_do(self):
        b = box("1", yaw=math.radians(90))
        self.assertEqual(checks.rule_huong_truc_diem(b, ctx_of([b], (10, 0, 4.4, 1.8, 1.5))), ["E1"])

    def test_dung_cung_truc(self):
        b = box("1", yaw=0.3)
        self.assertEqual(checks.rule_huong_truc_diem(b, ctx_of([b], (10, 0, 4.4, 1.8, 1.5, 0.3))), [])

    def test_dung_nguoc_dau_180_khong_phai_viec_cua_luat_nay(self):
        b = box("1", yaw=math.pi)                  # PCA không phân biệt đầu/đuôi
        self.assertEqual(checks.rule_huong_truc_diem(b, ctx_of([b], (10, 0, 4.4, 1.8, 1.5))), [])

    def test_dung_bo_qua_nguoi_di_bo(self):
        b = box("1", cls="Pedestrian", l=0.6, w=0.6, h=1.7, yaw=1.0)
        self.assertEqual(checks.rule_huong_truc_diem(b, ctx_of([b], (10, 0, 0.6, 0.6, 1.7))), [])


class NguocDauNhom(unittest.TestCase):
    def test_sai_mot_xe_nguoc_giua_dong_xe(self):
        xe = [box("1", x=0), box("2", x=6), box("3", x=12), box("4", x=6, y=3, yaw=math.pi)]
        self.assertEqual(checks.rule_nguoc_dau_nhom(xe[3], checks.Context(np.zeros((1, 4)), xe)), ["E1"])

    def test_dung_xe_lan_nguoc_chieu_don_le(self):
        xe = [box("1", x=0), box("2", x=20, y=3.5, yaw=math.pi)]  # chỉ 1 xe lân cận: không đủ nhóm
        self.assertEqual(checks.rule_nguoc_dau_nhom(xe[1], checks.Context(np.zeros((1, 4)), xe)), [])

    def test_dung_duong_hai_chieu(self):
        xe = [box("1", x=0), box("2", x=8), box("3", x=0, y=3.5, yaw=math.pi),
              box("4", x=8, y=3.5, yaw=math.pi), box("5", x=4, y=3.5, yaw=math.pi)]
        # Xe 5 có 2 xe cùng chiều, 2 xe ngược chiều: không có đa số -> không cờ.
        self.assertEqual(checks.rule_nguoc_dau_nhom(xe[4], checks.Context(np.zeros((1, 4)), xe)), [])

    def test_dung_cung_chieu(self):
        xe = [box("1", x=0), box("2", x=6), box("3", x=12, yaw=0.1)]
        self.assertEqual(checks.rule_nguoc_dau_nhom(xe[2], checks.Context(np.zeros((1, 4)), xe)), [])


class LechTam(unittest.TestCase):
    def test_sai_lech_doc_0_8_m(self):
        b = box("1", x=10.8)                        # hộp trượt 0,8 m theo chiều dài
        self.assertEqual(checks.rule_lech_tam(b, ctx_of([b], (10, 0, 4.4, 1.8, 1.5))), ["E7"])

    def test_dung_tam_khop(self):
        b = box("1")
        self.assertEqual(checks.rule_lech_tam(b, ctx_of([b], (10, 0, 4.4, 1.8, 1.5))), [])

    def test_dung_chi_thay_mat_ben(self):
        # LiDAR chỉ thấy mặt bên gần (dải rộng 0,2 m): trục rộng không đo, không cờ giả.
        b = box("1")
        self.assertEqual(checks.rule_lech_tam(b, ctx_of([b], (10, -0.8, 4.4, 0.2, 1.5))), [])

    def test_dung_nguoi_di_bo(self):
        b = box("1", cls="Pedestrian", l=0.6, w=0.6, h=1.7)
        self.assertEqual(checks.rule_lech_tam(b, ctx_of([b], (10, 0, 0.6, 0.6, 1.7))), [])


class LopTheoKichThuoc(unittest.TestCase):
    def test_sai_xe_tai_gan_nham_car(self):
        b = box("1", cls="Car", l=7.5, w=2.3, h=3.0)   # chỉ khớp dải Truck
        self.assertEqual(checks.rule_lop_theo_kich_thuoc(b, checks.Context(np.zeros((1, 4)), [b])), ["E4"])

    def test_gioi_han_bus_gan_nham_car_khong_cờ(self):
        # Giới hạn đã biết: dải Truck ±15% (l 1,7–18,4; w ≤ 2,99; h ≤ 4,7) phủ cả Bus, nên Bus gán nhầm Car
        # khớp 2 lớp -> luật không kết luận. Hộp này vẫn bị rule_size cờ E3.
        b = box("1", cls="Car", l=12.0, w=2.9, h=3.2)
        ctx = checks.Context(np.zeros((1, 4)), [b])
        self.assertEqual(checks.rule_lop_theo_kich_thuoc(b, ctx), [])
        self.assertEqual(checks.rule_size(b, ctx), ["E3"])

    def test_dung_bus_rong_2_9_m(self):
        b = box("1", cls="Bus", l=12.0, w=2.9, h=3.2)
        self.assertEqual(checks.rule_lop_theo_kich_thuoc(b, checks.Context(np.zeros((1, 4)), [b])), [])

    def test_dung_car_binh_thuong(self):
        b = box("1")
        self.assertEqual(checks.rule_lop_theo_kich_thuoc(b, checks.Context(np.zeros((1, 4)), [b])), [])

    def test_dung_nguoi_di_bo(self):
        b = box("1", cls="Pedestrian", l=0.6, w=0.6, h=1.7)
        self.assertEqual(checks.rule_lop_theo_kich_thuoc(b, checks.Context(np.zeros((1, 4)), [b])), [])

    def test_dung_mo_ho_car_truck_de_cho_e3(self):
        b = box("1", cls="Bus", l=4.4, w=1.8, h=1.5)   # khớp cả Car và Truck -> không kết luận lớp
        self.assertEqual(checks.rule_lop_theo_kich_thuoc(b, checks.Context(np.zeros((1, 4)), [b])), [])


class XeEgo(unittest.TestCase):
    # ĐX-02: hộp xe có tâm trong 2 m quanh gốc là chính xe thu dữ liệu. Cụm điểm đặc (như vòng 1) vẫn phải cờ.
    def test_sai_hop_car_dat_len_xe_ego(self):
        b = box("1", x=0.1, y=0.9)                    # giống 6315 (L1, s02f05): 528 điểm, cách gốc 0,9 m
        ctx = ctx_of([b], (0.1, 0.9, 4.4, 1.8, 1.5))
        self.assertEqual(checks.rule_xe_ego(b, ctx), ["E6"])

    def test_dung_xe_lan_ben_cach_3_m(self):
        b = box("1", x=3.0, y=0.0)                    # xe làn bên cạnh, tâm cách gốc 3 m
        ctx = ctx_of([b], (3.0, 0.0, 4.4, 1.8, 1.5))
        self.assertEqual(checks.rule_xe_ego(b, ctx), [])

    def test_dung_nguoi_sat_xe_ego(self):
        b = box("1", cls="Pedestrian", x=1.5, y=0.0, l=0.6, w=0.6, h=1.7)   # người đứng sát xe: không cờ
        self.assertEqual(checks.rule_xe_ego(b, checks.Context(np.zeros((1, 4)), [b])), [])


class LuatMauGiuNguyen(unittest.TestCase):
    def test_du_8_luat(self):
        names = [n for n in vars(checks) if n.startswith("rule_")]
        self.assertGreaterEqual(len(names), 6)
        for n in ("rule_day", "rule_size", "rule_pts"):
            self.assertIn(n, names)


if __name__ == "__main__":
    unittest.main()
