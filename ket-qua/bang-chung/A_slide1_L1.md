# Slide 1 · Pre-label L1: accept / edit / delete / missed

So `r0_L1.csv` (pre-label, 208 hộp) với `r1_L1_T.csv` (95 hộp), 6 frame. Ghép 1-1 theo BEV-IoU như `scripts/prelabel.py cost`.

| Lớp | Pre-label | Accept (giữ) | Edit (sửa) | Delete (xóa) | Missed (thêm mới) |
|---|---|---|---|---|---|
| Car | 108 | 66 | 4 | 38 | 0 |
| Bus | 0 | 0 | 0 | 0 | 1 |
| Cyclist | 86 | 19 | 1 | 66 | 0 |
| Pedestrian | 14 | 3 | 1 | 10 | 0 |
| **Tổng** | **208** | **88** | **6** | **114** | **1** |

- Accept 88/208 (42%), edit 6/208 (3%), delete 114/208 (55%); missed 1 hộp phải vẽ mới.
- Chi phí sửa 0,3·xóa + 1·thêm + 0,5·sửa = 38,2 so với 95 nếu vẽ từ đầu (tiết kiệm 60%).

> **Số tạm (sau lượt T).** Số chốt cho slide tính lại trên `r1_L1_K2.csv` khi C xuất xong: `python local/slide1_A.py ket-qua/snapshots/r0_L1.csv ket-qua/snapshots/r1_L1_K2.csv --out ket-qua/bang-chung/A_slide1_L1.md`.

Lý do chính của từng cột (từ soát camera `A_L1_soat_camera.csv`):

- **Delete 114:** 87 hộp ma trên bụi/cây, 16 xe hai bánh đỗ không người, 6 hộp trùm xe ego (1/frame), 3 hộp nằm trong thân xe khác, 2 mảnh dính xe buýt.
- **Cyclist bị xóa 66/86 (77%)**, nhiều nhất trong các lớp: PointPillars gán Cyclist cho cụm điểm thấp và hẹp như bụi cây và xe đỗ.
- **Missed:** pre-label không có hộp Truck/Bus nào trong 710 hộp của 4 phần việc; xe buýt ở s01f18 (tâm ≈ 27,6 m) được vẽ mới. Soát camera còn ghi 3 chỗ nghi thiếu Pedestrian (s01f09, s01f18, s01f31/32) chờ K1/K2 xác nhận.
- **Edit 6:** cả 6 là hạ/nâng cả hộp cho đáy chạm đường (E2, R-N38-04).
