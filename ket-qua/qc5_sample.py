"""Rút mẫu cuboid cho Phiếu QC 5 từ bộ snapshot v1 (r2_L<n>_K2.csv) — chỉ dùng thư viện chuẩn.

Luật mẫu (lab-day24.html mục 8.5): >= 60 hộp duy nhất trong 50 m, >= 10 mỗi phần việc, >= 6 ở frame
khó do coach chỉ định, >= 1 Truck hoặc Bus nếu có, lấy cả dải trên 30 đến 50 m nếu có. Bốc ngẫu nhiên
trong từng nhóm mẫu và ghi lại seed.

Cách chọn: chia đều số mẫu cho các phần việc; trong mỗi phần việc, nhóm hộp theo (lớp, dải khoảng cách)
rồi bốc vòng tròn từng nhóm (Truck/Bus và dải 30–50 m được bốc trước) cho tới đủ hạn ngạch. Thiếu hộp
ở frame khó thì bốc thêm. Cột người kiểm điền (dung_sai, ma_loi, muc, rule_id, ...) để trống.

Ví dụ:
  python ket-qua/qc5_sample.py --seed 24 --hard-frames s01f12 s03f09
  python ket-qua/qc5_sample.py --seed 24 --frames-out ket-qua/qc5-frames.csv --schedule ket-qua/schedule_r2.csv
"""

import argparse
import csv
import math
from pathlib import Path
import random
import re
import sys

HERE = Path(__file__).resolve().parent
SNAPSHOT_FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
QC5_FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")
FRAMES_FIELDS = ("lat,frame,finding_id,trang_thai,class,dist_m,ma_loi,muc,rule_id,bang_chung,"
                 "nguoi_kiem,nguoi_phan_xu,ghi_chu").split(",")
BAN_KINH = 50.0        # mục 4: phạm vi 50 m theo tâm hộp
DAI_GAN = 30.0         # mục 8.5: dải 0–30 m và trên 30–50 m
MIN_MAU = 60           # mục 8.5: >= 60 hộp
MIN_PHAN_VIEC = 10     # mục 8.5: >= 10 mỗi phần việc
MIN_FRAME_KHO = 6      # mục 8.5: >= 6 ở frame khó
XE_LON = ("Truck", "Bus")


def doc_snapshot(path, lat):
    boxes = []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(SNAPSHOT_FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path.name}: thiếu cột snapshot")
        for row in reader:
            dist = math.hypot(float(row["x"]), float(row["y"]))
            if dist <= BAN_KINH:
                boxes.append({"lat": lat, "frame": row["frame"], "box_id": row["id"],
                              "class": row["class"], "dist_m": round(dist, 1)})
    return boxes


def doc_bo_snapshot(folder):
    files = sorted(folder.glob("r2_L*_K2.csv"))
    if not files:
        raise ValueError(f"không thấy r2_L*_K2.csv trong {folder}")
    parts = {}
    for path in files:
        lat = re.fullmatch(r"r2_(L\d+)_K2\.csv", path.name).group(1)
        parts[lat] = doc_snapshot(path, lat)
    return parts


def nhom(box):
    return box["class"], "30-50" if box["dist_m"] > DAI_GAN else "0-30"


def uu_tien(key):
    # Truck/Bus trước, rồi dải xa, để chắc có trong mẫu nếu lô có.
    return (key[0] not in XE_LON, key[1] != "30-50", key)


def boc_phan_viec(boxes, quota, rng):
    groups = {}
    for box in boxes:
        groups.setdefault(nhom(box), []).append(box)
    for items in groups.values():
        rng.shuffle(items)
    order = sorted(groups, key=uu_tien)
    picked = []
    while len(picked) < quota and any(groups.values()):
        for key in order:
            if groups[key] and len(picked) < quota:
                picked.append(groups[key].pop())
    return picked


def rut_mau(parts, n, hard_frames, rng):
    quota = max(MIN_PHAN_VIEC, math.ceil(n / len(parts)))
    sample = []
    for lat in sorted(parts):
        sample += boc_phan_viec(parts[lat], quota, rng)
    chosen = {(b["frame"], b["box_id"]) for b in sample}
    in_hard = sum(b["frame"] in hard_frames for b in sample)
    if hard_frames and in_hard < MIN_FRAME_KHO:
        extra = [b for boxes in parts.values() for b in boxes
                 if b["frame"] in hard_frames and (b["frame"], b["box_id"]) not in chosen]
        rng.shuffle(extra)
        sample += extra[:MIN_FRAME_KHO - in_hard]
    return sorted(sample, key=lambda b: (b["lat"], b["frame"], b["box_id"]))


def kiem_han_ngach(parts, sample, hard_frames):
    canh_bao = []
    if len(sample) < MIN_MAU:
        canh_bao.append(f"mẫu {len(sample)} < {MIN_MAU}: lô không đủ hộp trong 50 m")
    for lat in sorted(parts):
        k = sum(b["lat"] == lat for b in sample)
        if k < MIN_PHAN_VIEC:
            canh_bao.append(f"{lat}: {k} < {MIN_PHAN_VIEC} hộp (phần việc chỉ có {len(parts[lat])} hộp trong 50 m)")
    all_boxes = [b for boxes in parts.values() for b in boxes]
    if any(b["class"] in XE_LON for b in all_boxes) and not any(b["class"] in XE_LON for b in sample):
        canh_bao.append("lô có Truck/Bus nhưng mẫu chưa có")
    if any(b["dist_m"] > DAI_GAN for b in all_boxes) and not any(b["dist_m"] > DAI_GAN for b in sample):
        canh_bao.append("lô có hộp 30–50 m nhưng mẫu chưa có")
    k = sum(b["frame"] in hard_frames for b in sample)
    if hard_frames and k < MIN_FRAME_KHO:
        canh_bao.append(f"frame khó: {k} < {MIN_FRAME_KHO} hộp")
    if not hard_frames:
        canh_bao.append("chưa nhập --hard-frames (frame khó coach chỉ định)")
    return canh_bao


def ghi_csv(path, fields, rows, force):
    if path.exists() and not force:
        raise ValueError(f"{path} đã có; không ghi đè (thêm --force nếu chắc chắn)")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows({k: row.get(k, "") for k in fields} for row in rows)


def danh_sach_quet(parts, schedule):
    """Mỗi phần việc 1 frame: frame thưa nhất (kể cả frame không có hộp nào, lấy từ schedule)."""
    frames = {}
    if schedule:
        with schedule.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                frames[row["lat"]] = row["frames"].split()
    rows = []
    for lat in sorted(parts):
        counts = {f: 0 for f in frames.get(lat, [])}
        for b in parts[lat]:
            counts[b["frame"]] = counts.get(b["frame"], 0) + 1
        frame = min(sorted(counts), key=lambda f: counts[f])
        rows.append({"lat": lat, "frame": frame, "ghi_chu": f"frame thưa nhất của {lat} ({counts[frame]} hộp)"})
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--snapshots", type=Path, default=HERE / "snapshots")
    parser.add_argument("--seed", type=int, default=24, help="ghi seed này vào decision.md")
    parser.add_argument("--n", type=int, default=MIN_MAU)
    parser.add_argument("--hard-frames", nargs="*", default=[], help="frame khó coach chỉ định, vd s01f12")
    parser.add_argument("--out", type=Path, default=HERE / "qc5.csv")
    parser.add_argument("--frames-out", type=Path, help="ghi kèm danh sách quét E5 (qc5-frames.csv)")
    parser.add_argument("--schedule", type=Path, help="schedule_r2.csv để biết cả frame không có hộp")
    parser.add_argument("--force", action="store_true", help="cho phép ghi đè tệp đầu ra")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")  # Windows: in tiếng Việt không lỗi cp1252
    try:
        parts = doc_bo_snapshot(args.snapshots)
        hard = set(args.hard_frames)
        sample = rut_mau(parts, max(args.n, MIN_MAU), hard, random.Random(args.seed))
        rows = [dict(b, qc_id=f"Q{i:03d}") for i, b in enumerate(sample, 1)]
        ghi_csv(args.out, QC5_FIELDS, rows, args.force)
        if args.frames_out:
            ghi_csv(args.frames_out, FRAMES_FIELDS, danh_sach_quet(parts, args.schedule), args.force)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"Lỗi: {exc}\n")
    print(f"seed={args.seed} · {len(sample)} hộp -> {args.out}")
    for label, key in (("phần việc", lambda b: b["lat"]), ("lớp", lambda b: b["class"]),
                       ("dải", lambda b: nhom(b)[1])):
        counts = {}
        for b in sample:
            counts[key(b)] = counts.get(key(b), 0) + 1
        print(f"  theo {label}: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print(f"  ở frame khó: {sum(b['frame'] in hard for b in sample)}")
    for msg in kiem_han_ngach(parts, sample, hard):
        print(f"  CẢNH BÁO: {msg}", file=sys.stderr)


if __name__ == "__main__":
    main()
