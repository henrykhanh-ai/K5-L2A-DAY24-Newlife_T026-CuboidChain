"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

checks.py của nhóm: giữ nguyên 3 luật mẫu của scripts/checks_starter.py (rule_day E2, rule_size E3,
rule_pts E6) và giao diện (Context, load_snapshot, load_points, write_flags, main); thêm 6 luật nhóm (R_XE_EGO thêm ở vòng 2 theo ĐX-02).
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---------------------------------------------------------------------------
# Luật nhóm (6 luật mới). Ngưỡng đặt ở hằng số dưới đây; đổi ngưỡng chỉ theo
# đề xuất đổi quy tắc (ĐX-xx) đã được Coach duyệt và ghi mã ĐX vào changelog.
# ---------------------------------------------------------------------------
XE = ("Car", "Truck", "Bus")      # lớp xe dùng cho luật hướng, ngược đầu, lớp theo kích thước
IOU_TRUNG = 0.3                   # E6 hộp trùng: hai hộp cùng frame BEV-IoU > 0,3 (lab-day24 mục 7 T4)
PCA_DIEM_MIN = 30                 # E1 trục điểm: cần >= 30 điểm vật (không tính mặt đất)
PCA_TI_LE_MIN = 2.0               # E1 trục điểm: trị riêng lớn/nhỏ >= 2 thì cụm mới có trục rõ (chống cờ nhầm)
PCA_LECH_DO = 30.0                # E1 lệch hướng 30°–90° = mức chính (mục 8.1, ngưỡng "hộp đúng" d <= 30°)
NHOM_BAN_KINH = 15.0              # E1 ngược đầu: xe lân cận trong 15 m
NHOM_XE_MIN = 2                   # E1 ngược đầu: cần >= 2 xe lân cận cùng hướng
NHOM_DONG_Y_DO = 30.0             # E1 ngược đầu: xe "cùng hướng" với trung vị nếu lệch <= 30°
NHOM_NGUOC_DO = 150.0             # E1 ngược đầu: lệch > 150° so với trung vị hướng nhóm (mục 8.1: > 90° = nặng)
TAM_NOI = 0.5                     # E7: nới hộp 0,5 m mỗi phía để lấy cả điểm sát mép
TAM_DIEM_MIN = 20                 # E7: cần >= 20 điểm vật
TAM_BO_DAT = 0.2                  # E7: bỏ điểm <= mặt đất + 0,2 m
TAM_PHU_MIN = 0.6                 # E7: chỉ đo theo trục mà cụm điểm phủ >= 60% cạnh hộp (LiDAR chỉ thấy mặt gần)
TAM_LECH = 0.3                    # E7 lệch tâm khi kiểm mắt: > 0,3 m (mục 8.1)
EGO_BAN_KINH = 2.0                # E6 xe thu dữ liệu: tâm hộp xe trong 2 m quanh gốc tọa độ (ĐX-02, guideline v1 [R-T026-02])


# Hình học BEV: chép từ scripts/prelabel.py (corners, area, clip, cross, bev_iou) để checks.py
# chạy độc lập, không import chéo thư mục. Tên không bắt đầu bằng rule_ nên script_eval không coi là luật.
def bev_corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [(b["x"] + c * u - s * v, b["y"] + s * u + c * v)
            for u, v in ((b["l"] / 2, b["w"] / 2), (-b["l"] / 2, b["w"] / 2),
                         (-b["l"] / 2, -b["w"] / 2), (b["l"] / 2, -b["w"] / 2))]


def bev_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def bev_cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / (dx * ey - dy * ex)
    return p[0] + t * dx, p[1] + t * dy


def bev_clip(subject, clipper):
    """Sutherland-Hodgman: intersection of two convex counter-clockwise polygons."""
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(bev_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(bev_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1:
        return 0.0
    inter = bev_clip(bev_corners(a), bev_corners(b))
    inter = bev_area(inter) if len(inter) >= 3 else 0.0
    return inter / (a["l"] * a["w"] + b["l"] * b["w"] - inter)


def goc_lech(a, b, chu_ky=math.tau):
    """Độ lệch góc nhỏ nhất giữa a và b (radian), modulo chu_ky."""
    d = abs(a - b) % chu_ky
    return min(d, chu_ky - d)


def diem_vat(box, ctx, noi=0.0, vuong=False):
    """Điểm trong hộp (nới `noi` m mỗi phía), bỏ điểm sát mặt đất. vuong=True: đáy vuông cạnh max(l, w)."""
    canh = max(box["l"], box["w"])
    b = dict(box, l=(canh if vuong else box["l"]) + 2 * noi, w=(canh if vuong else box["w"]) + 2 * noi,
             h=box["h"] + 2 * noi)
    pts = ctx.points_in_box(b)
    ground = ctx.ground_z(box)
    return pts if ground is None else pts[pts[:, 2] > ground + TAM_BO_DAT]


def rule_trung_hop(box, ctx):
    # E6 hộp trùng: một vật bị gán hai hộp. Cả hai hộp đều bị cờ, người kiểm chọn hộp giữ lại.
    return ["E6"] if any(other["id"] != box["id"] and bev_iou(box, other) > IOU_TRUNG
                         for other in ctx.boxes) else []


def rule_huong_truc_diem(box, ctx):
    # E1 lệch hướng: trục chính PCA của cụm điểm (x, y) lệch yaw hộp > 30° (modulo 180°, PCA không biết đầu/đuôi).
    # Đáy vuông cạnh max(l, w) để vẫn lấy đủ điểm khi hộp bị xoay sai. Bỏ Pedestrian/Cyclist (cụm điểm tròn).
    if box["cls"] not in XE:
        return []
    pts = diem_vat(box, ctx, vuong=True)
    if len(pts) < PCA_DIEM_MIN:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    tri, vec = np.linalg.eigh(xy.T @ xy)
    if tri[1] < PCA_TI_LE_MIN * max(tri[0], 1e-9):
        return []
    truc = math.atan2(vec[1, 1], vec[0, 1])
    return ["E1"] if goc_lech(truc, box["yaw"], math.pi) > math.radians(PCA_LECH_DO) else []


def rule_nguoc_dau_nhom(box, ctx):
    # E1 ngược đầu: >= 2 xe lân cận (15 m) cùng hướng mà hộp lệch > 150° so với trung vị hướng của chúng.
    # Cờ chỉ là gợi ý: PHẢI mở camera. Xe làn ngược chiều là hợp lệ; nhóm hai chiều lẫn lộn thì không cờ.
    if box["cls"] not in XE:
        return []
    yaws = [o["yaw"] for o in ctx.neighbors(box, NHOM_BAN_KINH) if o["cls"] in XE]
    if len(yaws) < NHOM_XE_MIN:
        return []
    trung_vi = min(yaws, key=lambda a: sum(goc_lech(a, b) for b in yaws))  # trung vị trên vòng tròn
    dong_y = sum(goc_lech(a, trung_vi) <= math.radians(NHOM_DONG_Y_DO) for a in yaws)
    if dong_y < NHOM_XE_MIN or 2 * dong_y <= len(yaws):
        return []
    return ["E1"] if goc_lech(box["yaw"], trung_vi) > math.radians(NHOM_NGUOC_DO) else []


def rule_lech_tam(box, ctx):
    # E7 lệch tâm (kiểm mắt): tâm cụm điểm vật lệch tâm hộp > 0,3 m. Tâm cụm = điểm giữa (min+max)/2 theo
    # từng trục hộp, không dùng trung vị: điểm LiDAR dày ở mặt gần nên trung vị lệch giả ~0,6 m (đo thử
    # 108 hộp pre-label: trung vị cờ 83, điểm giữa cờ 32). Chỉ đo trục mà điểm phủ >= 60% cạnh hộp.
    pts = diem_vat(box, ctx, noi=TAM_NOI)
    if len(pts) < TAM_DIEM_MIN:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
    lech = [float(t.max() + t.min()) / 2 for t, canh in ((c * dx + s * dy, box["l"]), (-s * dx + c * dy, box["w"]))
            if np.ptp(t) >= TAM_PHU_MIN * canh]
    return ["E7"] if math.hypot(*lech, 0.0) > TAM_LECH else []


def rule_lop_theo_kich_thuoc(box, ctx):
    # E4 sai lớp: kích thước ngoài dải ±15% (Bảng 4.3) của lớp đang gán, nhưng khớp dải của ĐÚNG MỘT lớp
    # khác trong Car/Truck/Bus. Khớp >= 2 lớp (Car và Truck chồng dải) thì để E3 của rule_size xử lý.
    def khop(cls):
        return all(low <= box[axis] <= high
                   for axis, (low, high) in zip(("l", "w", "h"), ctx.size_range(cls)))
    if khop(box["cls"]):
        return []
    lop_khac = [cls for cls in XE if cls != box["cls"] and khop(cls)]
    return ["E4"] if len(lop_khac) == 1 else []


def rule_xe_ego(box, ctx):
    # E6 hộp gán lên chính xe thu dữ liệu (luật mới vòng 2, ĐX-02): LiDAR đặt trên xe ego nên điểm thân xe
    # ego nằm quanh gốc tọa độ; xe thật không thể có tâm trong 2 m quanh gốc. R_PTS không bắt được ca này vì
    # hộp có hàng trăm điểm (vòng 1: 4 hộp PL ở L1 có 326–623 điểm). Cờ để người kiểm xác nhận trên Top rồi xóa.
    if box["cls"] not in XE:
        return []
    return ["E6"] if math.hypot(box["x"], box["y"]) <= EGO_BAN_KINH else []



def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
