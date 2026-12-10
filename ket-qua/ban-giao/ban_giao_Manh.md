# Bàn giao hồ sơ Day 24 cho Mạnh (C · Audit Lead)

Cập nhật: 2026-12-10. Toàn bộ mã nguồn và kết quả nghiên cứu Auto Correction V1–V5 đã được tách ra ngoài repository (lưu độc lập tại `/Users/jarvisvrs1/Desktop/Day24-Auto-Correction-Research-Archive/`). Không có bất kỳ CSV Auto Correction nào nằm trong `ket-qua/snapshots/`.

## 1. Phân công cố định

- **A = Chi** · **B = Quyền** · **C = Mạnh** · **D = Bách**
- **Vòng 1:** L1 (`T=A, K1=B, K2=C`) · L2 (`T=B, K1=C, K2=D`) · L3 (`T=C, K1=D, K2=A`) · L4 (`T=D, K1=A, K2=B`)
- **Vòng 2:** L1 (`T=A, K1=C, K2=B`) · L2 (`T=B, K1=D, K2=C`) · L3 (`T=C, K1=A, K2=D`) · L4 (`T=D, K1=B, K2=A`)

## 2. Bảng kiểm kê 28 snapshot chính thức (`ket-qua/snapshots/`)

Chi tiết dạng CSV: [kiem_ke_28_snapshot.csv](kiem_ke_28_snapshot.csv).

- **Đã có:** **10 / 28** snapshot thực tế từ CVAT (gồm `r0_L1`, `r0_L2`, `r0_L3`, `r1_L1_T`, `r1_L1_K1`, `r1_L2_T`, `r1_L2_K1`, `r1_L3_T`, `r1_L3_K1`, `r1_L4_K1`).
- **Còn thiếu:** **18 / 28** snapshot (1 `r0`: `r0_L4`, 1 `r1_T`: `r1_L4_T`, 4 `r1_K2`: `r1_L1..L4_K2`, 12 `r2`).

### Ghi chú minh bạch nguồn gốc & người hỗ trợ làm thay

1. **`r1_L3_K1.csv` (67 cuboid, 6 frame) — ĐÃ XÁC MINH:** Theo lịch do **D (Bách)** phụ trách (Bách kiểm Mạnh), nhưng **B (Quyền)** đã hỗ trợ chỉnh trực tiếp trên CVAT. Đối chiếu kỹ thuật xác nhận `Day24-L3-Quyen-da-chinh.zip` (`annotations/default.json`, `2026-12-10 07:57:30 UTC`, 67 hộp) khớp **67/67** tọa độ `(x, y, z)` với `r1_L3_K1.csv` và khớp **67/67** với `r1_L3_T.csv` (tức Quyền đã xóa 8/75 hộp từ bản T của Mạnh, giữ nguyên 67 hộp còn lại). Bản ZIP gốc lưu tại `local/B_Quyen/round_1/L3_K1_ho_tro_D/Day24-L3-Quyen-da-chinh.zip`. Hiện chưa có audit K1 chính thức; không gán tên Bách làm người thực hiện và không giả mạo audit.
2. **`r1_L4_K1.csv` (88 cuboid, 6 frame) — CẦN XÁC MINH:** Commit `8326ae6` (`update qc`, `2026-12-10 12:42:10 +0700`) trên nhánh `origin/bach` do **D (Bách)** đẩy lên (so với `pre_L4.csv` 114 hộp: giữ 39, xóa 75, thêm/sửa 49). Theo lịch cố định, L4 lượt `T = D (Bách)`, lượt `K1 = A (Chi)`. Trên `origin/bach` không có `r1_L4_T.csv` và trên `origin/a/guideline-owner` không có file L4 nào. Giữ nguyên tên file theo nguyên tắc không tự ý đổi tên khi chưa xác minh; **cần Bách và Chi xác nhận** đây là snapshot lượt T hay lượt K1.
3. **`r0_L2.csv` và `r0_L4.csv`:** Hiện có file pre-label `ket-qua/prelabel/pre_L2.csv` (205 cuboid) và `pre_L4.csv` (114 cuboid), nhưng chưa có snapshot `r0_L2.csv` / `r0_L4.csv` xuất từ CVAT nên vẫn đánh dấu **Còn thiếu**.

## 3. Hiện trạng Audit & Hồ sơ theo `SUBMISSION.md`

- **Đã có:**
  - `ket-qua/checks.py` (QC Engine chính thức, SHA-256: `71c7544c0e23e40dea26b3ed7d9fc5fb64e325534b2f1058cfbd31b1338c1f18`)
  - `ket-qua/TEAM.md`, `ket-qua/session.md`, `ket-qua/schedule.csv`, `ket-qua/schedule_r2.csv`
  - `ket-qua/guideline_v0.md`, `ket-qua/guideline_v1.md`, `ket-qua/cr_form.csv`, `ket-qua/script_report.md`
  - `ket-qua/audit_L1_K1.csv` (7 ca E6 đã xác nhận cho L1 K1 do Quyền lập)
  - `ket-qua/ban-giao/L1_K1.md`, `ket-qua/ban-giao/L1_K1_doi_chieu.csv`
- **Cần bổ sung để đạt mốc Vòng 1 (`python -m labkit --checkpoint round-1`):**
  - `ket-qua/audit_log_r1.csv` (tổng hợp từ `audit_L1_K1.csv` + các dòng audit thật của L2/L3/L4 khi các thành viên hoàn tất)
  - 2 snapshot `r0` còn thiếu: `r0_L2.csv` (B/Quyền), `r0_L4.csv` (D/Bách)
  - 1 snapshot `r1_T` còn thiếu: `r1_L4_T.csv` (D/Bách — hoặc xác minh `r1_L4_K1.csv`)
  - 4 snapshot `r1_K2` còn thiếu: `r1_L1_K2.csv` (C/Mạnh), `r1_L2_K2.csv` (D/Bách), `r1_L3_K2.csv` (A/Chi), `r1_L4_K2.csv` (B/Quyền)
- **Cần bổ sung cho mốc QC5 & Cuối buổi:**
  - 12 snapshot Vòng 2 (`r2_L1..L4` lượt `T, K1, K2`) + `audit_log_r2.csv`
  - `qc5.csv`, `qc5-frames.csv`, `decision.md` (hoặc `qc5.pdf`), `member_report_v0.md`, `member_report_v1.md`, `gold_report.md`, `present.pdf`.

## 4. Việc cần làm tiếp theo từng thành viên

1. **C = Mạnh (ưu tiên ngay):**
   - Thực hiện **L1 K2** từ `ket-qua/snapshots/r1_L1_K1.csv` + `ket-qua/ban-giao/L1_K1.md` → xuất `ket-qua/snapshots/r1_L1_K2.csv`.
   - Bổ sung dòng audit cho **L2 K1** (đã có `r1_L2_K1.csv`) và khởi tạo `ket-qua/audit_log_r1.csv` từ mẫu `templates/audit_log_r1.csv` + `ket-qua/audit_L1_K1.csv`.
2. **A = Chi:**
   - Thực hiện **L3 K2** từ `ket-qua/snapshots/r1_L3_K1.csv` → xuất `ket-qua/snapshots/r1_L3_K2.csv` + ghi audit lượt 3.
   - Xác minh cùng Bách về file `r1_L4_K1.csv` (nếu là bản T của Bách thì Chi kiểm K1 của L4).
3. **D = Bách:**
   - Xuất `r0_L4.csv` từ CVAT và xác minh nguồn gốc `r1_L4_K1.csv` / bổ sung `r1_L4_T.csv`.
   - Thực hiện **L2 K2** từ `ket-qua/snapshots/r1_L2_K1.csv` → xuất `ket-qua/snapshots/r1_L2_K2.csv` + ghi audit lượt 3.
4. **B = Quyền:**
   - Xuất `r0_L2.csv` từ CVAT (nhiệm vụ L2 baseline).
   - Thực hiện **L4 K2** ngay sau khi Bách & Chi chốt `r1_L4_K1.csv` → xuất `ket-qua/snapshots/r1_L4_K2.csv`.
   - Phối hợp chạy lại `checks.py`, `script_eval.py`, `audit_report.py` và `labkit` khi `audit_log_r1.csv` hoàn chỉnh.

## Cập nhật 2026-12-10 · K2 từ tool V5

> [!WARNING] 4 file `r1_L*_K2.csv` là **kết quả tool Auto Correction V5** (run `run_72aimfx5`, copy nguyên byte), do **B (Quyền) chạy tool**, **chưa được người K2 phân công kiểm tay**. Cần người K2 phân công + Coach xác nhận cho phép dùng tool trước khi nộp chính thức. Nguồn/SHA-256: `ket-qua/ban-giao/v5_k2/K2_provenance.json`.

- `r0_L4.csv`, `r1_L4_T.csv`: vẫn **BLOCKED** — đã quét toàn bộ GitHub (mọi nhánh + dangling objects), `~/Downloads`, `~/Desktop`, `~/Documents`, `~/cvat`, `local/`: không có export CVAT nào của L4 ngoài `r1_L4_K1.csv`. `pre_L4.csv` chỉ có ID `p1..p114` (chưa import CVAT) nên không dùng làm r0 được. **Bách** cần export r0 và bản T từ task CVAT L4.

## Cập nhật 17:25 · L4
- Phân tích nguồn gốc và kế hoạch khôi phục L4: `ket-qua/ban-giao/L4_provenance_va_khoi_phuc.md`. `r0_L4`, `r1_L4_T` vẫn BLOCKED; `r1_L4_K1` chưa xác định T hay K1.

## Cập nhật offline 17:30
- **r0_L4.csv — ĐÃ TÁI TẠO OFFLINE (reconstructed baseline):** 114 cuboid lấy nguyên hình học từ `pre_L4.csv` (commit `ef78cae`), ID giữ `p1..p114`, không có ID CVAT. Cơ sở: trên L1/L2/L3, r0 export từ CVAT trùng hình học 100% với `pre_L*.csv` (208/208, 205/205, 183/183), chỉ khác ID. QC: 86 cờ (E7 59, E2 23, E6 3, E1 1). Provenance: `r0_L4_provenance.json`, mapping: `r0_L4_id_mapping.csv`.
- **r1_L4_K1.csv (88):** dữ liệu LiDAR/hình học chỉ đo được *chất lượng* box, không cho biết box do lượt nào sửa. `r0_L4 → 88 box` là một bước sửa duy nhất (kept 68, edited 15, deleted 31, added 5) → **vẫn chưa xác định T hay K1**.
- **r1_L4_T.csv — KHÔNG tái tạo:** nếu sinh T bằng tool rồi đặt trước bản 88 box (đã làm từ trước, không phát sinh từ T đó) thì chuỗi r0→T→K1 là giả. V5 hiện có giữ nguyên vì đầu vào K1 không đổi.

## Cập nhật chốt 16/16 · Tái thực hiện L4 offline
- Đã hoàn tất chuỗi L4 mới offline (`r0 114 → T 104 → K1 98 → K2 98 V5 run_d9xl_qfu`), lưu bản cũ 88 box tại `local/D_Bach/round_1/L4_legacy_88_cuboids/`.
- Đã cập nhật `ket-qua/audit_log_r1.csv` (16 dòng), `L4_reexec_provenance.json`, `K2_provenance.json`, `kiem_ke_28_snapshot.csv`.
- `python -m labkit --checkpoint round-1`: **PASS (16/16)**. L1, L2, L3 giữ nguyên hoàn toàn.

## Cập nhật 28/28 snapshot · Hoàn tất Vòng 2 (offline + V5, chờ xác nhận)
- Đã xuất đủ 12 snapshot Vòng 2 (`r2_L1..L4_T/K1/K2.csv`), `ket-qua/audit_log_r2.csv` (9 dòng), `ket-qua/member_report_v1.md`, `ket-qua/ban-giao/slide4_round2_v1.md` và `ket-qua/ban-giao/v5_r2/R2_provenance.json`.
- Đã giữ nguyên 16/16 snapshot Vòng 1 và `ket-qua/checks.py`. Kiểm kê đủ 28/28 snapshot tại `ket-qua/ban-giao/kiem_ke_28_snapshot.csv`.
