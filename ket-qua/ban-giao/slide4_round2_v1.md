# Slide 4 · Kết quả Vòng 2 (v0 → v1 · Thực nghiệm offline & QC/V5)

> **Lưu ý minh bạch:** Toàn bộ 12 snapshot Vòng 2 (`r2_L1..L4_T/K1/K2.csv`) được tạo bằng quy trình **offline dùng dữ liệu LiDAR thật (`local/Data-VF`) + QC/Auto Correction V5 (`run_5lro94xn`)** do B (Quyền) vận hành, giữ nguyên phân công `schedule_r2.csv` và chờ thành viên + Coach xác nhận trước khi nộp chính thức.

## 1. Tiến triển qua các lượt Vòng 2 (`ket-qua/checks.py` chính thức, không đổi ngưỡng)

| Lot | v0 (`r1_K2`) | `r2_T` | `r2_K1` | v1 (`r2_K2`) | Δ (v0 → v1) | % Cải thiện | Box V5 sửa (K1→K2) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **L1** | 28 | 21 | 18 | **18** | −10 | **−35,7%** | 16 |
| **L2** | 38 | 33 | 33 | **33** | −5 | **−13,2%** | 29 |
| **L3** | 37 | 26 | 25 | **25** | −12 | **−32,4%** | 21 |
| **L4** | 55 | 44 | 44 | **44** | −11 | **−20,0%** | 38 |
| **Tổng (24 frame)** | **158** | **124** | **120** | **120** | **−38** | **−24,1%** | **104** |

## 2. Phân tích theo mã lỗi (v0 → v1)

| Mã lỗi | Luật `checks.py` | v0 (`r1_K2`) | v1 (`r2_K2`) | Δ | Mức giảm | Nhận xét |
|---|---|---:|---:|---:|---:|---|
| **E1** | `R_YAW_AXIS` | 3 | 1 | −2 | **−66,7%** | 2 ca L1 sửa bằng PCA LiDAR; còn 1 ca L3 giữ nguyên do không đủ điểm phân biệt góc |
| **E2** | `R_DAY` | 10 | **0** | −10 | **−100,0%** | Sạch 100% lỗi đáy lơ lửng/chìm trên cả 24 frame |
| **E3** | `R_SIZE` | 1 | **0** | −1 | **−100,0%** | Sạch 100% lỗi kích thước ngoài Bảng 4.3 ± 15% |
| **E6** | `R_PTS` / `R_DUP` | 2 | **0** | −2 | **−100,0%** | Xóa 2 hộp 0–2 điểm ở L3 + 7 hộp ma clutter thưa điểm ở K1 |
| **E7** | `R_CENTER` | 142 | 119 | −23 | **−16,2%** | Còn 119 cờ chủ yếu do LiDAR chỉ quét 1 mặt xe hướng về cảm biến (thiên lệch trung vị) |

## 3. Đánh giá hình học độc lập & `scripts/script_eval.py` Vòng 2

- **Hình học V5 (`r2_K1 → r2_K2`, 104 box tinh chỉnh, `0` cờ mới):**
  - Sai số bề mặt (`surface_residual_m`): `0,2485 m → 0,1475 m` (**−40,6%**).
  - Sai số mặt đường (`ground_error_m`): `0,1138 m → 0,0929 m` (**−18,3%**).
  - Tỷ lệ bao điểm (`containment` / `val_containment`): `95,3% → 95,7%` / `95,2% → 95,5%`.
  - Độ chồng lấn lân cận (`max_neighbor_iou`): `0,000104 → 0,000025`.
- **`scripts/script_eval.py --round 2` (đủ 8 snapshot `r2_T/K1`, 9 dòng `audit_log_r2.csv`):**
  - Tổng `244` cờ, `9` audit đối chiếu được, `3` khớp → **Recall = 33,3%**, `E1 Recall = 100%` (`precision = 50%`), `R_PTS precision = 100%`.
  - `R_CENTER` chiếm `239/244` (98,0%) số cờ còn lại → khẳng định hướng cải tiến trọng tâm cho nhóm là cập nhật luật `R_CENTER` theo bề mặt nhìn thấy, không kéo hộp lệch khỏi xe thật để xóa cờ.
