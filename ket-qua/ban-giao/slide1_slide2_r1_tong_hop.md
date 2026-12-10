# Tổng hợp bằng chứng & nội dung Slide 1, Slide 2 (Vòng 1 · số tạm từ snapshot thật)

> Nguồn dữ liệu: **chỉ sử dụng snapshot thực tế của 4 thành viên trên CVAT** (nhánh `quyen/prelabel`, `a/guideline-owner`, `manh/round1-L3`, `manh/audit-lead`, `bach`). **Không dùng bất kỳ kết quả Auto Correction nào.**
> Các số liệu dưới đây là **số tạm trước khi có đủ 4 snapshot `r1_*_K2.csv`**; số chốt cuối cùng sẽ tính lại trên `r1_L<n>_K2.csv` khi hoàn tất lượt K2.

---

## Slide 1 · Pre-label 24 frame & Chi phí chỉnh sửa (`scripts/prelabel.py cost`)

### 1.1. Tổng quan pre-label PointPillars (4 phần việc, 24 frame, ≤ 50 m)

Nguồn: [A_v0_doi_chieu.md](../bang-chung/A_v0_doi_chieu.md) và `ket-qua/prelabel/pre_L1..L4.csv`.

| Phần việc | Số frame | Pre-label | Car / Cyclist / Ped | Cờ E2 đáy (pre) | Cờ E3 kích thước | Cờ E6 < 5 điểm |
|---|---:|---:|---|---:|---:|---:|
| L1 | 6 | 208 | 108 / 86 / 14 | 85 | 6 | 4 |
| L2 | 6 | 205 | 142 / 45 / 18 | 99 | 5 | 4 |
| L3 | 6 | 183 | 133 / 42 / 8 | 75 | 6 | 3 |
| L4 | 6 | 114 | 110 / 3 / 1 | 23 | 0 | 3 |
| **Tổng** | **24** | **710** | **493 / 176 / 41** | **282** | **17** | **14** |

- Pre-label PointPillars không có lớp `Truck`/`Bus` (0/710) và không bật `occluded=1` (0/710).

### 1.2. Chi phí sửa thực tế theo từng phần việc (đo bằng `scripts/prelabel.py cost`)

| Phần việc | So sánh (bản đầu → bản sau) | Pre | Final | Accept (giữ) | Edit (sửa) | Delete (xóa) | Missed (thêm) | Chi phí sửa | Vẽ từ đầu | Tiết kiệm | Ghi chú nguồn |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| L1 (T) | `r0_L1` → `r1_L1_T` | 208 | 95 | 88 | 6 | 114 | 1 | 38,2 | 95 | 59,8% | Chính thức (Chi/A) |
| L1 (K1) | `r0_L1` → `r1_L1_K1` | 208 | 56 | 49 | 5 | 154 | 2 | 50,7 | 56 | 9,5% | Chính thức (Quyền/B) |
| L2 (T) | `pre_L2`* → `r1_L2_T` | 205 | 68 | 57 | 4 | 144 | 7 | 52,2 | 68 | 23,2% | *Tạm dùng `pre_L2` (thiếu `r0_L2`) |
| L2 (K1) | `pre_L2`* → `r1_L2_K1` | 205 | 68 | 43 | 18 | 144 | 7 | 59,2 | 68 | 12,9% | *Tạm dùng `pre_L2` (Mạnh/C) |
| L3 (T) | `r0_L3` → `r1_L3_T` | 183 | 75 | 54 | 13 | 116 | 8 | 49,3 | 75 | 34,3% | Chính thức (Mạnh/C) |
| L3 (K1) | `r0_L3` → `r1_L3_K1` | 183 | 67 | 49 | 11 | 123 | 7 | 49,4 | 67 | 26,3% | Quyền/B hỗ trợ thay Bách/D |
| L4 (K1?) | `pre_L4`* → `r1_L4_K1` | 114 | 88 | 68 | 15 | 31 | 5 | 21,8 | 88 | 75,2% | *Thiếu `r0_L4`, `r1_L4_T`; chờ Bách/Chi xác minh |

### 1.3. Bằng chứng nguyên nhân chính (từ soát camera L1 của Chi — [A_slide1_L1.md](../bang-chung/A_slide1_L1.md))

- **Delete (114/208 ở L1 lượt T):** 87 hộp ma trên bụi/cây, 16 xe hai bánh đỗ không người, 6 hộp trùm xe ego (1/frame), 3 hộp nằm trong thân xe khác, 2 mảnh dính xe buýt. Riêng lớp `Cyclist` bị xóa 66/86 (77%).
- **Missed:** Pre-label thiếu hoàn toàn `Truck`/`Bus` (ví dụ xe buýt ở `s01f18` được vẽ mới ở L1).
- **Edit:** Chủ yếu sửa đáy chạm mặt đường (E2, R-N38-04) và căn lại kích thước/tâm trên CVAT.
- **Tài liệu bằng chứng đã gom trong `ket-qua/bang-chung/`:**
  - [A_L1_soat_camera.csv](../bang-chung/A_L1_soat_camera.csv) (212 dòng soát camera L1)
  - [A_slide1_L1.md](../bang-chung/A_slide1_L1.md) (bảng accept/edit/delete/missed L1)
  - [A_v0_doi_chieu.md](../bang-chung/A_v0_doi_chieu.md) (đối chiếu guideline v0 trên 4 phần việc)
  - [A_chi_so.md](../bang-chung/A_chi_so.md) (chỉ số cải thiện cá nhân của A)

---

## Slide 2 · Dây chuyền kiểm cuboid & tiến độ bàn giao Vòng 1

Nguồn dàn ý: `local/slide_b.md`, [TEAM.md](../TEAM.md), [session.md](../session.md), [schedule.csv](../schedule.csv), [schedule_r2.csv](../schedule_r2.csv).

- **Cấu trúc dây chuyền:** 24 frame chia 4 phần việc (6 frame/phần), xoay vòng độc lập `T → K1 → K2` (`SEED = 38`, `SHA256 = d40f108cd725e3d85825f9c40b074b02043e7617749a9cf99e4a0a397a38a359`).
- **Phân công K1 chính thức (Vòng 1):**
  - L1: **Quyền (B) kiểm Chi (A)** → Đã hoàn tất snapshot `r1_L1_K1.csv` (95 → 56 hộp) + [audit_L1_K1.csv](../audit_L1_K1.csv) (7 ca E6) + [L1_K1.md](L1_K1.md).
  - L2: **Mạnh (C) kiểm Quyền (B)** → Đã hoàn tất snapshot `r1_L2_K1.csv` (68 → 68 hộp, sửa 14 hộp); còn thiếu dòng audit K1.
  - L3: **Bách (D) kiểm Mạnh (C)** → **Quyền (B) hỗ trợ làm thay Bách (D)** (`r1_L3_K1.csv`, 75 → 67 hộp, khớp 67/67 với `Day24-L3-Quyen-da-chinh.zip`); còn thiếu audit K1.
  - L4: **Chi (A) kiểm Bách (D)** → Hiện chỉ có `r1_L4_K1.csv` (88 hộp) do **Bách (D)** commit trên `origin/bach` (`8326ae6`), chưa có `r1_L4_T.csv` và chưa có xác nhận từ Chi (A).
- **Lượt K2 Vòng 1:** Còn thiếu cả 4 file (`r1_L1_K2` của Mạnh, `r1_L2_K2` của Bách, `r1_L3_K2` của Chi, `r1_L4_K2` của Quyền).
- **Mốc audit Vòng 1:** Mới có 1 file audit cục bộ `ket-qua/audit_L1_K1.csv` (7 dòng); chưa có file tổng hợp `ket-qua/audit_log_r1.csv`.
