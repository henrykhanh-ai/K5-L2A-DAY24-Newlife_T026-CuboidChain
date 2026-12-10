# Báo cáo điểm yếu v1 · Nhóm Newlife_T026

> Vòng 1 đã khóa ở commit `7309a14`. Vòng 2 có hồ sơ đủ 8/8 lượt kiểm, gồm lượt L2 K1 báo 0 lỗi.

## Phạm vi nhiệm vụ của C
- Tác giả L3: vòng 1 dùng bản T 124 cuboid (bản REV2 70 cuboid chỉ là ứng viên). Có dùng công cụ và AI hỗ trợ khi gán.
- K1 L2: kiểm 6/6 frame, 77 cuboid, báo 0 lỗi; K2 tìm thấy 12 lỗi.
- K2 L1: 54 cuboid, ghi 3 lỗi; tác giả A đã nghiệm thu.
- Audit: thu, kiểm, gộp nhật ký; quản lý phiên bản; góp ý S07.

## Phương pháp Audit
- Lưu nguyên bản kèm SHA256; bản bị thay đánh dấu SUPERSEDED, không xóa.
- Kiểm cột, mã, mức, nguồn, vai theo lịch và trùng dòng trước khi gộp.
- Đối chiếu nhật ký với snapshot theo ID, hoặc theo frame và hình học khi ID đổi.
- AI (Claude Code) hỗ trợ chạy kiểm, đối chiếu và soạn bảng.



## Kết quả vòng 1
| E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
|---|---|---|---|---|---|---|---|---|
| 7 | 10 | 11 | 4 | 24 | 71 | 2 | 24 | 153 |

Mức: nặng 22, chính 107, nhẹ 24. Nguồn: T 90, PL 60, K1 3.

Đủ nhật ký 8/8 lượt (L2 K1 là lượt 0 lỗi, có snapshot).

| Phần | Lượt 2 (K1) | Lượt 3 (K2) | Tổng |
|---|---|---|---|
| L1 (tác giả A) | 33 | 3 | 36 |
| L2 (tác giả B) | 0 | 12 | 12 |
| L3 (tác giả C) | 85 | 12 | 97 |
| L4 (tác giả D) | 5 | 3 | 8 |

| Mức độ chắc chắn | Số dòng |
|---|---|
| Dòng nhật ký đã tiếp nhận | 153 |
| Dòng đối chiếu được với snapshot | 153 |
| Dòng được xác nhận đúng (đối chiếu Gold) | PENDING_COACH |
| Dòng ghi cho_phan_xu | 5 |
| Dòng chờ xác nhận nội dung (21825) | 1 |
| Dòng ghi nguồn khác dữ liệu r0/T (kiểm theo thuộc tính) | 17 |
| Dòng ghi lỗi nhưng chưa sửa (da_sua=khong) | 4 |

## Nguồn lỗi và lỗi bỏ lọt
### Bảng 1 · Mã lỗi × tác giả (nguồn T)
| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
|---|---|---|---|---|---|---|---|---|---|
| A | 1 | 3 | 1 | 0 | 8 | 5 | 1 | 1 | 20 |
| B | 2 | 0 | 1 | 0 | 2 | 0 | 0 | 7 | 12 |
| C | 1 | 2 | 2 | 0 | 13 | 25 | 1 | 7 | 51 |
| D | 0 | 0 | 2 | 2 | 0 | 1 | 0 | 1 | 6 |

### Bảng 2 · Bỏ lọt × người kiểm
| Người kiểm (K1) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Gây thêm |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 3 | 0 |
| B | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 1 |
| C | 2 | 0 | 1 | 0 | 2 | 0 | 0 | 7 | 12 | 0 |
| D | 1 | 5 | 2 | 1 | 1 | 0 | 0 | 0 | 10 | 2 |

## Đã loại theo xác nhận của A
- 7915 (E6) và 7605 (E5): cùng một hộp đổi ID.

## Trường hợp phân xử: hộp 21717 (L1)
- K1 đổi occluded 0 → 1 và ghi E8 nguồn T; K2 trả về 0 và ghi E8 nguồn K1.
- B xem lại camera, A và B thống nhất 0 đúng; B bỏ dòng E8 nguồn T. Dẫn tới DX-01.

## Kết luận định lượng (vòng 1, 8/8 lượt)
1. E6, E5, E8 chiếm 119/153 dòng (78%): E6 71, E5 24, E8 24.
2. Lượt 3 ghi 30 dòng: 27 lỗi K1 bỏ lọt (T 22, PL 5) và 3 lỗi do K1 gây ra.
3. L3 chiếm 97/153 dòng (63%). A báo đã soát 61 hộp K1 xóa; trong đó K2 ghi 1 hộp bị xóa nhầm có bằng chứng camera (7944); hộp 7945 bị K1 thay bằng hộp sai lớp (7606).

## Đóng góp của C ở S07 (đổi quy tắc)
Cả bốn đề xuất do B đưa ra, đã được nhóm duyệt (cr_form, người duyệt B) và ban hành trong guideline v1.

| ĐX | Đề xuất ban đầu | Góp ý của C | Bản được duyệt |
|---|---|---|---|
| DX-01 | 15–20% che: giữ giá trị tác giả, ATTRIBUTE_CHECK | Đồng ý giữ giá trị tác giả; thêm phân xử khi chưa thống nhất | có thêm cho_phan_xu |
| DX-02 | Hộp trong 2 m quanh gốc xóa luôn, không cần soi | Phản đối tự động xóa khi chưa xác nhận là xe thu dữ liệu | xác nhận trên Top rồi mới xóa |
| DX-03 | Camera bị che thì không gán dù ≥ 5 điểm | Phản đối bỏ vật chỉ vì camera bị che; chuyển phân xử | ≥ 5 điểm không tự bỏ, LOW_VISIBILITY, phân xử |
| DX-04 | Chiều trong khoảng SIZES thì không coi là E3 | Thống nhất mẫu số 15%; không dùng SIZES để miễn E3 | đúng theo góp ý |

Chưa có Gold để đánh giá mức cải thiện của guideline v1.

## Bài học từ 12 lỗi bỏ lọt ở K1 L2
C kiểm L2 vòng 1 và báo 0 lỗi; K2 sau đó ghi 12 lỗi (E8 7, E1 2, E5 2, E3 1). Bài học: kiểm `occluded` bằng camera cho từng hộp, đối chiếu hướng đầu xe trên camera, và có một lượt riêng tìm vật thiếu.

## Kiểm soát phiên bản
- Mỗi file nhận và giao có SHA256 trong manifest; bản bị thay giữ lại và đánh dấu SUPERSEDED.
- Đã bắt được: bản K1 L4 xuất nhầm, bản L3 REV2 không được dùng hồi tố, hai bản nhật ký L1/L4 bị thay.
- Hai dòng đổi ID (7915 E6, 7605 E5) được loại theo xác nhận của A vì hình học giống hệt; Audit từ 155 còn 153 dòng.

## Quy trình kiểm ở vòng 2
- K1 L1: kiểm đủ 6 frame, đo trên point cloud và đối chiếu camera cho các hộp ghi lỗi; có AI hỗ trợ, sửa lưu qua API.
- Tác giả L3: 76 → 76 cuboid, đổi lớp 1 hộp; hai việc còn treo từ vòng 1 chưa xử lý; 32 cờ QC: 25 PASS, 7 chưa xác minh.
- K2 L2: C kiểm đủ 6 frame, bàn giao 0 lỗi. Sau kiểm chéo của Khánh, đính chính thành 1 E4 chính, nguồn T, E8 = 0.
- Kế hoạch hai pass (từng hộp, rồi toàn cảnh) là quy trình đề xuất; không có bản ghi riêng cho từng pass.

## Kết quả vòng 2 (8/8 lượt)
K1 L1: đầu vào 54 cuboid, đầu ra 55. 19 dòng nhật ký, 15 đã sửa, 4 chờ phân xử. E1 1, E2 2, E3 6, E4 0, E5 4, E6 1, E7 3, E8 2. Mức: nặng 1, chính 16, nhẹ 2. Dòng trùng cờ script: 1. Một dòng E3 (8089) đã bỏ vì chưa đạt ngưỡng 15%.

| Chỉ số | Vòng 1 (v0, 8/8 lượt) | Vòng 2 (v1, 8/8 lượt) |
|---|---|---|
| Số dòng nhật ký | 153 | 41 |
| Số dòng nguồn T của L1 | 20 trên snapshot 56 hộp | 19 trên bản T 54 hộp, gồm các ca chờ phân xử |
Chưa đủ cơ sở để nói guideline v1 hay cổng QC làm giảm lỗi.

| Phần | K1 | K2 |
|---|---:|---:|
| L1 | 19 | 3 |
| L2 | 0 | 1 |
| L3 | 6 | 8 |
| L4 | 3 | 1 |

L1 K2 đã nhận bản đính chính của An. Hộp 8121 giữ rộng 1,92 m theo cam08. Dòng cụm 8 điểm đã đúng định dạng và có giải trình. Hai cụm 128 và 103 điểm tiếp tục chờ phân xử.

L4 K1 có ba dòng E8. Khánh xác nhận sáu chênh lệch hình học ngoài 12 hộp An liệt kê do làm tròn khi xuất CVAT. Độ lệch lớn nhất đo từ snapshot là z = 0,01422 m ở 21966. Sáu hộp này không làm tăng số lỗi hoặc số hộp chỉnh sửa. L4 K2 giữ đủ 77 hộp và chỉ sửa chiều rộng 21975 từ 3,18414 m xuống 2,55 m, ghi một dòng E3.

## Tác giả L3 vòng 2
76 → 76 cuboid; sửa 1, thêm 0, xóa 0. Còn treo từ vòng 1: chưa vẽ vật ở chỗ 7944, 7881 chưa đổi lớp, 7885 chờ phân xử.

K2 của Quân có 8 dòng nguồn T, gồm 6 dòng đã sửa và 2 dòng chờ phân xử. So với 76 hộp K1, snapshot K2 ở commit `7a2eefa` còn 73 hộp trên đủ sáu frame. Hộp 8162 đổi yaw khoảng 174,39°. Ba hộp 8166, 8167 và 8190 đã bị xóa. Hộp 8201 tăng chiều dài từ 3,6062 m lên 5,0 m và dời tâm 0,62 m, tương ứng hai lỗi E3 và E7. Hộp 8159 và 8161 giữ nguyên.

## Tổng hợp định lượng vòng 2

| E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 8 | 8 | 2 | 5 | 5 | 4 | 7 | 41 |

Mức nặng 4, chính 30, nhẹ 7. Nguồn T 36, PL 5, K1 0 theo quy ước vòng hiện tại. Nhật ký ghi 31 dòng đã sửa, 10 dòng chưa sửa và 8 dòng trùng cờ script.

Tổng số dòng Audit giảm từ 153 ở vòng 1 xuống 41 ở vòng 2, tức giảm 112 dòng (73,2%). Khánh xác nhận 60 dòng nguồn PL ở vòng 1 thuộc nhóm lỗi pre-label đã được xử lý trong vòng này. Đối chiếu cột `da_sua` cho thấy 59 dòng ghi `co` và một dòng E4 ở hộp 7881 (L3, s02f13) ghi `khong`. Vì vậy số dòng PL có ghi đã sửa ở vòng 1 là 59/60.

Để giảm ảnh hưởng của nhóm lỗi pre-label khi so sánh, dùng số dòng nguồn T theo Audit của từng vòng. Số dòng này giảm từ 90 xuống 36 (60%). Hai tỷ lệ trên đo mức giảm số dòng nhật ký. Độ chính xác của annotation và kết quả so với Gold cần số đo riêng.

Khi đếm theo ca sau đối chiếu K1–K2 ở L3, 41 dòng tương ứng 38 ca theo cách gộp hiện tại. Gộp hai cặp nhận định E2 lặp lại ở 8159 và 8161, và tính nghi vấn E2 của 8166 cùng ca E6 đã được Quân xác định. Giữ E3 và E7 của 8201 là hai lỗi riêng. Số 38 vẫn gồm các ca chờ phân xử.

## Cổng QC vòng 2
| Lô (trước khi sửa 8288) | Cờ | PASS | Lỗi xác nhận | PENDING_REVIEW |
|---|---|---|---|---|
| Tác giả L3 | 32 | 25 | 0 | 7 |
| K2 L2 | 41 | 30 | 1 | 10 |
| Tổng | 73 | 55 | 1 | 17 |

- Căn cứ của PASS: 8 cờ C kiểm trực quan; 26 cờ theo số đo trên point cloud hoặc đã kiểm ở vòng 1; 21 cờ do AI đối chiếu ảnh camera và LiDAR, C chưa tự xem.
- Khánh xác nhận Cam06 thấy xe ben xanh phủ bạt, dài 10,39 m, tại hộp 8288 (s05f17). Lỗi Car → Truck đã tồn tại từ `r1_L2_T`. Audit vòng 2 ghi nhận một E4; Loan đã lưu Truck trên Job 54. Bản xuất Task 34 giữ đủ 79 hộp trên sáu frame và chỉ đổi lớp 8288. Audit vòng 1 đã khóa.
- Trạng thái tại lần rà soát đã ghi: 17 cờ PENDING_REVIEW. Việc sửa 8288 đã được xác minh qua snapshot; chưa rà lại toàn bộ cổng QC.
- Quyết định QC5 của Quân tại `a355b14` là **REWORK**. Quét frame ghi một E5 nặng ở L2/s01f21. Mẫu 60 hộp ghi một E3 chính tại Q053 ở L4. Kết quả QC5 chưa được nghiệm thu PASS.

## Phần chưa hoàn thành
- D đã nộp `qc5.csv`, `qc5-frames.csv` và `decision.md`. L2 và L4 còn rework và cần QC lại. Nhóm chuẩn bị `present.pdf`.
- Gold giữ `PENDING_COACH` đến khi Coach công bố số liệu chính thức. Bộ nhãn tham chiếu gồm `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` và `r2_L4_K2.csv` tại commit `c6e5c3c17edfd7c355322c8c5d49fa5791861d7f`. Quyết định QC5 của Quân dẫn commit `77e21e1`; cả bốn snapshot tại hai commit khớp từng byte. Đã đối chiếu chỉ số Audit của A và B; chưa đủ hồ sơ để chấm điểm cải thiện của cả nhóm.
- Đã bổ sung chỉ số hồi cứu của D. C có mục tiêu trong bản nháp trước khi làm vòng 2, còn cần xác nhận chỉ số chính thức và cơ sở so sánh. B chưa gửi mô tả thao tác cá nhân ở vòng 2 và mốc chốt mục tiêu.

## Vấn đề chưa phân xử
- 21717 / 8107: vòng 2 đưa hộp về gần đúng giá trị bản T vòng 1, nên E1 và E7 ghi ở vòng 1 (nguồn T) có thể sai; giá trị sai do chính K2 vòng 1 (C) tạo ra. Chờ B kiểm độc lập; audit_log_r1.csv chưa sửa.
- L3: 8159 và 8161 vẫn chờ phân xử E2 qua cả hai lượt. Với 8166, đóng nghi vấn E2 sau khi Quân xác định E6 và đối chiếu snapshot thấy hộp đã bị xóa. Vị trí 7944 và ca 7885 tiếp tục chờ phân xử. Hộp 8183 đã đổi sang Pedestrian, còn câu hỏi về kích thước khi bao cả xe đạp.
- Khánh xác nhận vị trí 7944 ghi nguồn T trong Audit vòng 2 theo quy ước của lượt hiện tại. Phát sinh từ K1 vòng 1 (D xóa hộp). Nhật ký gốc vẫn lưu nguồn K1.
- Khánh duyệt quy ước cột `class` cho E4: dòng đã sửa ghi lớp mới và nêu lớp cũ → lớp mới trong ghi chú; dòng chưa sửa ghi lớp hiện tại. Hai dòng đã sửa ghi 8183 Pedestrian (Cyclist → Pedestrian) và 8288 Truck (Car → Truck).
- Vòng 1: 17 dòng ghi nguồn khác dữ liệu r0/T; 5 ca E5 cho_phan_xu; E3 hộp 21825.

## Mỗi người một điểm yếu, một hành động
| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra | Kết quả vòng 2 |
|---|---|---|---|---|
| A (Khánh) | Bỏ sót vật và hộp ma khi làm tác giả: L1 vòng 1 có 13 dòng E5 + E6 nguồn T (8 E5, 5 E6, trong đó 4 E5 ghi cho_phan_xu) trên 56 hộp bản tác giả r1_L1_T, tức 2,32 dòng trên 10 hộp. | Chỉ tiêu giảm xuống 1,00 dòng trên 10 hộp. Thao tác: quét đủ 360° mỗi frame; cụm từ 5 điểm trở lên phải đối chiếu camera trước khi thêm hoặc xóa hộp; cụm chưa nhận ra vật thì ghi cho_phan_xu thay vì bỏ qua. | Số dòng E5 + E6 nguồn T, tác giả A trong Audit cùng vòng (gồm cả dòng cho_phan_xu), chia số hộp snapshot bản T cùng vòng, nhân 10. | Vòng 2: 5 / 54 × 10 = 0,93 (1 E5 đã sửa; 3 E5 cho_phan_xu; 1 E6 ở 8102 K1 ghi nguồn T, K2 đã xóa và ghi lại nguồn PL). Mục tiêu chốt sau vòng 2, không đặt trước, nên đây là phép tính hồi cứu để tham khảo: (0,93 − 2,32) / (1,00 − 2,32) ≈ 1,06, chưa phải tỷ lệ được công nhận theo RUBRIC. |
| B (An) | L2 vòng 1 có 7 lỗi E8 nguồn T trên 77 hộp bản tác giả, tương đương 0,91 lỗi trên 10 hộp. | Chỉ tiêu giảm xuống 0,50 lỗi trên 10 hộp; chờ An bổ sung thao tác cá nhân. | Số lỗi che khuất E8 nguồn T trong Audit L2 trên 10 hộp snapshot bản T của cùng vòng. | Vòng 2: 0/79 × 10 = 0. Tỷ lệ thô 2,22; áp giới hạn rubric được 1,00 (100%). Chờ xác nhận mốc chốt mục tiêu trước vòng 2. |
| C | Kiểm soát phiên bản và độ khớp nhật ký với snapshot (vai Audit): 1 lần bản K1 L4 bàn giao nhầm trước khi sửa (0/5 sửa đổi có trong file), 1 hộp (21717) có hai dòng E8 mâu thuẫn phải phân xử; đã nhận 8/8 lượt; 2 dòng đổi ID (7915, 7605) đã loại theo A. | Trước mỗi lượt kiểm xác nhận SHA256 của bản đầu vào; ghi 100% snapshot bàn giao vào manifest; đối chiếu nhật ký với snapshot trước và sau ngay khi nhận. | Lượt kiểm có nhật ký đã xác minh: dòng nhật ký khớp snapshot 153/155 → 100%; snapshot có SHA256 trong manifest: 9/10 → 100% (hiện 12/12); 0 dòng trùng; 0 mâu thuẫn phiên bản còn mở khi chốt. | 8/8 lượt có hồ sơ, 41 dòng nhật ký. Khánh đã xác nhận sáu chênh lệch truy vết L4 K1 do làm tròn khi xuất. |
| D (Quân) | Lỗi khi làm tác giả L4: vòng 1 có 6 dòng nguồn T trên 77 hộp bản r1_L4_T, tức 0,78 dòng trên 10 hộp (E3 2, E4 2, E6 1, E8 1). | Giảm xuống không quá 0,40 dòng trên 10 hộp. Thao tác: mở camera xác nhận lớp; xem Side để kiểm đáy và chiều cao; chạy checks.py trước khi chuyền. | Số dòng nguồn T, tác giả D trong Audit cùng vòng, chia số hộp snapshot bản T cùng vòng, nhân 10. | Vòng 2: 3 / 77 × 10 = 0,39 (E8 2, E3 1). Mục tiêu chốt sau vòng 2, không đặt trước, nên đây là phép tính hồi cứu để tham khảo: (0,39 − 0,78) / (0,40 − 0,78) ≈ 1,03, áp giới hạn là 1,00; chưa phải tỷ lệ được công nhận theo RUBRIC. QC5 phát hiện thêm 1 lỗi E3 (Q053) chưa nằm trong Audit; tính cả thì là 0,52 và đạt khoảng 0,68. |

Số dòng E3 nguồn T trong phần L1 (tác giả A) tăng 1 → 6 giữa hai vòng; chưa quy toàn bộ cho A vì ít nhất 8121 là bản tác giả vòng 2 đảo lại sửa đổi của K1 vòng 1. Cần theo dõi tiếp.

Chỉ số của A đếm dòng nhật ký theo nguồn ghi tại từng lượt. K1 và K2 ghi cùng một ca 8102 với hai cách quy nguồn T và PL. Dòng nguồn T được giữ trong phép đếm 5/54 theo định nghĩa chỉ số; nguồn T của ca 8102 vẫn chưa được xác nhận cuối cùng.

Chỉ số của B dùng 77 hộp trong `r1_L2_T.csv` và 79 hộp trong `r2_L2_T.csv`. Cả hai snapshot có sáu frame theo lịch; bảy ID E8 vòng 1 đều khớp frame và ID bản T. Lịch L2 đổi vai kiểm từ C/D ở vòng 1 sang D/C ở vòng 2. Quy tắc E8 vòng 2 áp dụng guideline v1, gồm quy tắc giữ giá trị tác giả ở khoảng che 15–20%. Vì vậy số 0 là số dòng E8 trong Audit vòng 2.

Theo [RUBRIC](../RUBRIC.md#cách-tính-7-điểm-cải-thiện), tỷ lệ thô của B là `(0 − 70/77) / (0,50 − 70/77) = 20/9 ≈ 2,22`, sau đó giới hạn trong khoảng 0–1.

Bản nháp bàn giao trước khi C bắt đầu vòng 2 ghi mục tiêu số lượt kiểm có nhật ký đã xác minh từ 5/8 lên 8/8 và độ phủ SHA256 trong manifest từ 9/10 lên 100%. Mốc 5/8 mô tả tiến độ thu hồ sơ khi vòng 1 còn đang tổng hợp; kết quả vòng 1 chốt là 8/8. Kế hoạch vòng 2 của C có bước kiểm SHA256 nhưng chưa xác nhận một chỉ số chính thức để chấm. Chưa tính tỷ lệ đạt cho C.

Tính bằng số chưa làm tròn, chỉ số hồi cứu của D trên Audit đã khóa là `(30/77 − 60/77) / (0,40 − 60/77) = 75/73 ≈ 1,0274`. Phép tính mở rộng là kịch bản giả định cộng Q053 vào nguồn T: `40/77 ≈ 0,5195`, tỷ lệ `50/73 ≈ 0,6849`.

`qc5.csv` và `decision.md` xác nhận Q053 là E3 chính về chiều cao của hộp 21947 tại L4/s04f19, nhưng chưa xác nhận nguồn lỗi. Truy vết qua K2/K1 về hộp 7717 ở bản T vòng 2 và đối chiếu theo hình học với hộp 7343 trong pre-label cho thấy chiều cao 1,4346 m đã có từ `r0_L4` và được giữ qua các snapshot. K1 vòng 1 đã hạ z để sửa một E2 riêng. Vì vậy chỉ số của D trên Audit vẫn là 3/77 × 10; kịch bản cộng Q053 chỉ để tham khảo, chưa quy lỗi này cho D.

## Hạn chế của quy trình
- Kiểm nguồn theo thuộc tính: còn 17 dòng ghi nguồn khác với dữ liệu r0/T (xem hồ sơ phân xử); chưa đổi, nên bảng lỗi tác giả có thể thay đổi.
- 153/153 dòng đối chiếu được với snapshot; đối chiếu snapshot chỉ chứng minh thay đổi có thật, không chứng minh đánh giá đúng.
- Các ca chờ phân xử và chờ xác nhận vẫn tính trong tổng (xem hồ sơ phân xử).
- Nhóm chuyền bằng snapshot CSV; ID đổi theo máy, truy nguồn theo frame và hình học.
- Vòng 1 thực hiện theo guideline v0; số liệu không chấm lại theo v1.
- scripts/prelabel.py push không gửi occluded.
- Cuboid bị nghiêng khi chỉnh ở Side/Front làm bước xuất bị từ chối.

## Đề xuất cải thiện (đo được)
1. Trước khi gửi: Ctrl+S, xuất, so số hộp đổi với số dòng nhật ký; mục tiêu 0 thay đổi không có dòng.
2. 100% dòng nhật ký ghi Rule ID, số đo và view.
3. Mỗi file bàn giao kèm SHA256 và đặt trên repo.
4. Mỗi lần nạp CSV lưu bảng ánh xạ ID.

## Hạn chế của kiểm tra tự động (script_eval vòng 1, so với nhật ký người, không phải Gold)
| Cách đo | Khớp / lỗi đo được (recall) | Khớp / tổng cờ (precision tối thiểu) |
|---|---|---|
| Script chuẩn, khớp box_id nguyên bản | 9/111 = 0.081 | 9/345 = 0.026 |
| Có nối ID theo vị trí (≤ 1,0 m) | 12/129 = 0.093 | 12/345 = 0.035 |

- E8 0/24 và E5 24 dòng ngoài mẫu: không có luật cho che khuất, và script không thấy vật thiếu.
- E6 1/71: luật hộp ma chỉ xét số điểm. Theo script_report, A soát 60 hộp K1 xóa ở L3 trên camera: 43 là cây, bồn hoa, hàng rào, cột dù đều có từ 5 điểm trở lên.
- E7 0/2 trên 134 cờ: LiDAR chỉ thấy mặt gần nên tâm cụm không phải tâm vật.
- 41 cờ của L2 được đếm hai lần vì r1_L2_K1 trùng r1_L2_T.
- Kết luận: số điểm và hình học chỉ để chọn chỗ cần xem; kết luận phải dựa trên camera và point cloud.

## Lưu ý
Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
