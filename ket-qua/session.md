# Session · Day 24 · Dây chuyền cuboid

- Mã nhóm: Newlife_T026
- Lớp: K5-L2A
- SEED: 26 (coach cho nhóm tự chọn)
- Gói frame: 4 thành viên × 6 frame = 24 frame, chọn từ Data-VF (5 sequence × 60 frame) bằng `ket-qua/chon_frame.py --seed 26 --n 4`
- SHA256 danh sách frame (`ket-qua/frames.txt`, theo `scripts/session.py`): `be02aea025652e6f8020579e649e46e31165b952eaa91e83dad1e1d4af90c02e`
- Lịch vòng 1: `ket-qua/schedule.csv` (`scripts/session.py ket-qua/frames.txt A B C D`)

## Thành viên và vai phụ trách

| Số TT | Mã | Vai phụ trách |
|---|---|---|
| 1 | A | Script lead, kiêm điều phối (E) |
| 2 | B | Guideline owner |
| 3 | C | Audit lead |
| 4 | D | QA lead |

## Phần việc vòng 1

| Phần việc | Frame | T | K1 | K2 |
|---|---|---|---|---|
| L1 | s01f29 s02f05 s02f43 s02f45 s04f41 s05f38 | A | B | C |
| L2 | s01f21 s02f27 s03f04 s04f39 s05f04 s05f17 | B | C | D |
| L3 | s01f14 s02f06 s02f13 s02f50 s02f53 s04f29 | C | D | A |
| L4 | s01f15 s03f30 s04f06 s04f19 s05f07 s05f59 | D | A | B |

Lượt vòng 1: lượt 1 (T) 14:45 · lượt 2 (K1) 15:00 · lượt 3 (K2) 15:15. Xuất snapshot ngay sau mỗi lượt.

## Cấu hình pre-label

- `best_config.json` chung: cấu hình Day 14 của A (SHA256 `5fc446af…05720`), đã dùng cho L1. Chưa so bằng `pp_compare` với cấu hình của thành viên khác.

## Frame đã từng gán ở Day 13/14 (khai báo để minh bạch)

- C: s04f39, s01f21 (thuộc L2, C là K1). A: s04f06 (L4, A là K1), s02f13 (L3, A là K2).
- Không thành viên nào là tác giả của frame mình từng gán. Người kiểm không mở lại nhãn cũ của Day 13/14 khi kiểm.

## Thay đổi

- Vòng 1, cách chuyền: nhóm quyết định chuyền bằng snapshot CSV thay vì người kiểm sang máy tác giả. Tác giả xuất `r1_L<k>_T.csv` → người kiểm nạp vào task trống trên CVAT máy mình (`scripts/prelabel.py push`) → kiểm → xuất `r1_L<k>_K1.csv` → K2 làm tương tự. Hệ quả: id hộp đổi theo máy; dòng nhật ký ghi id của snapshot người kiểm vừa xuất, nhóm nối id giữa các snapshot theo vị trí hộp khi tính báo cáo.

- Vòng 1, L4 lượt K1: một bản `r1_L4_K1.csv` xuất trước khi A lưu sửa (trùng hệt `r1_L4_T.csv`, SHA256 `adcffaef…`) đã bị gửi nhầm; bản chính thức là `ket-qua/snapshots/r1_L4_K1.csv` (SHA256 `d4f3353f…`, 76 hộp). Bản nhầm được đổi tên `r1_L4_K1_SAI_khong_dung.csv`, không dùng.

- Vòng 2: lịch `schedule_r2.csv` tạo bằng `scripts/session.py ket-qua/frames.txt A B C D --round 2` (cùng SHA256 frame `be02aea0…`). Giữ tác giả và frame, đổi chỗ K1/K2:

  | Phần việc | T | K1 | K2 |
  |---|---|---|---|
  | L1 | A | C | B |
  | L2 | B | D | C |
  | L3 | C | A | D |
  | L4 | D | B | A |

  A là K1 của L3 ở vòng 2, L3 có s02f13 mà A từng gán ở Day 13/14: A không mở lại nhãn cũ khi kiểm.
