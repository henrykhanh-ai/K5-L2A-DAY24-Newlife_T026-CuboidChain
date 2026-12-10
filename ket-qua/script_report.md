# Script report · Nhóm Newlife_T026 · vòng 1

Nguồn số liệu: `ket-qua/script_eval_r1.json`, cờ chi tiết `ket-qua/flags_eval_r1.csv` (306 dòng, mỗi dòng một cặp hộp–luật, cột `khop_audit`; gộp theo snapshot, frame, hộp, mã lỗi còn 304 cờ, là số `co` dùng trong các bảng).

**Bản đo một phần.** `scripts/script_eval.py` cần đủ `r1_L<n>_T.csv` và `r1_L<n>_K1.csv` của cả 4 phần việc. Lúc đo (2026-12-10, sau khi gộp commit của B) nhóm có 7/8 snapshot nên dùng `ket-qua/script_eval_mot_phan.py`. Script này gọi lại đúng các hàm `load_checks`, `run_rules`, `ratio` của `script_eval.py`, chỉ chạy snapshot đang có và thêm bước nối id theo vị trí (xem dưới). Khi đủ snapshot, chạy lại **cùng script này**; nó tự lấy cả 8 snapshot:

```powershell
.\.venv\Scripts\python.exe ket-qua/script_eval_mot_phan.py . "<DATA_VF>"
```

Không dùng thẳng `scripts/script_eval.py`: script đó chỉ khớp `box_id` nguyên bản nên bỏ 15 dòng audit lượt 2 của L1 (id máy K1) ra ngoài mẫu. Phép nối id hiện khớp 18 dòng (15 dòng L1 lượt 2 và 3 dòng L4 lượt 3 dùng id máy K2); bỏ bước này thì các dòng đó rơi khỏi mẫu dù `checks.py` không đổi.

Snapshot đã chạy (`snapshot_da_chay`): `r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L2_T.csv`, `r1_L3_T.csv`, `r1_L3_K1.csv`, `r1_L4_T.csv`, `r1_L4_K1.csv`. Chưa có: `r1_L2_K1.csv`. **Nhật ký vòng 1 chưa có dòng lượt 2 của L2 và L3** (nhật ký K1 của C cho L2 và của D cho L3, 87 dòng, chưa gộp), nên 129 cờ trên `r1_L2_T.csv` và `r1_L3_T.csv` chưa có dòng audit nào để khớp; precision tối thiểu vì vậy đang bị kéo thấp. Không đo trên `r1_*_K2.csv` vì lỗi trong nhật ký đã được sửa ở đó.

**Nối id theo vị trí.** Nhóm chuyền bằng snapshot CSV, mỗi máy CVAT cấp id mới (session.md, mục Thay đổi). Dòng audit lượt 2 của L1 ghi id trên máy K1 (217xx), còn `r1_L1_T.csv` dùng id máy tác giả (62xx–63xx). Script tìm hộp có id đó trong snapshot sau lượt (K1 cho lượt 2, K2 cho lượt 3), rồi lấy hộp gần tâm nhất cùng frame trong snapshot trước lượt, chỉ nhận nếu cách ≤ 1,0 m. E5 không nối vì không có hộp trước lượt. Đã nối 18 dòng, khoảng cách 0,00–0,33 m, danh sách trong `noi_id_theo_vi_tri` của JSON.

checks.py: 8 luật (3 luật mẫu R_DAY, R_SIZE, R_PTS + 5 luật nhóm R_TRUNG_HOP, R_HUONG_TRUC_DIEM, R_NGUOC_DAU_NHOM, R_LECH_TAM, R_LOP_THEO_KICH_THUOC). Mã ĐX đã áp vào ngưỡng: chưa có. ĐX-01…04 đã `da_duyet` và vào guideline v1 nhưng chưa áp vào ngưỡng của `checks.py`.

## 1. Tổng

| Chỉ số | Tử số | Mẫu số | Giá trị |
|---|---|---|---|
| Recall (cờ khớp / lỗi audit đo được) | `khop` = 12 | `audit_so_duoc` = 46 | 0,261 |
| Precision tối thiểu (cờ khớp / tổng cờ) | `khop` = 12 | `co` = 304 | 0,039 |

Lỗi audit ngoài mẫu (`audit_ngoai_mau`): E5: 10 (không có hộp trong snapshot trước lượt). Các dòng này không vào mẫu số recall.

## 2. Theo mã lỗi (`theo_ma_loi`)

| Mã | Lỗi audit | Cờ | Khớp | Recall = khớp/audit | Precision tối thiểu = khớp/cờ | Ghi chú |
|---|---|---|---|---|---|---|
| E1 | 3 | 71 | 0 | 0/3 = 0,000 | 0/71 = 0,000 | Không bắt được ca ngược đầu nào (mục 7) |
| E2 | 10 | 84 | 7 | 7/10 = 0,700 | 7/84 = 0,083 | Luật mạnh nhất về recall |
| E3 | 9 | 17 | 2 | 2/9 = 0,222 | 2/17 = 0,118 | Lỗi E3 trong audit lệch 16–28%, sát ngưỡng nới ±15% |
| E4 | 4 | 12 | 2 | 2/4 = 0,500 | 2/12 = 0,167 | Bỏ lọt 2 ca Pedestrian ↔ Cyclist (7606, 7881 ở L3): luật chỉ xét Car/Truck/Bus |
| E5 | 0 trong mẫu | 0 | 0 | null | null | Script không gán hộp mới nên không bắt E5; 10 dòng E5 nằm ngoài mẫu |
| E6 | 11 | 1 | 1 | 1/11 = 0,091 | 1/1 = 1,000 |  |
| E7 | 1 | 119 | 0 | 0/1 = 0,000 | 0/119 = 0,000 | Luật nhiễu nhất (mục 4) |
| E8 | 8 | 0 | 0 | 0/8 = 0,000 | null | Không có luật cho E8 (occluded cần camera) |

## 3. Theo luật (`theo_luat`)

| Luật | Mã | Cờ | Khớp | Precision tối thiểu | Nhận xét |
|---|---|---|---|---|---|
| R_DAY | E2 | 84 | 7 | 0,083 | Bắt 5/5 lỗi đáy mà K2 sửa ở L3 (7862, 7877, 7906, 7909, 7936), 6283 của L1 và 7309 của L4. 77 cờ không khớp, trong đó phần trên `r1_L2_T`/`r1_L3_T` chưa có nhật ký lượt 2 để đối chiếu; cần mở BEV trước khi gọi là cờ nhầm |
| R_SIZE | E3 | 17 | 2 | 0,118 | 7384 (L4) cờ cả E3 lẫn E4; audit ghi E4 nên cờ E3 tính là không khớp. Khớp 6367 (h 1,10 m, tác giả hạ chiều cao) và 7351 (dòng E3 lượt 3 của B, hộp 21800 máy K2) |
| R_PTS | E6 | 1 | 1 | 1,000 | Chỉ 1 cờ nhưng đúng (6383, hộp pre-label không có vật). Bỏ lọt 10/11 E6: hộp ma ở L1 nằm sát gốc tọa độ (điểm của chính xe ego) nên vẫn đủ ≥ 5 điểm |
| R_TRUNG_HOP | E6 | 0 | 0 | null | Không có cờ; nhật ký vòng 1 có 1 dòng hộp trùng (7386, L4) nhưng hai hộp cách nhau 3,6 m nên BEV-IoU = 0 |
| R_HUONG_TRUC_DIEM | E1 | 27 | 0 | 0,000 | Chưa khớp dòng audit nào. Chưa mở BEV |
| R_NGUOC_DAU_NHOM | E1 | 46 | 0 | 0,000 | Cờ nhầm có căn cứ ở đường hai chiều (ví dụ nhầm 2) |
| R_LECH_TAM | E7 | 119 | 0 | 0,000 | 0 khớp audit. 2 ca đã mở BEV là cờ nhầm do LiDAR chỉ thấy mặt gần (ví dụ nhầm 1); 117 cờ còn lại chưa mở |
| R_LOP_THEO_KICH_THUOC | E4 | 12 | 2 | 0,167 | Bắt đúng 7384 và 7388 (Car → Truck, L4). Cờ 21717/6387 (L1, s02f43) rơi đúng hộp K2 sửa nhưng sai mã (K2 ghi E1, E7) |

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

Precision so với nhật ký người. Người cũng bỏ sót lỗi, nên cờ không khớp nhật ký vẫn có thể là lỗi thật. Precision thật ≥ precision tối thiểu. Số cờ không khớp đã mở BEV: 2/292, cả 2 là cờ nhầm (mục 4). 290 cờ còn lại chưa mở. Ưu tiên mở cờ R_DAY ở L4 trước vòng 2.

## 6. Cách kiểm lại luật do AI gợi ý

1. Đọc code luật: mỗi luật ≤ 20 dòng, ngưỡng là hằng số đầu file có ghi nguồn (mục 8.1 hoặc mã ĐX).
2. Chạy ca tự tạo: `.\.venv\Scripts\python.exe -m pytest tests/test_checks_nhom.py -v`.
3. Mở cờ không khớp audit bằng `scripts/bev_viz.py` và đối chiếu camera trên CVAT trước khi kết luận.
4. Chỉ đổi ngưỡng theo ĐX đã được Coach duyệt; ghi mã ĐX cạnh hằng số và trong changelog.

## 7. Kết luận (mỗi câu có số)

- **Luật bắt tốt nhất:** R_DAY, recall E2 7/10, precision tối thiểu 7/84. R_PTS chính xác (1/1) nhưng chỉ bắt 1/11 E6.
- **Luật có nhiều cờ không khớp audit nhất:** R_LECH_TAM, 119 cờ, 0 khớp, chiếm 39% tổng cờ. Chưa kết luận cả 119 là cờ nhầm vì mới mở BEV 2 ca. Cả 2 ca (7323, 7341) chỉ có điểm ở mặt gần, và tâm cụm lệch 0,43–0,69 m theo chiều dài. Đây là một cơ chế gây cờ nhầm; chưa đối chiếu camera.
- **Lỗi nặng bị bỏ lọt:** 0/3 E1. Hộp 6297 (L1, s02f05, ngược 180°) chỉ có 1 xe lân cận trong 15 m (luật cần ≥ 2). R_HUONG_TRUC_DIEM tính modulo 180° nên không phân biệt đầu/đuôi.
- **Đề xuất cho vòng 2** (ĐX-01…04 đã duyệt ở guideline v1 nhưng chưa áp vào `checks.py`; dưới đây là đề xuất, chưa sửa ngưỡng):
  1. R_LECH_TAM chỉ đo trục rộng, hoặc đòi điểm phủ ≥ 90% chiều dài mới đo trục dài. Mục tiêu: giảm 119 cờ mà vẫn giữ ca thử "lệch dọc 0,8 m".
  2. R_NGUOC_DAU_NHOM chỉ lấy xe cùng làn (lệch ngang theo trục yaw ≤ 2 m) thay vì mọi xe trong bán kính 15 m.
  3. R_PTS cờ hộp có tâm trong 2 m quanh gốc tọa độ để người kiểm xác nhận xe ego, theo ĐX-02 đã duyệt (không xóa tự động; 4 dòng E6 nguồn PL ở L1).
