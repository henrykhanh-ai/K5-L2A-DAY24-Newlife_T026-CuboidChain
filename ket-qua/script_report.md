# Script report · Nhóm Newlife_T026 · vòng 1

Nguồn số liệu: `ket-qua/script_eval_r1.json`, cờ chi tiết `ket-qua/flags_eval_r1.csv` (348 dòng, mỗi dòng một cặp hộp–luật, cột `khop_audit`; gộp theo snapshot, frame, hộp, mã lỗi còn 345 cờ, là số `co` dùng trong các bảng). Nhật ký: `ket-qua/audit_log_r1.csv` bản chốt của C, 153 dòng, 8/8 lượt kiểm (commit fbc749c).

**Đủ 8/8 snapshot** (đo lại 2026-12-10 sau commit 55faaa9). Số chính trong báo cáo lấy từ `ket-qua/script_eval_mot_phan.py`. Script này gọi lại đúng các hàm `load_checks`, `run_rules`, `ratio` của `scripts/script_eval.py` và thêm bước nối id theo vị trí (xem dưới):

```powershell
.\.venv\Scripts\python.exe ket-qua/script_eval_mot_phan.py . "<DATA_VF>"
```

Đối chiếu với script chuẩn trên cùng dữ liệu (`scripts/script_eval.py --round 1 ket-qua/checks.py ket-qua/audit_log_r1.csv`): recall 9/111 = 0,081, precision tối thiểu 9/345 = 0,026, 42 dòng ngoài mẫu. Script chuẩn chỉ khớp `box_id` nguyên bản nên 18 dòng ghi id máy người kiểm (15 dòng L1 lượt 2, 3 dòng L4 lượt 3) rơi khỏi mẫu, mất 3 cờ khớp (6283/E2, 6367/E3, 7351/E3) dù `checks.py` không đổi.

Snapshot đã chạy (`snapshot_da_chay`): `r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L2_T.csv`, `r1_L2_K1.csv`, `r1_L3_T.csv`, `r1_L3_K1.csv`, `r1_L4_T.csv`, `r1_L4_K1.csv`. `r1_L2_K1.csv` giống hệt `r1_L2_T.csv` (cùng SHA 29575413…, nhật ký L2 lượt 2 có 0 dòng), nên 41 cờ của L2 được đếm hai lần, một lần trên mỗi bản. Không đo trên `r1_*_K2.csv` vì lỗi trong nhật ký đã được sửa ở đó.

**Nối id theo vị trí.** Nhóm chuyền bằng snapshot CSV, mỗi máy CVAT cấp id mới (session.md, mục Thay đổi). Dòng audit lượt 2 của L1 ghi id trên máy K1 (217xx), còn `r1_L1_T.csv` dùng id máy tác giả (62xx–63xx). Script tìm hộp có id đó trong snapshot sau lượt (K1 cho lượt 2, K2 cho lượt 3), rồi lấy hộp gần tâm nhất cùng frame trong snapshot trước lượt, chỉ nhận nếu cách ≤ 1,0 m. E5 không nối vì không có hộp trước lượt. Đã nối 18 dòng, khoảng cách 0,00–0,33 m, danh sách trong `noi_id_theo_vi_tri` của JSON. Mọi dòng audit không phải E5 đều tìm được hộp trong snapshot trước lượt.

checks.py: 8 luật (3 luật mẫu R_DAY, R_SIZE, R_PTS + 5 luật nhóm R_TRUNG_HOP, R_HUONG_TRUC_DIEM, R_NGUOC_DAU_NHOM, R_LECH_TAM, R_LOP_THEO_KICH_THUOC). Mã ĐX đã áp vào ngưỡng: chưa có. ĐX-01…04 đã `da_duyet` và vào guideline v1 nhưng chưa áp vào ngưỡng của `checks.py`.

## 1. Tổng

| Chỉ số | Tử số | Mẫu số | Giá trị |
|---|---|---|---|
| Recall (cờ khớp / lỗi audit đo được) | `khop` = 12 | `audit_so_duoc` = 129 | 0,093 |
| Precision tối thiểu (cờ khớp / tổng cờ) | `khop` = 12 | `co` = 345 | 0,035 |

Lỗi audit ngoài mẫu (`audit_ngoai_mau`): E5: 24 (không có hộp trong snapshot trước lượt). Các dòng này không vào mẫu số recall. Recall giảm từ 0,261 (46 dòng, trước khi có nhật ký L2/L3 lượt 2) xuống 0,093 chủ yếu vì 60 dòng E6 của L3 lượt 2 (mục 3, R_PTS).

## 2. Theo mã lỗi (`theo_ma_loi`)

| Mã | Lỗi audit | Cờ | Khớp | Recall = khớp/audit | Precision tối thiểu = khớp/cờ | Ghi chú |
|---|---|---|---|---|---|---|
| E1 | 7 | 82 | 0 | 0/7 = 0,000 | 0/82 = 0,000 | Không bắt được ca ngược đầu nào (mục 7) |
| E2 | 10 | 94 | 7 | 7/10 = 0,700 | 7/94 = 0,074 | Luật mạnh nhất về recall |
| E3 | 11 | 21 | 2 | 2/11 = 0,182 | 2/21 = 0,095 | 8/11 dòng E3 ghi mức lệch, đều 16–28%, sát ngưỡng nới ±15% |
| E4 | 4 | 13 | 2 | 2/4 = 0,500 | 2/13 = 0,154 | Bỏ lọt 2 ca Pedestrian ↔ Cyclist (7606, 7881 ở L3): luật chỉ xét Car/Truck/Bus |
| E5 | 0 trong mẫu | 0 | 0 | null | null | Script không gán hộp mới nên không bắt E5; 24 dòng E5 nằm ngoài mẫu |
| E6 | 71 | 1 | 1 | 1/71 = 0,014 | 1/1 = 1,000 | 60/71 dòng là hộp K1 xóa ở L3; cả 60 hộp có ≥ 5 điểm trong hộp nên R_PTS không cờ |
| E7 | 2 | 134 | 0 | 0/2 = 0,000 | 0/134 = 0,000 | Luật nhiễu nhất (mục 4) |
| E8 | 24 | 0 | 0 | 0/24 = 0,000 | null | Không có luật cho E8 (occluded cần camera) |

## 3. Theo luật (`theo_luat`)

| Luật | Mã | Cờ | Khớp | Precision tối thiểu | Nhận xét |
|---|---|---|---|---|---|
| R_DAY | E2 | 94 | 7 | 0,074 | Bắt 5/5 lỗi đáy mà K2 sửa ở L3 (7862, 7877, 7906, 7909, 7936), 6283 của L1 và 7309 của L4. 87 cờ không khớp, nhiều nhất ở `r1_L3_T` (38 cờ) dù D đã ghi 85 dòng lượt 2 ở L3 mà không có dòng E2 nào; cần mở BEV trước khi gọi là cờ nhầm |
| R_SIZE | E3 | 21 | 2 | 0,095 | 7384 (L4) cờ cả E3 lẫn E4; audit ghi E4 nên cờ E3 tính là không khớp. Khớp 6367 (h 1,10 m, tác giả hạ chiều cao) và 7351 (dòng E3 lượt 3 của B, hộp 21800 máy K2) |
| R_PTS | E6 | 1 | 1 | 1,000 | Chỉ 1 cờ nhưng đúng (6383, hộp pre-label không có vật). Bỏ lọt 70/71 E6: hộp ma ở L1 nằm sát gốc tọa độ (điểm của chính xe ego), còn 60 hộp K1 xóa ở L3 đều có ≥ 5 điểm trong hộp. Số 60 là số dòng E6 dùng tính recall, chưa phải số hộp ma đã xác minh: K2 soát (`local/nhat_ky/soat_xoa_L3_K2.csv`) thấy 43 hộp xóa đúng trên camera (cây, bồn hoa, hàng rào, cột), 6 hộp không gán theo [R-T026-02], 3 hộp là điểm xe ego, 4 hộp còn nghi; 4 hộp còn lại có vật thật ở gần nhưng hộp không bao đúng vật, K2 ghi riêng: 7944 (E5, K1 xóa mà không vẽ lại), 7945 (K1 vẽ lại thành 7606 nhưng sai lớp, E4), 7879 (đã có hộp 7881 phủ, E4 lớp), 7885 (người sau hàng rào, E5 đang chờ phân xử) |
| R_TRUNG_HOP | E6 | 0 | 0 | null | Không có cờ; nhật ký vòng 1 có 1 dòng hộp trùng (7386, L4) nhưng hai hộp cách nhau 3,6 m nên BEV-IoU = 0 |
| R_HUONG_TRUC_DIEM | E1 | 31 | 0 | 0,000 | Chưa khớp dòng audit nào. Chưa mở BEV |
| R_NGUOC_DAU_NHOM | E1 | 54 | 0 | 0,000 | Cờ nhầm có căn cứ ở đường hai chiều (ví dụ nhầm 2) |
| R_LECH_TAM | E7 | 134 | 0 | 0,000 | 0 khớp audit. 2 ca đã mở BEV là cờ nhầm do LiDAR chỉ thấy mặt gần (ví dụ nhầm 1); 132 cờ còn lại chưa mở |
| R_LOP_THEO_KICH_THUOC | E4 | 13 | 2 | 0,154 | Bắt đúng 7384 và 7388 (Car → Truck, L4). Cờ 21717/6387 (L1, s02f43) rơi đúng hộp K2 sửa nhưng sai mã (K2 ghi E1, E7) |

## 4. Ví dụ trong dữ liệu (ảnh BEV ở `ket-qua/bev/`, không commit)

**Cờ đúng**

| # | Snapshot | Frame | box_id | Luật → mã | Dòng audit khớp | Đối chiếu |
|---|---|---|---|---|---|---|
| 1 | r1_L3_K1 | s02f13 | 7877 | R_DAY → E2 | L3 lượt 3, E2 | Đáy hộp cao hơn mặt đường 0,74 m; K2 hạ z 0,40 → −0,35 |
| 2 | r1_L4_T | s04f19 | 7384 | R_LOP_THEO_KICH_THUOC → E4 | L4 lượt 2, E4 | Car 6,49×2,62×2,65 m chỉ khớp dải Truck; K1 đổi sang Truck |
| 3 | r1_L1_T | s02f05 | 6383 | R_PTS → E6 | L1 lượt 2, E6 | Hộp pre-label không có vật thật; K1 xóa |

**Cờ nhầm** (đã mở BEV bằng `scripts/bev_viz.py`)

| # | Snapshot | Frame | box_id | Luật → mã | Vì sao nhầm (đo được) |
|---|---|---|---|---|---|
| 1 | r1_L4_T | s04f06 | 7323 | R_LECH_TAM → E7 | Car 3,93×1,73×1,49 m cách 14,7 m, 735 điểm. BEV: điểm chỉ phủ đầu xe gần cảm biến, đuôi khuất. Hộp đúng cỡ Car và mép gần khớp cụm điểm ở BEV (chưa đối chiếu camera); tâm cụm (min+max)/2 lệch 0,43 m theo chiều dài chỉ vì thiếu điểm phía xa. Cùng kiểu: 7341 (s04f19, lệch 0,69 m) |
| 2 | r1_L3_K1 | s02f53 | 7908 | R_NGUOC_DAU_NHOM → E1 | Yaw 273°, 3 xe trong 15 m ở 91–92° nhưng nằm làn bên (x ≈ 4,6–5,6 m), còn 7908 ở làn x ≈ 0,9 m. K2 xác nhận làn này chạy 270° (đối chiếu 7889 ở s02f50) và giữ nguyên 7908. Luật đếm đa số trong bán kính 15 m nên trộn hai chiều đường |

Ca tự tạo: `tests/test_checks_nhom.py`, 22 ca, `22 passed` (chạy lại 2026-12-10), bảng ở `local/ca_thu_luat.md`. Mỗi luật nhóm có ca sai phải cờ và ca đúng không cờ.

## 5. Precision là cận dưới

Precision so với nhật ký người. Người cũng bỏ sót lỗi, nên cờ không khớp nhật ký vẫn có thể là lỗi thật. Precision thật ≥ precision tối thiểu. Số cờ không khớp đã mở BEV: 2/333, cả 2 là cờ nhầm (mục 4). 331 cờ còn lại chưa mở. Ưu tiên mở 38 cờ R_DAY trên `r1_L3_T` trước vòng 2.

## 6. Cách kiểm lại luật do AI gợi ý

1. Đọc code luật: mỗi luật ≤ 20 dòng, ngưỡng là hằng số đầu file có ghi nguồn (mục 8.1 hoặc mã ĐX).
2. Chạy ca tự tạo: `.\.venv\Scripts\python.exe -m pytest tests/test_checks_nhom.py -v`.
3. Mở cờ không khớp audit bằng `scripts/bev_viz.py` và đối chiếu camera trên CVAT trước khi kết luận.
4. Chỉ đổi ngưỡng theo ĐX đã được Coach duyệt; ghi mã ĐX cạnh hằng số và trong changelog.

## 7. Kết luận (mỗi câu có số)

- **Luật bắt tốt nhất:** R_DAY, recall E2 7/10, precision tối thiểu 7/94. R_PTS chính xác (1/1) nhưng chỉ bắt 1/71 E6.
- **Luật có nhiều cờ không khớp audit nhất:** R_LECH_TAM, 134 cờ, 0 khớp, chiếm 39% tổng cờ. Chưa kết luận cả 134 là cờ nhầm vì mới mở BEV 2 ca. Cả 2 ca (7323, 7341) chỉ có điểm ở mặt gần, và tâm cụm lệch 0,43–0,69 m theo chiều dài. Đây là một cơ chế gây cờ nhầm; chưa đối chiếu camera.
- **Lỗi bị bỏ lọt nhiều nhất:** E6 hộp ma, 70/71, vì luật duy nhất cho hộp ma (R_PTS) chỉ xét số điểm. E1: 0/7. Hộp 6297 (L1, s02f05, ngược 180°) chỉ có 1 xe lân cận trong 15 m (luật cần ≥ 2). R_HUONG_TRUC_DIEM tính modulo 180° nên không phân biệt đầu/đuôi.
- **Đề xuất cho vòng 2** (ĐX-01…04 đã duyệt ở guideline v1 nhưng chưa áp vào `checks.py`; dưới đây là đề xuất, chưa sửa ngưỡng):
  1. R_LECH_TAM chỉ đo trục rộng, hoặc đòi điểm phủ ≥ 90% chiều dài mới đo trục dài. Mục tiêu: giảm 134 cờ mà vẫn giữ ca thử "lệch dọc 0,8 m".
  2. R_NGUOC_DAU_NHOM chỉ lấy xe cùng làn (lệch ngang theo trục yaw ≤ 2 m) thay vì mọi xe trong bán kính 15 m.
  3. R_PTS cờ hộp có tâm trong 2 m quanh gốc tọa độ để người kiểm xác nhận xe ego, theo ĐX-02 đã duyệt (không xóa tự động; 4 dòng E6 nguồn PL ở L1).
  4. Thêm luật cờ hộp mà cụm điểm bên trong không giống lớp (ví dụ hộp Car có cụm điểm thấp, dẹt), để người kiểm mở camera; ở L3, 43/60 hộp K1 xóa được K2 xác nhận trên camera là cây, bồn hoa, hàng rào, cột. Cần đo trên 43 hộp này và trên hộp xe thật trước khi chốt ngưỡng.

## 8. Vòng 2: luật mới, cổng QC và đo lại

Nguồn: `ket-qua/script_eval_r2.json`, `ket-qua/flags_eval_r2.csv` (chạy `ket-qua/script_eval_mot_phan.py . "<DATA_VF>" 2`, cùng logic nối id theo vị trí như vòng 1; 19 dòng được nối, khoảng cách ≤ 1,0 m). Nhật ký `ket-qua/audit_log_r2.csv`, 41 dòng, 8/8 lượt. Lịch `ket-qua/schedule_r2.csv`.

### 8.1 Luật mới R_XE_EGO (ĐX-02)

`checks.py` thêm `rule_xe_ego`: hộp Car/Truck/Bus có tâm cách gốc tọa độ ≤ `EGO_BAN_KINH` = 2,0 m thì cờ E6 để người kiểm xác nhận trên Top rồi xóa (hằng số ghi mã ĐX-02, guideline v1 [R-T026-02]). Đề xuất 3 ở mục 7 được làm thành luật riêng thay vì sửa R_PTS, để R_PTS mẫu giữ nguyên. Ca tự tạo (`tests/test_checks_nhom.py`, lớp `XeEgo`, 3 ca): hộp Car 0,9 m có cụm điểm đặc phải cờ; xe làn bên cách 3 m và người đứng cách 1,5 m không cờ. Toàn bộ test: `45 passed`.

| Đo trên | Cờ R_XE_EGO | Khớp audit | Ghi chú |
|---|---|---|---|
| Vòng 1, chạy lại `scripts/script_eval.py --round 1` với checks.py mới | 5 | 5 | Precision 5/5 = 1,00. Recall E6 tăng từ 1/71 lên 6/71 (script chuẩn, chỉ khớp id). Số ở mục 1–7 giữ nguyên là số đo bằng checks.py vòng 1 |
| Vòng 2, 8 snapshot T/K1 | 0 | 0 | Không còn hộp nào sát gốc: ĐX-02 đã áp dụng khi gán vòng 2 |

### 8.2 Cổng QC trước khi chuyền (checks.py trên bản vừa lưu)

| Snapshot chuyền đi | Số hộp | Cờ | Hộp bị cờ | R_DAY | R_SIZE | R_LOP | E1 (2 luật) | R_LECH_TAM |
|---|---|---|---|---|---|---|---|---|
| r2_L1_T | 54 | 17 | 15 | 2 | 1 | 0 | 6 | 8 |
| r2_L1_K1 | 55 | 18 | 16 | 3 | 1 | 0 | 6 | 8 |
| r2_L2_T | 79 | 41 | 35 | 8 | 3 | 1 | 12 | 17 |
| r2_L2_K1 | 79 | 41 | 35 | 8 | 3 | 1 | 12 | 17 |
| r2_L3_T | 76 | 32 | 25 | 4 | 0 | 0 | 11 | 17 |
| r2_L3_K1 | 76 | 32 | 26 | 3 | 1 | 0 | 11 | 17 |
| r2_L4_T | 77 | 35 | 32 | 6 | 1 | 1 | 11 | 16 |
| r2_L4_K1 | 77 | 33 | 31 | 5 | 1 | 1 | 11 | 15 |

Mật độ cờ trên bản trước lượt: vòng 1 345 cờ / 617 hộp = 5,6 cờ trên 10 hộp; vòng 2 245 / 573 = 4,3 cờ trên 10 hộp. Cờ đã xử lý và lý do giữ lại ghi ở `member_report_v1.md`, mục "Cổng QC vòng 2": hai lô tác giả L3 và K2 L2 có 73 cờ, 55 PASS kèm căn cứ, 1 lỗi xác nhận (8288 Car → Truck), 17 còn PENDING_REVIEW. Sáu lô còn lại chưa có bảng xử lý cờ.

### 8.3 Đo lại so với nhật ký vòng 2

| Chỉ số | Tử số | Mẫu số | Giá trị |
|---|---|---|---|
| Recall | `khop` = 7 | `audit_so_duoc` = 34 | 0,206 |
| Precision tối thiểu | `khop` = 7 | `co` = 245 | 0,029 |

Ngoài mẫu 7 dòng: E5 5 (không có hộp trước lượt), E3 1, E7 1 (không tìm được hộp trong vòng 1,0 m). Script chuẩn `scripts/script_eval.py --round 2 --schedule ket-qua/schedule_r2.csv` chỉ khớp id nguyên bản: 7/15 = 0,467, 7/245 = 0,029.

| Mã | Lỗi audit | Cờ | Khớp | Recall | Precision tối thiểu |
|---|---|---|---|---|---|
| E1 | 2 | 76 | 0 | 0/2 | 0/76 |
| E2 | 8 | 39 | 6 | 6/8 = 0,750 | 6/39 = 0,154 |
| E3 | 7 | 11 | 1 | 1/7 = 0,143 | 1/11 = 0,091 |
| E4 | 2 | 4 | 0 | 0/2 | 0/4 |
| E6 | 5 | 0 | 0 | 0/5 | null (0 cờ) |
| E7 | 3 | 115 | 0 | 0/3 | 0/115 |
| E8 | 7 | 0 | 0 | 0/7 | null (chưa có luật) |

### 8.4 Kết luận vòng 2 (mỗi câu có số)

- R_DAY vẫn là luật tốt nhất: recall E2 6/8 ở vòng 2 (7/10 ở vòng 1), precision tối thiểu tăng từ 7/94 lên 6/39.
- R_XE_EGO bắt đủ 5/5 hộp xe ego của vòng 1 với 0 cờ nhầm; ở vòng 2 không còn ca nào để bắt.
- R_LECH_TAM và hai luật E1 vẫn là nguồn cờ không khớp chính: 115 + 80 = 195/245 cờ (80%), 0 khớp. Đề xuất 1 và 2 ở mục 7 chưa làm vì cần ĐX được duyệt trước khi đổi ngưỡng.
- Recall vòng 1 và vòng 2 không so trực tiếp được: mẫu số khác (129 so với 34 dòng), phân vai K1/K2 đổi chỗ và guideline v1 đã áp 4 ĐX (DX-01…04).
