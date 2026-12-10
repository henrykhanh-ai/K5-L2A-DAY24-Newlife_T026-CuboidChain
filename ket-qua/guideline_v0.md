# Guideline v0 · Nhóm Newlife_T026 · Day 24

Người giữ: An (Guideline owner, vai B) · Chốt ở S02 (14:10–14:30), cả nhóm xác nhận · Từ sau S02 mọi thay đổi chỉ đi qua `cr_form.csv` (ĐX-xx), áp dụng khi `da_duyet`.

**Phạm vi.** 5 lớp cố định: Car, Truck, Bus, Cyclist, Pedestrian. Chỉ gán vật có tâm hộp trong bán kính ngang **50 m**. Mỗi cuboid là **Shape** của một frame (không track). **Cyclist** = xe 2 bánh **có người lái**, một hộp gồm xe + người; **Pedestrian** = người đi bộ, kể cả người dắt xe. Trục x trái, y sau, z lên; mét; yaw radian, từ +x ngược chiều kim đồng hồ. Mỗi hộp kiểm bằng Top, Side, Front và ảnh camera.

## Quy tắc (Rule ID)

| Rule ID | Chủ đề | Quy tắc | Tiêu chí đo được | Mã lỗi | Luật `checks.py` |
| --- | --- | --- | --- | --- | --- |
| R-T026-01 | Che khuất | `occluded = 1` khi ≥ 20% thân bị vật khác che (ước trên camera hoặc vùng bóng che ở Top); < 15% thì `0`; 15–20%: tạm đặt `1`, ghi `ATTRIBUTE_CHECK` ở `ghi_chu` và hỏi An. Vật bị che vẫn vẽ **trọn kích thước thật**, không co theo phần điểm thấy được. | Tỷ lệ che ước lượng; kích thước vẫn đạt R-T026-06 | E8 nhẹ; E3 nếu co hộp | R_SIZE |
| R-T026-02 | Thưa điểm | Gán khi thấy ≥ 15–20% thể tích cuboid, **hoặc** hộp có **≥ 5 điểm LiDAR** kèm camera nhận ra lớp (ghi "camera" ở `ghi_chu`). Dưới mức đó và camera không rõ: không gán, ghi `LOW_VISIBILITY`; pre-label thì xóa. Vật thưa điểm lấy kích thước theo Bảng 4.3, tâm theo cụm điểm. Hai hộp cùng một vật (BEV-IoU > 0,3): giữ hộp khớp hơn, xóa hộp còn lại. | Điểm trong hộp ≥ 5; BEV-IoU giữa hai hộp ≤ 0,3 | E5, E6 | R_PTS, R_TRUNG_HOP |
| R-T026-03 | Hướng đầu xe | Mũi tên hộp chỉ **đầu** vật. Xe chạy: theo chiều di chuyển. Xe đỗ: theo đầu xe trên camera (đèn pha/kính trước vs đèn hậu/biển sau). Cyclist: đầu xe đạp/xe máy. Pedestrian: hướng thân/hướng bước. Cạnh dài song song trục dài cụm điểm ở Top. Cờ ngược đầu của script **phải đối chiếu camera** trước khi sửa (xe làn ngược chiều là hợp lệ). | \|Δyaw\| ≤ 30° so với hướng đúng | E1: > 90° nặng; 30°–90° chính | R_HUONG_TRUC_DIEM, R_NGUOC_DAU_NHOM |
| R-T026-04 | Đáy chạm đường | Đáy hộp nằm trên hàng điểm mặt đường ở Side/Front. Sửa bằng cách kéo **cả hộp** lên/xuống, không kéo riêng cạnh đáy. | Mục tiêu \|z_đáy − z_đường\| ≤ 0,20 m; > 0,30 m là lỗi | E2 chính | R_DAY |
| R-T026-05 | Ranh giới Car/Truck | **Car**: sedan, SUV, van/minivan **chở người**. **Truck**: bán tải, xe tải, van **chở hàng**, rơ-moóc (hộp riêng). **Bus**: buýt, xe khách, minibus. Khi camera không rõ: dài > 5,3 m hoặc cao > 2,1 m ⇒ Truck; dài 3,8–5,3 m, rộng 1,7–2,1 m, cao 1,4–2,1 m ⇒ Car. | Đo dài/cao hộp đã căn đúng, so ngưỡng 5,3 m / 2,1 m | E4 chính; Pedestrian ↔ Cyclist nặng | R_LOP_THEO_KICH_THUOC |
| R-T026-06 | Kích thước và tâm | Hộp bao trọn cụm điểm vật, không ôm điểm đất/vật bên cạnh. Kích thước trong Bảng 4.3 ± 15%. Đúng kích thước mà lệch chỗ: **dời cả hộp**; hộp cắt thân vật: **nới cạnh**. | Mỗi chiều l/w/h lệch ≤ 15%; tâm lệch cụm điểm ≤ 0,3 m | E3, E7 chính | R_SIZE, R_LECH_TAM |

**Bảng 4.3, khoảng gốc** (dài × rộng × cao, m; `checks.py` nới ±15%): Car 3,8–5,3 × 1,7–2,1 × 1,4–2,1 · Truck 2,0–16,0 × 1,5–2,6 × 0,8–4,1 · Bus 10,0–18,5 × 2,5–3,1 × 3,0–3,5 (Bus VF rộng tới 2,90 m) · Cyclist 1,6–3,5 × 0,5–1,5 × 1,4–2,0 · Pedestrian 0,3–0,9 × 0,3–0,9 × 0,9–1,95.

## Mã lỗi đã chốt (E1–E8, không thêm E9/E10)

| Mã | Lỗi | Nhận ra khi | Mức | Rule |
| --- | --- | --- | --- | --- |
| E1 | Ngược đầu / sai hướng | Yaw lệch > 90° so với hướng đúng = ngược đầu (đối chiếu camera); 30°–90° = lệch hướng | nặng / chính | 03 |
| E2 | Sai đáy z | Đáy lơ lửng hoặc chìm > 0,3 m so với mặt đường | chính | 04 |
| E3 | Sai kích thước | Một chiều lệch > 15% so với vật hoặc ngoài Bảng 4.3 ± 15% | chính | 06, 01 |
| E4 | Sai lớp | Car/Truck, Bus/Truck sai / Pedestrian ↔ Cyclist | chính / nặng | 05 |
| E5 | Thiếu vật | Vật đạt R-T026-02 trong 50 m mà không có hộp | nặng ≤ 30 m; chính 30–50 m | 02 |
| E6 | Hộp ma / trùng | Không có vật thật (< 5 điểm, trùng đất, tường, cây) hoặc 2 hộp cùng vật (BEV-IoU > 0,3) | chính | 02 |
| E7 | Lệch tâm | Tâm lệch rõ khỏi cụm điểm (> 0,3 m). Khi chấm Gold: BEV-IoU trong [0,5; 0,7) | chính | 06 |
| E8 | Sai che khuất | `occluded` bật/tắt sai theo R-T026-01 | nhẹ | 01 |

## Ghi nhật ký và ca mơ hồ

- Mỗi lỗi một dòng `audit_log_r1.csv`; `muc` = nang/chinh/nhe; `nguon_loi` = T/K1/PL. `ghi_chu` bắt buộc **Rule ID + số đo + view**, ví dụ `R-T026-04: đáy cao hơn đường 0,45 m ở Side`.
- Một hộp có nhiều lỗi: mỗi mã một dòng. Không sửa theo thẩm mỹ nếu không vi phạm tiêu chí nào ở trên.
- Ca chưa đủ bằng chứng: ghi `cho_phan_xu` ở `ghi_chu`, báo An; An gom làm bằng chứng cho ĐX ở S07, không đổi quy tắc bằng miệng.
- **Câu hỏi chờ Coach (S02):** Day 13 dùng mốc 15–20% cho vật thưa điểm (thể tích nhìn thấy), còn E8 cũng nói "15–20% của Day 13" cho `occluded`. Nhóm đang hiểu: `occluded = 1` khi ≥ 20% thân bị che, vùng 15–20% đánh dấu `ATTRIBUTE_CHECK`. Đúng hay không?
