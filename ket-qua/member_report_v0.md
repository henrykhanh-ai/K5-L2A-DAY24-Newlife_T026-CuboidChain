# Báo cáo điểm yếu v0 · Nhóm Newlife_T026 · CHỜ NGHIỆM THU (19:55)

Nguồn: audit_log_r1.csv (153 dòng, 30 lỗi tìm thấy sau lượt 3). Mức: nặng 22, chính 107, nhẹ 24. Nguồn: T 90, PL 60, K1 3.

## Mức độ bao phủ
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

## Bảng 1 · Mã lỗi × tác giả (nguồn T)
| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
|---|---|---|---|---|---|---|---|---|---|
| A | 1 | 3 | 1 | 0 | 8 | 5 | 1 | 1 | 20 |
| B | 2 | 0 | 1 | 0 | 2 | 0 | 0 | 7 | 12 |
| C | 1 | 2 | 2 | 0 | 13 | 25 | 1 | 7 | 51 |
| D | 0 | 0 | 2 | 2 | 0 | 1 | 0 | 1 | 6 |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm; "Gây thêm" là lỗi do chính K1 tạo ra
| Người kiểm (K1) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Gây thêm |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 3 | 0 |
| B | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 1 |
| C | 2 | 0 | 1 | 0 | 2 | 0 | 0 | 7 | 12 | 0 |
| D | 1 | 5 | 2 | 1 | 1 | 0 | 0 | 0 | 10 | 2 |

## Mỗi người một điểm yếu, một hành động
| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra |
|---|---|---|---|
| A | chờ A tự chọn | | |
| B | chờ B tự chọn | | |
| C | Kiểm soát phiên bản và độ khớp nhật ký với snapshot (vai Audit): 1 lần bản K1 L4 bàn giao nhầm trước khi sửa (0/5 sửa đổi có trong file), 1 hộp (21717) có hai dòng E8 mâu thuẫn phải phân xử; đã nhận 8/8 lượt; 2 dòng đổi ID (7915, 7605) đã loại theo A. | Trước mỗi lượt kiểm xác nhận SHA256 của bản đầu vào; ghi 100% snapshot bàn giao vào manifest; đối chiếu nhật ký với snapshot trước và sau ngay khi nhận. | Lượt kiểm có nhật ký đã xác minh: dòng nhật ký khớp snapshot 153/155 → 100%; snapshot có SHA256 trong manifest: 9/10 → 100% (hiện 12/12); 0 dòng trùng; 0 mâu thuẫn phiên bản còn mở khi chốt. |
| D | chờ D tự chọn | | |

### Số liệu để mỗi người chọn
| Thành viên | Lỗi tác giả trên 10 hộp bản T | Mã nhiều nhất |
|---|---|---|
| A | 20/56 = 3.6 | E5: 8/20 |
| B | 12/77 = 1.6 | E8: 7/12 |
| C | 51/124 = 4.1 | E6: 25/51 |
| D | 6/77 = 0.8 | E3: 2/6 |

## Kết luận có số
1. E6, E5, E8 chiếm 119/153 dòng (78%): E6 71, E5 24, E8 24.
2. Lượt 3 ghi 30 dòng: 27 lỗi K1 bỏ lọt (T 22, PL 5) và 3 lỗi do K1 gây ra.
3. L3 chiếm 97/153 dòng (63%). A báo đã soát 61 hộp K1 xóa; trong đó K2 ghi 1 hộp bị xóa nhầm có bằng chứng camera (7944); hộp 7945 bị K1 thay bằng hộp sai lớp (7606).

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi
| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
|---|---|---|---|
| E6 | 71 | R-T026-02 | DX-02 (da_duyet) |
| E8 | 24 | R-T026-01 | DX-01 (da_duyet) |
| E5 | 24 | R-T026-02 | DX-03 (da_duyet) |
| E3 | 11 | R-T026-06 | DX-04 (da_duyet) |
| E2 | 10 | R-T026-04 | – |
| E1 | 7 | R-T026-03 | – |
| E4 | 4 | R-T026-05 | – |
| E7 | 2 | R-T026-06 | – |

## Đóng góp của C ở S07 (đổi quy tắc)
Cả bốn đề xuất do B đưa ra, đã được nhóm duyệt (cr_form, người duyệt B) và ban hành trong guideline v1.

| ĐX | Đề xuất ban đầu | Góp ý của C | Bản được duyệt |
|---|---|---|---|
| DX-01 | 15–20% che: giữ giá trị tác giả, ATTRIBUTE_CHECK | Đồng ý giữ giá trị tác giả; thêm phân xử khi chưa thống nhất | có thêm cho_phan_xu |
| DX-02 | Hộp trong 2 m quanh gốc xóa luôn, không cần soi | Phản đối tự động xóa khi chưa xác nhận là xe thu dữ liệu | xác nhận trên Top rồi mới xóa |
| DX-03 | Camera bị che thì không gán dù ≥ 5 điểm | Phản đối bỏ vật chỉ vì camera bị che; chuyển phân xử | ≥ 5 điểm không tự bỏ, LOW_VISIBILITY, phân xử |
| DX-04 | Chiều trong khoảng SIZES thì không coi là E3 | Thống nhất mẫu số 15%; không dùng SIZES để miễn E3 | đúng theo góp ý |

Chưa có số liệu vòng 2, nên chưa kết luận guideline v1 có làm giảm lỗi hay không.

## Đã phân xử
- 7915 (E6) và 7605 (E5): cùng một hộp đổi ID, A xác nhận không phải lỗi; đã loại.
- 21717 (L1): `occluded = 0` đúng; B đã bỏ dòng E8 nguồn T. K2 L1 được A nghiệm thu.

## Hạn chế
- Kiểm nguồn theo thuộc tính: còn 17 dòng ghi nguồn khác với dữ liệu r0/T (xem hồ sơ phân xử); chưa đổi, nên bảng lỗi tác giả có thể thay đổi.
- 153/153 dòng đối chiếu được với snapshot; đối chiếu snapshot chỉ chứng minh thay đổi có thật, không chứng minh đánh giá đúng.
- Các ca chờ phân xử và chờ xác nhận vẫn tính trong tổng (xem hồ sơ phân xử).
- Nhóm chuyền bằng snapshot CSV; ID đổi theo máy, truy nguồn theo frame và hình học.
- Vòng 1 thực hiện theo guideline v0; số liệu không chấm lại theo v1.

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
