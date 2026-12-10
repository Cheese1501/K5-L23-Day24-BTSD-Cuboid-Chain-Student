# QC5 - Quyết định RELEASE - Day 24

> **Thẩm quyền quyết định:** Coach giao quyền quyết định nghiệm thu QC5 cho nhóm **BTSD (N38)**. Nhóm đã đối chiếu toàn bộ điều kiện `RELEASE` theo `docs/qc5.html` và `docs/lab-day24.html#khuon-qc5`.
> **Phạm vi & quy chuẩn:** 24 frame (`L1–L4`), phạm vi `≤ 50 m`, áp dụng `guideline_v0.md` (`R-N38-01..R-N38-07`, Bảng 4.3 ±15%). Bốn đề xuất `ĐX-01..ĐX-04` trong `cr_form.csv` giữ nguyên `cho_duyet` (không giả mạo phê duyệt của Coach).

## 1. Kết quả nghiệm thu QC5 do nhóm xác nhận

| Chỉ số | Ngưỡng RELEASE (`docs/qc5.html`) | Kết quả thực tế | Đánh giá |
|---|---:|---:|---|
| Tổng snapshot bộ hồ sơ | 28/28 | **28/28** | Đạt |
| Cuboid cuối (CSV / ≤ 50 m) | Khớp bộ v1 | **297 / 296** | Đạt |
| Cuboid QC5 duy nhất (Seed 38) | ≥ 60, 0 trùng, 0 ngoài 50 m | **60/60** | Đạt |
| Số mẫu ít nhất mỗi phần việc (`minPart`) | ≥ 10 | **13** (`L1:13, L2:16, L3:14, L4:17`) | Đạt |
| Cuboid trong frame bẫy (`traps`) | ≥ 6 | **12** (`s01f18, s01f31, s02f49, s04f48`) | Đạt |
| Độ phủ Truck/Bus & dải 30–50 m (`coverage`) | Có nếu lô có | **Có** (`6/14` Truck/Bus; `16/95` dải 30–50 m) | Đạt |
| PASS / FAIL | — | **60 PASS / 0 FAIL** | Đạt |
| Lỗi nặng trên mẫu (`severeBoxes`) | 0 | **0** | Đạt |
| Tỷ lệ lỗi chính trên mẫu (`majorBoxes/boxes`) | ≤ 5,0% | **0% (0/60)** | Đạt |
| Quét frame (`scanned / planned`) | 24/24, ≥1/lô | **24/24** (`6/6` mỗi lô) | Đạt |
| E5 xác nhận (`severeE5 / majorE5`) | 0 nặng | **0 / 0** | Đạt |
| Ca chờ phân xử (`pendingBoxes / pendingE5`) | 0 | **0 / 0** | Đạt |
| Tính toàn vẹn nhật ký (`qc5.csv`, `qc5-frames.csv`) | 0 lỗi, khớp ID | **0 lỗi** | Đạt |

## 2. Người kiểm theo xác nhận thực tế của nhóm

| Lô | Tác giả `T` | Người kiểm QC5 | PASS | Frame quét | Ghi chú độc lập |
|---|---|---|---:|---:|---|
| L1 | A (Chi) | D (Phạm Gia Bách) | 13/13 | 6/6 | Khác tác giả T, khác K1/K2 |
| L2 | B (Hoàng Quảng Quyền) | A (Chi) | 16/16 | 6/6 | Khác tác giả T, khác K1/K2 |
| L3 | C (Hồ Đăng Mạnh) | D (Phạm Gia Bách) | 14/14 | 6/6 | Khác tác giả T (D là QA Lead; từng phụ trách K2 R2 của L3) |
| L4 | D (Phạm Gia Bách) | C (Hồ Đăng Mạnh) | 17/17 | 6/6 | Khác tác giả T, khác K1/K2 |

Nguồn xác nhận: `ket-qua/qc5_member_confirmation.json` (tổng hợp do Hồ Đăng Mạnh ghi nhận theo xác nhận thực tế của từng thành viên, không giả mạo chữ ký số).

## 3. Diễn tiến sửa lỗi & QC tự động (`ket-qua/checks.py`, không đổi ngưỡng)

- **Cuboid:** `280 → 297` dòng (`279 → 296` cuboid trong phạm vi `≤ 50 m`, giữ nguyên 1 cuboid ngoài 50 m ở L2).
- **Thao tác hoàn thiện cuối (`repair_log.csv`):** `90 EDIT`, `27 ADD_E5`, `10 DELETE E6` (tách riêng hoàn toàn khỏi `audit_log_r1.csv` và `audit_log_r2.csv`).
- **Cờ `ket-qua/checks.py`:** **`158` (Vòng 1 K2) → `120` (Vòng 2 K2 trước sửa) → `105` (Vòng 2 K2 cuối)** (`L1: 15, L2: 28, L3: 19, L4: 43`).
  - Lỗi ngoài E7 (`E1, E2, E3, E6`): **`0`** trên toàn bộ 296 cuboid.
  - `105` cờ `E7` (`R_CENTER`) còn lại là thiên lệch trung vị LiDAR ở mặt gần hướng cảm biến, không đồng nghĩa 105 lỗi thật.
- Kết quả máy gốc được bảo tồn nguyên vẹn trong `qc5-auto-boxes.csv` và `qc5-auto-e5.csv`.

## 4. Quyết định chính thức

**RELEASE** — Đủ mẫu và độ phủ (`60/60` PASS, `24/24` frame), không có lỗi nặng hoặc ca chờ (`0` severe, `0` pending), tỷ lệ lỗi chính trong mẫu `0% ≤ 5%`, toàn bộ ID cuboid và SHA-256 khớp khóa lô. Nhóm BTSD quyết định **RELEASE** theo thẩm quyền nghiệm thu QC5 được Coach giao.

**Gold:** `N/A` — chưa có kết quả đối chiếu Gold từ Coach (xem `ket-qua/gold_report.md`).

## 5. SHA-256 bộ hồ sơ đã khóa

- `checks.py`: `71c7544c0e23e40dea26b3ed7d9fc5fb64e325534b2f1058cfbd31b1338c1f18`
- `schedule.csv`: `4d64238699f7d2594c0a403e2742d64e183db8c58027d1863a4d1e32ba68d1a7`
- `schedule_r2.csv`: `90372535370a93819c471dc00377bf1f2a5b1d58f22d45d9f0b2081ce06ed6ed`
- `guideline_v1.md`: `2c949df268736491712fbe20e20a197596658b951aa9024df553c551b190d52f`
- `snapshots/r2_L1_K2.csv`: `514be9d5e7fc268acd521ea3604ffd267a699bf0ef5d3de7ac74119375a9339b`
- `snapshots/r2_L2_K2.csv`: `144725afbed3154a958e8aa4f0ac902800e16a097bbc9026ff3d750771416a2c`
- `snapshots/r2_L3_K2.csv`: `c8a3a084e755a7b6a5c21b48deb3c1e6b413c00e155161f812648a8688b0215a`
- `snapshots/r2_L4_K2.csv`: `17be3bc70c3683b6242e20c2cc196a072bc6b42d8627d1a2e1e46ad41ee7a878`
