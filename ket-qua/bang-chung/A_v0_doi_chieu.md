# A · Đối chiếu guideline v0 với pre-label L1 (Data-VF)

Nguồn: `origin/quyen/prelabel` → `local/prelabel/pre_L1.csv` (bản gốc: branch quyen/prelabel, ket-qua/prelabel/pre_L1.csv) (commit ef78cae), point cloud `Data-VF/sequence_01`.
Tính bằng: `local/worklist_A.py` (luật starter + `local/rules_A.py`). Kết quả soát camera từng hộp: `ket-qua/bang-chung/A_L1_soat_camera.csv`.

## Kiểm pre-label cả nhóm (4 phần việc)

| Phần việc | Frame | Hộp (≤ 50 m) | Car / Cyclist / Ped | occluded=1 | Cờ E2 đáy | Cờ E3 kích thước | Cờ E6 < 5 điểm |
|---|---|---|---|---|---|---|---|
| L1 | s01f09 f18 f31 f32 f49 f52 | 208 | 108 / 86 / 14 | 0 | 85 | 6 | 4 |
| L2 | s02f09 f18 f31 f32 f49 f52 | 205 | 142 / 45 / 18 | 0 | 99 | 5 | 4 |
| L3 | s03f10 f11 f16 f43 f50 f51 | 183 | 133 / 42 / 8 | 0 | 75 | 6 | 3 |
| L4 | s04f02 f10 f27 f30 f37 f48 | 114 | 110 / 3 / 1 | 0 | 23 | 0 | 3 |

- 24/24 frame khác nhau, 6 frame mỗi phần việc, đúng cột snapshot, không trùng ID, mọi hộp trong 50 m.
- `session.py` với thứ tự A B C D cho đúng lịch ở mục 2 của PHAN-CONG. SHA256 danh sách frame: `d40f108cd725e3d85825f9c40b074b02043e7617749a9cf99e4a0a397a38a359`.
- Pre-label không có Truck/Bus và không bật `occluded` hộp nào: E8 (R-N38-01) và E4 Car/Truck (R-N38-05) phải kiểm bằng mắt, script không giúp được.

## L1 · số đo dùng cho guideline v0

- 208 hộp: 125 hộp ≤ 30 m, 83 hộp 30–50 m. 95/208 hộp có ít nhất một cờ.
- **Đáy (R-N38-04):** 194 hộp ước lượng được mặt đường; 55 hộp lơ lửng > 0,3 m, 28 hộp chìm > 0,3 m. Đây là lỗi dự kiến nhiều nhất ở lượt T. Giữ ngưỡng 0,3 m như mã E2 của lab.
- **Kích thước (R-N38-06):** 6/208 ngoài Bảng 4.3 ± 15%. Giữ ngưỡng.
- **Thưa điểm (R-N38-02):** 4/208 hộp < 5 điểm (ứng viên E6), 36/208 hộp < 30 điểm. Giữ ngưỡng 5 điểm.
- **Hướng (R-N38-03):** 8/208 hộp lệch trục cụm điểm > 30° (`rule_heading`, chỉ xét hộp ≥ 30 điểm). Luật không phân biệt ngược đầu 180°, vẫn phải kiểm camera. Về sau `checks.py` của B có `rule_yaw_axis` cùng ý nên A bỏ luật này; `ket-qua/rules_A.py` giờ là `rule_ego` và `rule_clutter`.
- **Hộp trùng (E6):** 0/208 cặp BEV-IoU > 0,3.
- **Cyclist (R-N38-07):** 86/208 hộp (41%) là Cyclist, nên v0 ghi rõ xe máy có người lái là Cyclist và xe đỗ không người thì không gán.

Cờ là gợi ý để soát, chưa phải lỗi đã xác minh. Chỉ ghi vào audit sau khi nhìn camera/LiDAR trên CVAT.
