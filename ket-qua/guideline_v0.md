# Guideline v0 · Nhóm Newlife_T026 · Day 24

Người giữ: An (vai B) · Chốt ở S02 · Sau S02 chỉ đổi qua `cr_form.csv` (ĐX-xx đã `da_duyet`).

**Phạm vi.** 5 lớp: Car, Truck, Bus, Cyclist (xe 2 bánh **có người lái**, một hộp xe + người), Pedestrian (kể cả người dắt xe). Tâm hộp trong **50 m**; mỗi cuboid là **Shape** của một frame. Trục x trái, y sau, z lên; mét; yaw rad từ +x ngược chiều kim đồng hồ. Kiểm mỗi hộp bằng Top, Side, Front và camera.

## Quy tắc

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi | Luật script |
| --- | --- | --- | --- | --- |
| [R-T026-01] | Che khuất | `occluded = 1` khi ≥ 20% thân bị che; < 15% thì `0`; 15–20%: tạm `1`, ghi `ATTRIBUTE_CHECK`, hỏi An. Vật bị che vẫn vẽ trọn kích thước thật. | E8; E3 nếu co hộp | R_SIZE |
| [R-T026-02] | Thưa điểm | Gán khi thấy **≥ 15% thể tích cuboid** hoặc có **≥ 5 điểm LiDAR** kèm camera nhận ra lớp. Dưới mức đó và camera không rõ: không gán, ghi `LOW_VISIBILITY`, pre-label thì xóa. Hai hộp cùng một vật (BEV-IoU > 0,3): giữ hộp khớp hơn, xóa hộp kia. | E5, E6 | R_PTS, R_TRUNG_HOP |
| [R-T026-03] | Hướng đầu xe | Mũi tên chỉ **đầu** vật: xe chạy theo chiều di chuyển; xe đỗ theo đầu xe trên camera (đèn pha vs đèn hậu); Pedestrian theo hướng bước/mặt. Lệch ≤ 30° là đạt. Cờ ngược đầu của script phải xem camera trước khi sửa. | E1 | R_HUONG_TRUC_DIEM, R_NGUOC_DAU_NHOM |
| [R-T026-04] | Đáy chạm đường | Ở Side/Front, đáy hộp cách mặt đường ≤ 0,3 m. Sửa bằng cách kéo **cả hộp**, không kéo riêng cạnh đáy. | E2 | R_DAY |
| [R-T026-05] | Ranh giới Car/Truck | **Car**: sedan, SUV, van chở người. **Truck**: bán tải, xe tải, van chở hàng, rơ-moóc. **Bus**: buýt, xe khách, minibus. Camera không rõ: dài > 5,3 m hoặc cao > 2,1 m ⇒ Truck. | E4, E3 | R_LOP_THEO_KICH_THUOC |
| [R-T026-06] | Kích thước và tâm | Hộp bao trọn cụm điểm; mỗi chiều lệch ≤ 15%, tâm lệch ≤ 0,3 m. Đúng cỡ mà lệch chỗ: dời cả hộp; cắt thân vật: nới cạnh. | E3, E7 | R_SIZE, R_LECH_TAM |

Khoảng kích thước trong `checks.py` (`SIZES`, trước khi nới ±15%; dài × rộng × cao, m): Car 3,8–5,3 × 1,7–2,1 × 1,4–2,1 · Truck 2,0–16,0 × 1,5–2,6 × 0,8–4,1 · Bus 10,0–18,5 × 2,5–3,1 × 3,0–3,5 · Cyclist 1,6–3,5 × 0,5–1,5 × 1,4–2,0 · Pedestrian 0,3–0,9 × 0,3–0,9 × 0,9–1,95.

## Mã lỗi (E1–E8, không thêm E9/E10)

| Mã | Lỗi | Nhận ra khi | Mức |
| --- | --- | --- | --- |
| E1 | Ngược đầu / sai hướng | Yaw lệch > 90° = ngược đầu; 30°–90° = lệch hướng | nặng / chính |
| E2 | Sai đáy z | Đáy lơ lửng hoặc chìm > 0,3 m | chính |
| E3 | Sai kích thước | Một chiều lệch > 15% hoặc ngoài khoảng cho phép | chính |
| E4 | Sai lớp | Car/Truck, Bus/Truck sai; Pedestrian ↔ Cyclist | chính / nặng |
| E5 | Thiếu vật | Vật đạt [R-T026-02] trong 50 m mà không có hộp | nặng ≤ 30 m, ngược lại chính |
| E6 | Hộp ma / trùng | Không có vật thật (< 5 điểm, trùng đất, tường, cây) hoặc 2 hộp một vật | chính |
| E7 | Lệch tâm | Tâm lệch cụm điểm > 0,3 m; khi chấm Gold: BEV-IoU [0,5; 0,7) | chính |
| E8 | Sai che khuất | `occluded` bật/tắt sai theo [R-T026-01] | nhẹ |

## Nhật ký

Mỗi lỗi một dòng; `ghi_chu` có **Rule ID + số đo + view**, ví dụ `[R-T026-04] đáy cao hơn đường 0,45 m ở Side`. Hộp nhiều lỗi: mỗi mã một dòng. Ca thiếu bằng chứng: ghi `cho_phan_xu`, báo An để gom làm ĐX ở S07.

**Hỏi Coach:** mốc 15–20% của Day 13 là thể tích nhìn thấy (thưa điểm) hay mức che (`occluded`)? Nhóm đang hiểu `occluded = 1` khi ≥ 20% thân bị che.
