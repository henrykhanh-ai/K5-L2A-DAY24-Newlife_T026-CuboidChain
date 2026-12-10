"""Chọn 6·N frame từ Data-VF bằng SEED của nhóm (coach cho nhóm tự chọn seed).

Cách chọn: liệt kê mọi frame sSSfII (5 sequence × 60 frame), bốc ngẫu nhiên không lặp bằng
random.Random(SEED), rồi sắp xếp trong từng khối 6 frame cho dễ đọc. Khối thứ k là phần việc Lk
khi đưa vào scripts/session.py. Cùng SEED và cùng Data-VF luôn ra cùng danh sách.

Ví dụ:
  python ket-qua/chon_frame.py --data-vf <Data-VF> --seed 26 --n 4 --out ket-qua/frames.txt
"""

import argparse
from pathlib import Path
import random
import sys


def liet_ke_frame(data_vf):
    frames = []
    for seq_dir in sorted(Path(data_vf).glob("sequence_*")):
        seq = int(seq_dir.name.split("_")[1])
        stamps = sorted(p.stem for p in (seq_dir / "lidar").glob("*.bin"))
        frames += [f"s{seq:02d}f{i:02d}" for i in range(len(stamps))]
    return frames


def chon(frames, seed, n_members):
    picked = random.Random(seed).sample(frames, 6 * n_members)
    return [f for k in range(n_members) for f in sorted(picked[6 * k:6 * k + 6])]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--n", type=int, required=True, help="số thành viên (3–5)")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if not 3 <= args.n <= 5:
        parser.error("cần 3–5 thành viên")
    if args.out.exists():
        parser.exit(2, f"{args.out} đã có; không ghi đè danh sách frame đã chốt\n")
    frames = liet_ke_frame(args.data_vf)
    if len(frames) < 6 * args.n:
        parser.exit(2, f"Data-VF chỉ có {len(frames)} frame\n")
    chosen = chon(frames, args.seed, args.n)
    args.out.write_text("\n".join(chosen) + "\n", encoding="utf-8", newline="")
    for k in range(args.n):
        print(f"L{k + 1}: " + " ".join(chosen[6 * k:6 * k + 6]))


if __name__ == "__main__":
    sys.exit(main())
