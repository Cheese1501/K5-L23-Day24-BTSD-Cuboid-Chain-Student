# Báo cáo thành viên Vòng 2 (`member_report_v1.md` — thực nghiệm offline, chờ xác nhận)

> [!WARNING]
> **Minh bạch thực hiện:** Toàn bộ 12 snapshot Vòng 2 (`r2_L1..L4_T/K1/K2.csv`) và 9 dòng `ket-qua/audit_log_r2.csv` được thực hiện theo phương án **tái thực hiện offline bằng dữ liệu LiDAR thật (`local/Data-VF`) + QC/Auto Correction V5 (`run_5lro94xn`)**, do **B (Quyền)** vận hành tool. Phân công chính thức giữ nguyên theo `ket-qua/schedule_r2.csv`; **không giả mạo kiểm duyệt thủ công** và cần từng thành viên + Coach xác nhận trước khi nộp chính thức. Chi tiết nguồn và SHA-256 tại `ket-qua/ban-giao/v5_r2/R2_provenance.json`.

## 1. Kết quả `scripts/audit_report.py` trên `ket-qua/audit_log_r2.csv`

- Tổng dòng audit có bằng chứng LiDAR ở Vòng 2 (`luot=2`, K1): **9 dòng** (`2 E1`, `7 E6`).
- `loi_tac_gia`:
  - `A (Chi)` — L1: `2 E1` (trên 56 hộp `r2_L1_T.csv` → `0,36` lỗi / 10 hộp).
  - `B (Quyền)` — L2: `1 E6` (trên 68 hộp `r2_L2_T.csv` → `0,15` lỗi / 10 hộp).
  - `C (Mạnh)` — L3: `5 E6` (trên 65 hộp `r2_L3_T.csv` → `0,77` lỗi / 10 hộp).
  - `D (Bách)` — L4: `1 E6` (trên 98 hộp `r2_L4_T.csv` → `0,10` lỗi / 10 hộp).
- `loi_con_ton_sau_k1`: `[]` (104 tinh chỉnh hình học K2 của Auto Correction V5 được tách riêng tại `ket-qua/ban-giao/v5_r2/v5_r2_k1_to_k2_diff.csv`, không trộn vào lỗi xác nhận thủ công).

## 2. Bảng tổng hợp theo thành viên (`schedule_r2.csv`)

| Thành viên | Vai trò | T (Vòng 2) | K1 (Vòng 2) | K2 (Vòng 2) | Lỗi T trong `audit_log_r2.csv` | Cờ `checks.py` v0 → v1 (lô T) | Trạng thái |
|---|---|---|---|---|---|---:|---|
| **A (Chi)** | Guideline owner | L1 (`r2_L1_T`, 56) | L3 (`r2_L3_K1`, 60) | L4 (`r2_L4_K2`, 97) | `2 E1` | `28 → 18` (−35,7%) | Offline/V5 — chờ xác nhận |
| **B (Quyền)** | Script / Điều phối | L2 (`r2_L2_T`, 68) | L4 (`r2_L4_K1`, 97) | L1 (`r2_L1_K2`, 56) | `1 E6` | `38 → 33` (−13,2%) | Đã chạy offline/V5 — chờ xác nhận |
| **C (Mạnh)** | Audit lead | L3 (`r2_L3_T`, 65) | L1 (`r2_L1_K1`, 56) | L2 (`r2_L2_K2`, 67) | `5 E6` | `37 → 25` (−32,4%) | Offline/V5 — chờ xác nhận |
| **D (Bách)** | QA lead | L4 (`r2_L4_T`, 98) | L2 (`r2_L2_K1`, 67) | L3 (`r2_L3_K2`, 60) | `1 E6` | `55 → 44` (−20,0%) | Offline/V5 — chờ xác nhận |

## 3. So sánh Vòng 1 (v0 = `r1_*_K2.csv`) → Vòng 2 (v1 = `r2_*_K2.csv`)

- **Tổng cờ QC Engine chính thức (`ket-qua/checks.py`):** **`158 → 120`** (**−38 cờ, −24,1%**); riêng lỗi hình học nghiêm trọng (`E1, E2, E3, E6`) giảm từ **`16 → 1`** (**−93,8%**): `E2: 10→0`, `E3: 1→0`, `E6: 2→0`, `E1: 3→1`.
- **Chỉ số hình học V5 K1→K2 (`run_5lro94xn`, 104 box tinh chỉnh):** `surface_residual_m: 0,2485 → 0,1475 m` (−40,6%), `ground_error_m: 0,1138 → 0,0929 m` (−18,3%), `containment: 0,9527 → 0,9566`, `0` cờ mới phát sinh.

## 4. Hậu kiểm & sửa lỗi tự động trên bộ K2 cuối (tách biệt hoàn toàn với `audit_log_r2.csv`)

- **Phân công giữ nguyên:** A (Chi) · B (Quyền) · C – Audit Lead (Hồ Đăng Mạnh) · D – QA Lead (Phạm Gia Bách). Không sửa đổi `ket-qua/audit_log_r2.csv` và không tự ký thay thành viên; kết quả nghiệm thu thực tế do nhóm xác nhận sau đó đạt **60/60 PASS, 24/24 frame** → **RELEASE** (theo ủy quyền QC5 của Coach cho nhóm, chi tiết tại `ket-qua/decision.md` và `ket-qua/qc5_member_confirmation.json`).
- **Tác động trên 4 snapshot K2 cuối (`r2_L1..L4_K2.csv`):** Thực hiện 127 thao tác (`90 EDIT`, `27 ADD_E5`, `10 DELETE E6`), nâng số cuboid hợp lệ ≤ 50 m từ `279 → 296`, giảm cờ `checks.py` từ `120 → 105` (**0 cờ E1/E2/E3/E6**), giảm E5 FAIL đề xuất từ `3 → 0` và box FAIL từ `4 → 1` (`QC007` false-positive). Nguồn & SHA-256 trước/sau khóa tại [provenance.json](provenance.json) và [repair_log.csv](repair_log.csv).

- **Đồng bộ chốt v1 cuối:** 28/28 snapshot · **297 cuboid** (`296 ≤ 50 m`) · Cờ `checks.py`: **`158 → 120 → 105`** (`L1: 15, L2: 28, L3: 19, L4: 43`, `0` cờ `E1/E2/E3/E6`) · QC5: **60/60 PASS**, **24/24 frame**, quyết định **RELEASE** · Gold: **N/A**.
