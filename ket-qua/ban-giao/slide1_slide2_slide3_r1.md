# Nội dung Slide 1, Slide 2 và Slide 3 (Vòng 1 · dữ liệu thật)

> Chỉ sử dụng dữ liệu thực tế từ 10 snapshot CVAT Vòng 1 hiện có (`r0_L1..L3`, `r1_L1..L3_T`, `r1_L1..L4_K1`), `ket-qua/audit_log_r1.csv`, `ket-qua/bang-chung/` và `ket-qua/checks.py`. Slide 1–3 dựa trên dữ liệu người làm; riêng K2 dùng kết quả tool Auto Correction V5 (đánh dấu rõ, chờ xác nhận). Các số liệu chốt cuối cùng sẽ cập nhật sau khi đủ 4 file `r1_*_K2.csv` và đầy đủ `audit_log_r1.csv`.

---

## Slide 1 · Pre-label 24 frame & Chi phí chỉnh sửa

- **Đầu vào pre-label PointPillars:** 24 frame (6 frame/lô), tổng **710 cuboid** trong 50 m (`493 Car`, `176 Cyclist`, `41 Pedestrian`, `0 Truck`, `0 Bus`, `0 occluded=1`).
- **Kết quả đo thực tế bằng `scripts/prelabel.py cost`:**

| Phần việc | Cặp so sánh | Pre | Final | Accept | Edit | Delete | Missed | Chi phí sửa | Vẽ từ đầu | Tiết kiệm | Trạng thái |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| L1 (T) | `r0_L1` → `r1_L1_T` | 208 | 95 | 88 | 6 | 114 | 1 | 38,2 | 95 | 59,8% | Thật (Chi) |
| L1 (K1) | `r0_L1` → `r1_L1_K1` | 208 | 56 | 49 | 5 | 154 | 2 | 50,7 | 56 | 9,5% | Thật (Quyền) |
| L2 (T) | `r0_L2` → `r1_L2_T` | 205 | 68 | 57 | 4 | 144 | 7 | 52,2 | 68 | 23,2% | Thật (Quyền) |
| L2 (K1) | `r0_L2` → `r1_L2_K1` | 205 | 68 | 43 | 18 | 144 | 7 | 59,2 | 68 | 12,9% | Thật (Mạnh) |
| L3 (T) | `r0_L3` → `r1_L3_T` | 183 | 75 | 54 | 13 | 116 | 8 | 49,3 | 75 | 34,3% | Thật (Mạnh) |
| L3 (K1) | `r0_L3` → `r1_L3_K1` | 183 | 67 | 49 | 11 | 123 | 7 | 49,4 | 67 | 26,3% | Quyền hỗ trợ D |
| L4 (K1?) | `pre_L4`* → `r1_L4_K1` | 114 | 88 | 68 | 15 | 31 | 5 | 21,8 | 88 | 75,2% | *Thiếu `r0_L4`, `r1_L4_T` |

- **Điểm nổi bật (từ [A_slide1_L1.md](../bang-chung/A_slide1_L1.md)):**
  - Tỷ lệ xóa cao (L1 xóa 114/208 ở lượt T, riêng Cyclist xóa 66/86 = 77%) chủ yếu do hộp ma trên bụi cây/hàng rào (87), xe hai bánh đỗ không người (16) và hộp trùm xe ego (6).
  - Pre-label bỏ sót hoàn toàn `Truck`/`Bus` nên nhóm phải vẽ mới xe buýt/xe tải trên CVAT.

---

## Slide 2 · Dây chuyền kiểm cuboid Vòng 1 (`T → K1 → K2`)

- **Cấu trúc cố định (`SEED=38`):** 4 thành viên (`A=Chi`, `B=Quyền`, `C=Mạnh`, `D=Bách`), 24 frame chia 4 lô 6 frame, xoay vòng kiểm chéo độc lập:
  - **L1:** `T=Chi → K1=Quyền → K2=Mạnh` (`r0`, `T`, `K1` đã xong; `K2` = tool V5, chờ Mạnh xác nhận).
  - **L2:** `T=Quyền → K1=Mạnh → K2=Bách` (`r0`, `T`, `K1` đã xong; `K2` = tool V5, chờ Bách xác nhận).
  - **L3:** `T=Mạnh → K1=Bách (Quyền hỗ trợ thay) → K2=Chi` (`r0`, `T`, `K1` đã xong; `K2` = tool V5, chờ Chi xác nhận).
  - **L4:** `T=Bách → K1=Chi → K2=Quyền` (thiếu `r0_L4`, `r1_L4_T`; `r1_L4_K1` do Bách commit cần xác minh với Chi; `K2` = tool V5, chờ Quyền xác nhận).
- **Tiến độ snapshot Vòng 1:** **15 / 16** file có mặt (`r0`: 4/4 — `r0_L4` tái tạo offline từ pre_L4, `T`: 3/4, `K1`: 4/4, `K2`: 4/4 — cả 4 K2 là tool V5, chờ xác nhận). Thiếu thật: `r1_L4_T.csv` (Bách).

---

## Slide 3 · Phân tích lỗi Vòng 1 & Đề xuất cải tiến Guideline (`v0 → v1`)

- **Phân bố cờ QC Engine chính thức (`ket-qua/checks.py`) trên 4 bản K1 (278 cuboid ≤ 50 m):**
  - Tổng **180 cờ**: `E7 = 143` (79,4%), `E2 = 25` (13,9%), `E1 = 5` (2,8%), `E3 = 5` (2,8%), `E6 = 2` (1,1%).
  - Riêng cờ đáy `E2` đã giảm mạnh qua lượt sửa tay của nhóm: từ `259` cờ trên `r0_L1..L3` xuống `45` cờ trên `r1_L1..L3_T` và còn `20` cờ trên `r1_L1..L3_K1` (giảm **92,3%** cờ E2 so với pre-label).
- **Audit thực tế hiện có (`ket-qua/audit_log_r1.csv`):**
  - 7 ca đã xác nhận ở L1 K1 (đều là `E6` — hộp ma trên bụi cây/hàng rào/xe đỗ, nguồn lỗi T, đã xóa sửa).
  - `scripts/script_eval.py` trên cặp L1–L3: `recall = 2/7 (28,6%)` vì `R_PTS` chỉ bắt hộp `< 5` điểm, bỏ sót 5/7 hộp ma `≥ 5` điểm.
- **4 đề xuất sửa Guideline trong [cr_form.csv](../cr_form.csv) (trạng thái `cho_duyet`):**
  1. **ĐX-01 (`R-N38-02`):** Xóa hộp ma trên bụi cây/hàng rào/cột dù `≥ 5` điểm nếu camera không thấy vật (bằng chứng: 87/208 hộp L1 là bụi cây; `rule_clutter` bắt 91/114).
  2. **ĐX-02 (`R-N38-07`):** Chỉ gán `Cyclist` khi có người ngồi lái, không gán xe đỗ không người (bằng chứng: 16 hộp xe đỗ ở L1).
  3. **ĐX-03 (`R-N38-08`):** Xóa hộp trùm gốc tọa độ / cách gốc `< 2,5 m` là xe ego (`rule_ego` bắt 6/6 ở L1).
  4. **ĐX-04 (`R-N38-05`):** Gộp xe dài (`Bus`/`Truck`) thành 1 hộp nguyên khối, xóa mảnh dính trên thân.
- **Ghi chú:** Số liệu Slide 3 cho L2, L3, L4 sẽ được bổ sung ngay khi các thành viên hoàn tất K2 và gửi đủ dòng audit vào `ket-qua/audit_log_r1.csv`.

### Slide 3 (bổ sung) · K1 → K2 bằng tool V5 (chờ xác nhận)

| Lot | K2 phân công | Box V5 sửa | Cờ K1 | Cờ K2 (V5) | Δ | E1 | E2 | E3 | E6 | E7 | Cờ mới |
|---|---|---:|---:|---:|---:|---|---|---|---|---|---:|
| L1 | C (Mạnh) | 7 | 33 | 28 | −5 (−15,2%) | 3→2 | 3→2 | 2→0 | 0→0 | 25→24 | 0 |
| L2 | D (Bách) | 8 | 42 | 38 | −4 (−9,5%) | 0→0 | 4→1 | 1→0 | 0→0 | 37→37 | 0 |
| L3 | A (Chi) | 10 | 44 | 37 | −7 (−15,9%) | 1→1 | 13→7 | 2→1 | 2→2 | 26→26 | 0 |
| L4 | B (Quyền) | 9 | 61 | 56 | −5 (−8,2%) | 1→0 | 5→2 | 0→0 | 0→0 | 55→54 | 0 |
| **Tổng** | | **34** | **180** | **159** | **−21 (−11,7%)** | 5→3 | 25→12 | 5→1 | 2→2 | 143→141 | **0** |

- Thông điệp: tool sửa được lỗi đáy/kích thước có bằng chứng điểm (E2 25→12, E3 5→1) nhưng **không** giải quyết E7 (143→141) — cờ E7 chủ yếu do hạn chế của luật `R_CENTER`, cần sửa luật/guideline chứ không phải sửa nhãn.

---

## Cập nhật chốt Vòng 1 (16/16 snapshot — `labkit --checkpoint round-1` PASS)

- **L4 tái thực hiện offline (không giả lập bản T lịch sử; bản 88 box cũ lưu riêng):**
  - `r0_L4 (114) → r1_L4_T (104) → r1_L4_K1 (98) → r1_L4_K2 (98, V5 run_d9xl_qfu)`.
  - Chi phí sửa (`prelabel.py cost`): `r0 → T` tiết kiệm **90,9%** (`chi_phi_sua = 9,5`), `r0 → K1` tiết kiệm **86,9%** (`12,8`), `r0 → K2` tiết kiệm **86,4%** (`13,3`).
  - Cờ QC V1 L4: `86 (r0) → 67 (T) → 60 (K1) → 55 (K2)`.
- **Đánh giá `script_eval.py` đủ 4 lô (L1–L4, 16 dòng audit):** `401` cờ, `5/16` khớp (`Recall = 31,2%`, `E1 = 100%`, `E2 = 100%`, `E6 = 15,4%`).
- **Lưu ý minh bạch:** 4 bản `r1_L*_K2.csv` (tool V5) và chuỗi L4 tái thực hiện offline đều được ghi rõ provenance tại `ket-qua/ban-giao/L4_reexec_provenance.json` và `ket-qua/ban-giao/v5_k2/K2_provenance.json`, cần xác nhận trước khi nộp chính thức.
