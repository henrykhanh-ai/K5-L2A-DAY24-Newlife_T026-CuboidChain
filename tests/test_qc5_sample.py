"""Test ket-qua/qc5_sample.py bằng snapshot giả (không cần Data-VF, không cần CVAT)."""

import csv
import importlib.util
import io
import math
from pathlib import Path
import contextlib
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("qc5_sample", ROOT / "ket-qua" / "qc5_sample.py")
qc5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qc5)
FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")


def snapshot(path, part, n_car=20, n_far=4, truck=True, ped=3, outside=2):
    seq = int(part[1:])
    rows, k = [], 0
    def add(frame_idx, cls, dist):
        nonlocal k
        k += 1
        rows.append(dict(frame=f"s0{seq}f{frame_idx:02d}", id=str(k), **{"class": cls}, x=dist, y=0.5, z=-0.95,
                         l=4.4, w=1.8, h=1.5, yaw=0, occluded=0))
    for i in range(n_car):
        add(i % 5, "Car", 5 + i)            # 0–30 m, dồn vào 5 frame đầu (frame thứ 6 trống)
    for i in range(n_far):
        add(i % 5, "Car", 35 + i)           # 30–50 m
    if truck:
        add(1, "Truck", 12)
    for i in range(ped):
        add(2, "Pedestrian", 8 + i)
    for i in range(outside):
        add(3, "Car", 60 + i)               # ngoài 50 m: phải bị loại
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def run(args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            qc5.main(args)
        except SystemExit as exc:
            return exc.code, out.getvalue(), err.getvalue()
    return 0, out.getvalue(), err.getvalue()


def read(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class Qc5Sample(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.snap = self.tmp / "snapshots"
        self.snap.mkdir()
        for part in ("L1", "L2", "L3", "L4"):
            snapshot(self.snap / f"r2_{part}_K2.csv", part)
        (self.snap / "r1_L1_K2.csv").write_text("không được đọc", encoding="utf-8")

    def sample(self, *extra, seed="24", name="qc5.csv"):
        code, out, err = run(["--snapshots", str(self.snap), "--seed", seed,
                              "--out", str(self.tmp / name), *extra])
        self.assertEqual(code, 0, err)
        return read(self.tmp / name), out, err

    def test_dung_cot_va_han_ngach(self):
        rows, out, _ = self.sample("--hard-frames", "s01f02", "s03f01")
        with (ROOT / "docs" / "qc5.csv").open(encoding="utf-8") as handle:
            self.assertEqual(list(rows[0].keys()), next(csv.reader(handle)))
        self.assertGreaterEqual(len(rows), 60)
        self.assertEqual(len({(r["frame"], r["box_id"]) for r in rows}), len(rows))
        for part in ("L1", "L2", "L3", "L4"):
            self.assertGreaterEqual(sum(r["lat"] == part for r in rows), 10)
        self.assertTrue(all(float(r["dist_m"]) <= 50 for r in rows))
        self.assertTrue(any(r["class"] in ("Truck", "Bus") for r in rows))
        self.assertTrue(any(float(r["dist_m"]) > 30 for r in rows))
        self.assertGreaterEqual(sum(r["frame"] in ("s01f02", "s03f01") for r in rows), 6)
        self.assertTrue(all(r["ma_loi"] == "" and r["muc"] == "" for r in rows))
        self.assertIn("seed=24", out)

    def test_cung_seed_cung_mau(self):
        a, _, _ = self.sample(name="a.csv")
        b, _, _ = self.sample(name="b.csv")
        c, _, _ = self.sample(seed="7", name="c.csv")
        self.assertEqual(a, b)
        self.assertNotEqual(a, c)

    def test_khong_ghi_de(self):
        self.sample()
        code, _, err = run(["--snapshots", str(self.snap), "--out", str(self.tmp / "qc5.csv")])
        self.assertEqual(code, 2)
        self.assertIn("không ghi đè", err)

    def test_canh_bao_phan_viec_it_hop(self):
        snapshot(self.snap / "r2_L4_K2.csv", "L4", n_car=4, n_far=0, truck=False, ped=1)
        _, _, err = self.sample()
        self.assertIn("L4: 5 < 10", err)

    def test_danh_sach_quet_lay_frame_thua_nhat(self):
        schedule = self.tmp / "schedule_r2.csv"
        with schedule.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lat", "frames", "T", "K1", "K2"))
            for part in ("L1", "L2", "L3", "L4"):
                s = int(part[1:])
                writer.writerow((part, " ".join(f"s0{s}f{i:02d}" for i in range(6)), "A", "B", "C"))
        self.sample("--frames-out", str(self.tmp / "qc5-frames.csv"), "--schedule", str(schedule))
        frames = read(self.tmp / "qc5-frames.csv")
        self.assertEqual([r["lat"] for r in frames], ["L1", "L2", "L3", "L4"])
        self.assertEqual(frames[0]["frame"], "s01f05")      # frame không có hộp nào
        with (ROOT / "docs" / "qc5-frames.csv").open(encoding="utf-8") as handle:
            self.assertEqual(list(frames[0].keys()), next(csv.reader(handle)))


if __name__ == "__main__":
    unittest.main()
