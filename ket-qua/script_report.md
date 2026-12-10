# Day 24 · Báo cáo script QC (`ket-qua/checks.py`)

**Trạng thái: đã chạy trên 15/16 snapshot Vòng 1 (gồm r0_L4 tái tạo offline) (10 snapshot người làm + 4 K2 do tool V5 tạo, chờ xác nhận) và 7 dòng audit hiện có trong `ket-qua/audit_log_r1.csv` (mới có audit L1 K1; chờ bổ sung `r1_L4_T.csv` và audit của L2/L3/L4 để chốt toàn vòng 1).**

SHA-256 `ket-qua/checks.py`: `71c7544c0e23e40dea26b3ed7d9fc5fb64e325534b2f1058cfbd31b1338c1f18`.

## 1. Danh sách 6 luật trong `ket-qua/checks.py`

| Luật | Cờ | Dấu hiệu | Giới hạn |
|---|---|---|---|
| `R_DAY` | E2 | Đáy lệch mặt đất hơn 0,30 m | Không chấm nếu thiếu điểm mặt đường hoặc đường dốc/vỉa hè lệch so với vành 4 m |
| `R_SIZE` | E3 | Kích thước ngoài khoảng Bảng 4.3 ± 15% | Xe đặc thù có thể bị gắn cờ |
| `R_PTS` | E6 | Dưới 5 điểm trong hộp | Xe xa hoặc bị che cũng có thể ít điểm; bỏ sót hộp ma ≥ 5 điểm trên bụi cây |
| `R_DUP` | E6 | BEV-IoU > 0,30, chồng theo z ≥ 50% hộp thấp hơn | Không tự xóa; kiểm hai xe sát nhau |
| `R_YAW_AXIS` | E1 | Trục điểm xe lệch yaw hơn 30°, đủ điểm và đủ kéo dài | Không phân biệt đầu–đuôi 180°; dễ nhầm khi chỉ thấy một mặt cản xe |
| `R_CENTER` | E7 | Cụm điểm phi mặt đất lệch rõ tâm hộp | Mặt xe hướng về cảm biến chiếm đa số điểm gây thiên lệch trung vị |

## 2. Kết quả chạy `ket-qua/checks.py` trên 10 snapshot thực tế Vòng 1

| Snapshot | Cuboid (≤ 50 m) | Tổng cờ | E1 | E2 | E3 | E6 | E7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `r0_L1.csv` | 208 | 140 | 3 | 85 | 6 | 4 | 42 |
| `r0_L2.csv` | 205 | 181 | 4 | 99 | 5 | 4 | 69 |
| `r0_L3.csv` | 183 | 137 | 7 | 75 | 6 | 3 | 46 |
| `r0_L4.csv` *(tái tạo offline từ pre_L4)* | 114 | 86 | 1 | 23 | 0 | 3 | 59 |
| `r1_L1_T.csv` | 95 | 52 | 3 | 14 | 2 | 3 | 30 |
| `r1_L1_K1.csv` | 56 | 33 | 3 | 3 | 2 | 0 | 25 |
| `r1_L2_T.csv` | 68 | 55 | 0 | 18 | 0 | 0 | 37 |
| `r1_L2_K1.csv` | 67 | 42 | 0 | 4 | 1 | 0 | 37 |
| `r1_L3_T.csv` | 75 | 48 | 2 | 13 | 3 | 2 | 28 |
| `r1_L3_K1.csv` | 67 | 44 | 1 | 13 | 2 | 2 | 26 |
| `r1_L4_K1.csv` | 88 | 61 | 1 | 5 | 0 | 0 | 55 |

*(Lưu ý: `r1_L2_K1.csv` có 68 dòng CSV, trong đó 67 cuboid nằm trong phạm vi ≤ 50 m và 1 cuboid ngoài 50 m.)*

## 3. Đánh giá bằng `scripts/script_eval.py` (số tạm trên L1–L3, 7 dòng audit L1 K1)

Chạy `scripts/script_eval.py` trên 6 snapshot cặp `T/K1` hiện có (`r1_L1_T/K1`, `r1_L2_T/K1`, `r1_L3_T/K1`) đối chiếu với `ket-qua/audit_log_r1.csv` (7 ca E6 đã xác nhận ở L1 lượt 2; chưa chạy được đủ 4 lô do thiếu `r1_L4_T.csv`):

- **Tổng cờ (6 snapshot L1–L3):** `274` cờ · **Audit đối chiếu được:** `7` · **Khớp:** `2`
- **Recall (trên 7 ca audit hiện có):** `2 / 7 = 28,6%`
- **Precision tối thiểu (6 snapshot L1–L3):** `2 / 274 = 0,7%` (riêng trên 2 snapshot L1 `r1_L1_T` + `r1_L1_K1`: `2 / 85 = 2,4%`, riêng mã E6 trên L1: `2 / 3 = 66,7%`, trên L1–L3: `2 / 7 = 28,6%`).

| Mã lỗi | Audit hiện có | Tổng cờ (L1–L3 T+K1) | Khớp | Recall | Precision tối thiểu |
|---|---:|---:|---:|---:|---:|
| E1 (`R_YAW_AXIS`) | 0 | 9 | 0 | N/A | 0,0% |
| E2 (`R_DAY`) | 0 | 65 | 0 | N/A | 0,0% |
| E3 (`R_SIZE`) | 0 | 10 | 0 | N/A | 0,0% |
| E6 (`R_PTS` + `R_DUP`) | 7 | 7 | 2 | 28,6% | 28,6% |
| E7 (`R_CENTER`) | 0 | 183 | 0 | N/A | 0,0% |

## 4. Nhận xét kỹ thuật bước đầu

- **Luật hữu ích:** `R_DAY` giảm cờ E2 rất rõ qua các lượt sửa thực tế trên CVAT (`r0_L1: 85 → T: 14 → K1: 3`; `r0_L2: 99 → T: 18 → K1: 4`). `R_PTS` bắt trúng 2/7 hộp ma ít điểm ở L1 (`5409` có 4 điểm, `5475` có 1 điểm).
- **Giới hạn đã rà trên dữ liệu thật:**
  1. `R_CENTER` tạo `183/274` (66,8%) tổng số cờ trên L1–L3 vì LiDAR chỉ quét mặt hướng về cảm biến, làm trung vị điểm lệch về phía cản trước/sau của xe thật.
  2. `R_PTS` bỏ sót 5/7 hộp ma ở L1 có ≥ 5 điểm trên bụi cây/hàng rào (`5401`, `5406`, `5430`, `5516`, `5568`). Đề xuất `rule_ego` và `rule_clutter` của Chi (trong `ket-qua/rules_A.py`, `cr_form.csv` ĐX-01 & ĐX-03) đang ở trạng thái `cho_duyet`.
- **Bước tiếp theo:** Sau khi bổ sung `r1_L4_T.csv` và đủ audit L2/L3/L4 vào `ket-qua/audit_log_r1.csv`, chạy lại lệnh chính thức để cập nhật số chốt Vòng 1:

```sh
local/day14-pointpillars/.venv/bin/python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv \
  --snapshots ket-qua/snapshots --data-vf local/Data-VF --round 1 \
  --schedule ket-qua/schedule.csv --out local/script_eval_r1.json --flags-out local/flags_r1.csv
```

## 5. QC chính thức trên 4 bản K2 (tool V5 — CHỜ XÁC NHẬN)

> [!WARNING] 4 file `r1_L*_K2.csv` là **kết quả tool Auto Correction V5** (run `run_72aimfx5`, copy nguyên byte), do **B (Quyền) chạy tool**, **chưa được người K2 phân công kiểm tay**. Cần người K2 phân công + Coach xác nhận cho phép dùng tool trước khi nộp chính thức. Nguồn/SHA-256: `ket-qua/ban-giao/v5_k2/K2_provenance.json`.

Cùng `checks.py` (SHA-256 không đổi), cùng `local/Data-VF`, đầu vào `r1_L*_K1.csv` giữ nguyên (SHA-256 kiểm lại khớp). V5 chỉ sửa x/y/z/l/w/h/yaw của 34 box ≤ 50 m; giữ nguyên 279 dòng, ID, class, occluded; dịch tâm tối đa 0,72 m, yaw tối đa 9,3°.

| Lot | K2 phân công | Box V5 sửa | Cờ K1 | Cờ K2 (V5) | Δ | E1 | E2 | E3 | E6 | E7 | Cờ mới |
|---|---|---:|---:|---:|---:|---|---|---|---|---|---:|
| L1 | C (Mạnh) | 7 | 33 | 28 | −5 (−15,2%) | 3→2 | 3→2 | 2→0 | 0→0 | 25→24 | 0 |
| L2 | D (Bách) | 8 | 42 | 38 | −4 (−9,5%) | 0→0 | 4→1 | 1→0 | 0→0 | 37→37 | 0 |
| L3 | A (Chi) | 10 | 44 | 37 | −7 (−15,9%) | 1→1 | 13→7 | 2→1 | 2→2 | 26→26 | 0 |
| L4 | B (Quyền) | 9 | 61 | 56 | −5 (−8,2%) | 1→0 | 5→2 | 0→0 | 0→0 | 55→54 | 0 |
| **Tổng** | | **34** | **180** | **159** | **−21 (−11,7%)** | 5→3 | 25→12 | 5→1 | 2→2 | 143→141 | **0** |

- Giảm cờ chủ yếu ở `R_DAY` (E2 −13) và `R_SIZE` (E3 −4); `R_CENTER` (E7) gần như không đổi (143 → 141) vì phần lớn cờ E7 là thiên lệch trung vị do chỉ thấy một mặt xe, không phải sai nhãn — xác nhận giới hạn đã nêu ở mục 4.
- Chi tiết từng box: `ket-qua/ban-giao/v5_k2/v5_k1_to_k2_diff.csv`. `script_eval.py` không dùng snapshot K2 (theo hướng dẫn trong `checks.py`).

## 6. Cập nhật tái thực hiện L4 offline & `script_eval.py` đủ 4 lô (16/16 snapshot)

- **Chuỗi L4 tái thực hiện mới (offline, không giả lập bản T lịch sử; bản cũ 88 box lưu tại `local/D_Bach/round_1/L4_legacy_88_cuboids/`):**
  - `r0_L4.csv`: 114 cuboid → **86 cờ** (`E1: 1, E2: 23, E6: 3, E7: 59`)
  - `r1_L4_T.csv`: 104 cuboid → **67 cờ** (`E1: 2, E2: 5, E7: 60`)
  - `r1_L4_K1.csv`: 98 cuboid → **60 cờ** (`E1: 1, E2: 1, E7: 58`) — kèm 9 dòng audit LiDAR (`E6: 6, E2: 2, E1: 1`)
  - `r1_L4_K2.csv` (V5 `run_d9xl_qfu` trên K1 mới): 98 cuboid → **55 cờ** (`E7: 55`, giảm `E1 1→0`, `E2 1→0`, `E7 58→55`, 0 cờ mới)
- **Tổng cờ 4 bản K1 → K2 mới (288 cuboid ≤ 50 m):** `179 → 158` (`−21`, `−11,7%`, 0 cờ mới).
- **Chạy `scripts/script_eval.py` chính thức đủ 8 snapshot `T/K1` (L1–L4) với 16 dòng `audit_log_r1.csv`:**
  - `401` cờ, `16` ca audit đối chiếu được, `5` khớp → **Recall = 31,2%**, **Precision tối thiểu = 1,2%** (`E1: 1/1 = 100%`, `E2: 2/2 = 100%`, `E6: 2/13 = 15,4%`).
- **`python -m labkit --checkpoint round-1`:** **PASS (16/16 snapshot)**.

## 7. Kết quả Vòng 2 (12/12 snapshot offline + `script_eval.py --round 2`)

- **Cờ `ket-qua/checks.py` Vòng 2 (`v0 = r1_K2` → `v1 = r2_K2`):**
  - `L1`: `28 → 18` (−35,7%) · `L2`: `38 → 33` (−13,2%) · `L3`: `37 → 25` (−32,4%) · `L4`: `55 → 44` (−20,0%)
  - **Tổng:** `158 → 120` (**−38 cờ, −24,1%**); `E2: 10→0`, `E3: 1→0`, `E6: 2→0`, `E1: 3→1`, `E7: 142→119`.
- **`scripts/script_eval.py --round 2` (đủ 8 snapshot `r2_T/K1`, 9 dòng `audit_log_r2.csv`):** `244` cờ, `9` audit đối chiếu được, `3` khớp → **Recall = 33,3%**, `E1 Recall = 100%` (`precision = 50%`), `R_PTS precision = 100%`.

## 8. Kết quả tái kiểm `ket-qua/checks.py` sau bước sửa lỗi cuối cùng trên 4 bản K2

Sau khi áp dụng 127 thao tác sửa lỗi xác thực (`90 EDIT`, `27 ADD_E5`, `10 DELETE` — chi tiết tại `ket-qua/repair_log.csv`), chạy lại `ket-qua/checks.py` trên cả 4 snapshot K2 (`r2_L1..L4_K2.csv`, tổng **297 cuboid**, **296 cuboid ≤ 50 m**):

| Snapshot K2 | Cuboid ≤ 50 m (BEFORE → AFTER) | Tổng cờ (BEFORE → AFTER) | Δ | E1 | E2 | E3 | E6 | E7 | Cờ mới phát sinh |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `r2_L1_K2.csv` | 56 → 65 | 18 → **15** | -3 (-16.7%) | 0→0 | 0→0 | 0→0 | 0→0 | 18→15 | 0 |
| `r2_L2_K2.csv` | 66 → 67 | 33 → **28** | -5 (-15.2%) | 0→0 | 0→0 | 0→0 | 0→0 | 33→28 | 0 |
| `r2_L3_K2.csv` | 60 → 66 | 25 → **19** | -6 (-24.0%) | 1→0 | 0→0 | 0→0 | 0→0 | 24→19 | 0 |
| `r2_L4_K2.csv` | 97 → 98 | 44 → **43** | -1 (-2.3%) | 0→0 | 0→0 | 0→0 | 0→0 | 44→43 | 0 |
| **Tổng cộng** | **279 → 296** | **120 → 105** | **−15 (−12,5%)** | **1→0** | **0→0** | **0→0** | **0→0** | **119→105** | **0** |

*Ghi chú: 105 cờ `E7` (`R_CENTER`) còn lại trên `checks.py` là thiên lệch trung vị LiDAR ở mặt gần hướng cảm biến (không có hộp nào bị `E7 FAIL` khi ghép đa góc nhìn camera–LiDAR trên mẫu QC5 Seed 38). Không còn bất kỳ cờ `E1`, `E2`, `E3`, hay `E6` nào trên toàn bộ 296 cuboid trong phạm vi.*
