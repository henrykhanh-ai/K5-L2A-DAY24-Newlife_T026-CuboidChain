# Guideline v1 · Nhóm Newlife_T026 · Day 24

Người giữ: B · Dựa trên v0 · Chỉ thay đổi qua `cr_form.csv` (DX-xx đã `da_duyet`).

**Phạm vi.** Như v0: 5 lớp (Car, Truck, Bus, Cyclist có người lái, Pedestrian kể cả người dắt xe), tâm hộp trong **50 m**, mỗi cuboid là **Shape** của một frame. Kiểm mỗi hộp bằng Top, Side, Front và camera.

## Quy tắc

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi | Thay đổi |
| --- | --- | --- | --- | --- |
| [R-T026-01] | Che khuất | `occluded = 1` khi ≥ 20% thân bị che; < 15% thì `0`; 15–20%: **giữ giá trị tác giả**, ghi `ATTRIBUTE_CHECK`, chưa thống nhất thì `cho_phan_xu`. Chỉ đổi khi camera cho thấy ≥ 20% hoặc < 15%. Vật bị che vẫn vẽ trọn kích thước thật. | E8 | DX-01 |
| [R-T026-02] | Thưa điểm | Gán khi thấy ≥ 15% thể tích cuboid hoặc ≥ 5 điểm LiDAR kèm camera nhận ra lớp. Camera bị che: < 5 điểm không gán; ≥ 5 điểm ghi `LOW_VISIBILITY`, và `cho_phan_xu` nếu hình dáng trên Top/Side chưa rõ lớp. Hộp pre-label có tâm trong 2 m quanh gốc và cỡ xe: xác nhận trên Top là xe thu dữ liệu rồi mới xóa (E6). Hai hộp một vật (BEV-IoU > 0,3): giữ hộp khớp hơn. | E5, E6 | DX-02, DX-03 |
| [R-T026-03] | Hướng đầu xe | Mũi tên chỉ đầu vật; lệch ≤ 30° là đạt. Cờ ngược đầu của script phải xem camera trước khi sửa. | E1 | — |
| [R-T026-04] | Đáy chạm đường | Đáy hộp cách mặt đường ≤ 0,3 m; kéo cả hộp, không kéo riêng cạnh đáy. | E2 | — |
| [R-T026-05] | Car/Truck/Bus | Car: sedan, SUV, van chở người. Truck: bán tải, xe tải, van chở hàng. Bus: buýt, xe khách, minibus. Camera không rõ: dài > 5,3 m hoặc cao > 2,1 m ⇒ Truck. | E4, E3 | — |
| [R-T026-06] | Kích thước và tâm | Hộp bao trọn cụm điểm; mỗi chiều lệch ≤ 15% **tính theo giá trị đúng sau sửa, đo trên cụm điểm**; tâm lệch ≤ 0,3 m. `SIZES` trong `checks.py` chỉ là bộ lọc cảnh báo, **không dùng để miễn E3**. | E3, E7 | DX-04 |

Mã lỗi E1–E8 giữ nguyên như v0 (E1 ngược đầu, E2 sai đáy, E3 sai kích thước, E4 sai lớp, E5 thiếu vật, E6 hộp ma/trùng, E7 lệch tâm, E8 sai che khuất). Nhật ký: mỗi lỗi một dòng, `ghi_chu` có Rule ID, số đo và view.

## Changelog v0 → v1

| Mã ĐX | Rule ID | Thay đổi | Bằng chứng |
| --- | --- | --- | --- |
| DX-01 | [R-T026-01] | 15–20% giữ giá trị tác giả thay vì tạm `1` | L1/s02f43 hộp 21717; 24 dòng E8 |
| DX-02 | [R-T026-02] | Hộp sát gốc: xác nhận là xe thu dữ liệu rồi xóa | 4 dòng E6 PL ở L1, 3 dòng ở L3 |
| DX-03 | [R-T026-02] | Camera bị che: theo số điểm LiDAR, mơ hồ thì phân xử | 4 ca E5 (36, 28, 8, 4 điểm) |
| DX-04 | [R-T026-06] | Mẫu số 15%; `SIZES` chỉ cảnh báo | L4/s05f59 hộp 21825 |
