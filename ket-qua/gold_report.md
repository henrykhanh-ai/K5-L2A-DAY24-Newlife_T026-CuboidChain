# Đối chiếu Gold · Nhóm Newlife_T026 · PENDING_COACH

> Nhóm chưa nhận được số liệu Gold chính thức do Coach chưa công bố bảng kết quả. Báo cáo này là khung chuẩn bị trước; các chỉ số sẽ được điền từ bảng do Coach trình chiếu.

## Bộ nhãn đối chiếu

Bốn snapshot K2 vòng 2 trong `ket-qua/snapshots/` tại commit `77e21e12e419165c022cf712c991cbb85fc2ba7a` có tổng cộng **283 hộp**. Từng file khớp byte và SHA256 với cùng đường dẫn tại commit `c6e5c3c17edfd7c355322c8c5d49fa5791861d7f`.

| Snapshot | Số hộp bản nhóm | SHA256 tại cả hai commit |
|---|---:|---|
| `r2_L1_K2.csv` | 54 | `969d3ba30a9dd32b0dac7b0adb34ad9be82997b1730c655c891d68280033fab7` |
| `r2_L2_K2.csv` | 79 | `bfe8cc762a382878cd7a683dd7ea8e9ca04355a21db75c2a1ec627415474bfec` |
| `r2_L3_K2.csv` | 73 | `cf112f5f689b19caa126e7bb22f20380cf6c1ba57ffbae7032e3d44a9bc96e2c` |
| `r2_L4_K2.csv` | 77 | `c906960d80d1f0827add6857e18db4cd9991963d818b3f4ffb5ad00138e272ac` |

Quân dùng bộ nhãn này cho QC5. Quyết định QC5 là **REWORK**. Các bảng kết quả Gold bên dưới chờ số liệu Coach công bố.

## F1 theo lớp
| Lớp | Số hộp Gold | Precision | Recall | F1 |
|---|---|---|---|---|
| Car | PENDING_COACH | PENDING_COACH | PENDING_COACH | PENDING_COACH |
| Truck | PENDING_COACH | PENDING_COACH | PENDING_COACH | PENDING_COACH |
| Bus | PENDING_COACH | PENDING_COACH | PENDING_COACH | PENDING_COACH |
| Cyclist | PENDING_COACH | PENDING_COACH | PENDING_COACH | PENDING_COACH |
| Pedestrian | PENDING_COACH | PENDING_COACH | PENDING_COACH | PENDING_COACH |

## Chỉ số chung
| Chỉ số | Giá trị | Mốc điểm theo RUBRIC |
|---|---|---|
| F1 trung bình theo số hộp Gold | PENDING_COACH | 0 điểm khi ≤ 0,50, 15 điểm khi ≥ 0,85, tăng tuyến tính giữa hai mốc |
| Số ca ngược đầu (lệch > 90°) | PENDING_COACH | 0/1/2/≥3 ca = 4/3/1/0 điểm |
| Sai số đáy trung bình (m) | PENDING_COACH | Mốc ≤ 0,20 m |
| Sai số kích thước trung bình (%) | PENDING_COACH | Mốc ≤ 15% |
| Số cặp E7 | PENDING_COACH | Cùng lớp, 0,50 ≤ BEV-IoU < 0,70 |
| Bắt thật (sai → đúng) | PENDING_COACH | Ghi theo bảng Coach chiếu nếu có |
| Gây thêm (đúng → sai) | PENDING_COACH | Ghi theo bảng Coach chiếu nếu có |
| Bỏ lọt (sai → sai) | PENDING_COACH | Ghi theo bảng Coach chiếu nếu có |

## Điểm đối chiếu Gold

| Mục chấm | Điểm Coach công bố | Điểm tối đa |
|---|---|---:|
| F1 theo lớp, trung bình theo số hộp Gold | PENDING_COACH | 15 |
| Hướng đầu | PENDING_COACH | 4 |
| Sai đáy và kích thước | PENDING_COACH | 4 |
| **Tổng điểm đối chiếu Gold** | **PENDING_COACH** | **23** |

## Công thức
- Cặp tính F1: cùng lớp, BEV-IoU ≥ 0,50. F1 = 2·P·R / (P + R).
- F1 trung bình = Σ(F1 lớp × số hộp Gold lớp) / Σ(số hộp Gold).
- Cặp đúng lớp có BEV-IoU từ 0,50 đến dưới 0,70 vẫn tính vào F1 và được ghi riêng là E7 khi đánh giá hình học.
- Sai số kích thước: lấy sai số tương đối lớn nhất trong ba chiều của mỗi cặp, rồi lấy trung bình.
- Sai đáy và kích thước đạt tối đa 4 điểm khi đồng thời đạt hai mốc trong bảng. Nếu không ghép được cặp đúng lớp, hai mục điểm hình học bằng 0 theo RUBRIC.

## 3 nhận xét có số
1. Lỗi còn sót sau v1: PENDING_COACH
2. Một thao tác kiểm có thể gây thêm lỗi và cách phòng: PENDING_COACH
3. Pre-label sai ở đâu mà cả nhóm không sửa: PENDING_COACH
