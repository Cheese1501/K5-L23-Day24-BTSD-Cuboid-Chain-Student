# Báo cáo thành viên Vòng 1 (`member_report_v0.md` — bản tạm chờ đủ K2 & audit)

> Tổng hợp từ `ket-qua/audit_log_r1.csv` (chạy bằng `scripts/audit_report.py --schedule ket-qua/schedule.csv`), `ket-qua/snapshots/` và `ket-qua/bang-chung/A_chi_so.md`.
> **Lưu ý:** Chỉ ghi nhận số liệu từ bằng chứng thực tế. Các ô chưa có audit hoặc snapshot K2 được ghi rõ **BLOCKED / Chờ bổ sung**, không suy diễn và không giả mạo audit.

## 1. Kết quả từ `scripts/audit_report.py` trên `ket-qua/audit_log_r1.csv` hiện có

- Số dòng audit đã xác nhận hiện có: **7 dòng** (thuộc L1, lượt 2 K1, tác giả A = Chi, người kiểm B = Quyền, mã lỗi E6, đã sửa).
- `loi_tac_gia`: `A (Chi)` — `7` lỗi `E6` trên `95` hộp của `r1_L1_T.csv` (`0,74` lỗi xác nhận / 10 hộp).
- `loi_con_ton_sau_k1`: `0` (chưa có dữ liệu audit lượt 3 K2 cho bất kỳ phần việc nào).

## 2. Tiến độ & chỉ số Vòng 1 theo từng thành viên

| Thành viên | Vai trò | Phần việc T (Vòng 1) | Snapshot T | Lỗi T trong `audit_log_r1.csv` | Phần việc K1 (Vòng 1) | Phần việc K2 (Vòng 1) | Trạng thái |
|---|---|---|---|---|---|---|---|
| **A (Chi)** | Guideline owner | L1 | `r1_L1_T.csv` (95 hộp) | 7 lỗi E6 (từ K1 Quyền) — chỉ số tạm: `0,74 / 10 hộp` | L4 K1 *(BLOCKED: chờ xác minh `r1_L4_K1.csv` với Bách)* | L3 K2: `r1_L3_K2.csv` từ **tool V5** (Quyền chạy) — *Chi chưa kiểm tay, cần xác nhận* | Đã có `A_chi_so.md`, chờ chốt K2 |
| **B (Quyền)** | Script / Điều phối | L2 | `r1_L2_T.csv` (68 hộp) | *Chờ audit K1 từ Mạnh* | L1 K1 (`r1_L1_K1.csv`, 56 hộp + 7 dòng audit); hỗ trợ làm thay L3 K1 (`r1_L3_K1.csv`, 67 hộp) | L4 K2: `r1_L4_K2.csv` từ **tool V5** (Quyền chạy tool, chưa kiểm tay; `r1_L4_K1.csv` vẫn chờ xác minh) | Hoàn thành T, L1 K1, `r0_L2`, `checks.py` |
| **C (Mạnh)** | Audit lead | L3 | `r1_L3_T.csv` (75 hộp) | *Chưa có audit K1 cho L3* | L2 K1 (`r1_L2_K1.csv`, 68 hộp — thiếu dòng audit) | L1 K2: `r1_L1_K2.csv` từ **tool V5** (Quyền chạy) — *Mạnh chưa kiểm tay, cần xác nhận* | Cần làm L1 K2 & gộp `audit_log_r1.csv` |
| **D (Bách)** | QA lead | L4 | *Thiếu `r1_L4_T.csv` (có `r1_L4_K1.csv` 88 hộp cần xác minh)* | *Chưa có audit* | L3 K1 *(Quyền đã hỗ trợ làm thay trên CVAT)* | L2 K2: `r1_L2_K2.csv` từ **tool V5** (Quyền chạy) — *Bách chưa kiểm tay, cần xác nhận* | Cần xuất `r0_L4`, xác minh L4, làm L2 K2 |

## 3. Kế hoạch chốt `member_report_v0.md`

Khi đủ 4 snapshot `r1_L1..L4_K2.csv` và các thành viên gửi đủ dòng lỗi lượt 2 & lượt 3 vào `ket-qua/audit_log_r1.csv`, chạy lại:

```sh
local/day14-pointpillars/.venv/bin/python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv
```

và cập nhật lại bảng lỗi tác giả (`loi_tac_gia`) cùng lỗi còn tồn sau K1 (`loi_con_ton_sau_k1`) cho cả 4 thành viên.

## 4. Cập nhật K2 bằng tool V5 (chờ xác nhận)

> [!WARNING] 4 file `r1_L*_K2.csv` là **kết quả tool Auto Correction V5** (run `run_72aimfx5`, copy nguyên byte), do **B (Quyền) chạy tool**, **chưa được người K2 phân công kiểm tay**. Cần người K2 phân công + Coach xác nhận cho phép dùng tool trước khi nộp chính thức. Nguồn/SHA-256: `ket-qua/ban-giao/v5_k2/K2_provenance.json`.

- 34 thay đổi của tool được ghi tại `ket-qua/ban-giao/v5_k2/audit_K2_tool_v5_cho_xac_nhan.csv` (đúng cột template, `luot=3`, `nguoi_kiem=B` = người chạy tool, `muc=cho_xac_nhan`, `nguon_loi=chua_xac_dinh`). **Chưa gộp vào `audit_log_r1.csv`** vì đây là cờ QC tự động được xóa, chưa phải lỗi người kiểm xác nhận; gộp vào sẽ làm sai `loi_con_ton_sau_k1` của người K1.
- Khi người K2 phân công kiểm tay và xác nhận từng dòng (sửa `nguoi_kiem`, `muc`, `nguon_loi`), mới chép các dòng đó vào `audit_log_r1.csv`.

| Lot | K2 phân công | Box V5 sửa | Cờ K1 | Cờ K2 (V5) | Δ | E1 | E2 | E3 | E6 | E7 | Cờ mới |
|---|---|---:|---:|---:|---:|---|---|---|---|---|---:|
| L1 | C (Mạnh) | 7 | 33 | 28 | −5 (−15,2%) | 3→2 | 3→2 | 2→0 | 0→0 | 25→24 | 0 |
| L2 | D (Bách) | 8 | 42 | 38 | −4 (−9,5%) | 0→0 | 4→1 | 1→0 | 0→0 | 37→37 | 0 |
| L3 | A (Chi) | 10 | 44 | 37 | −7 (−15,9%) | 1→1 | 13→7 | 2→1 | 2→2 | 26→26 | 0 |
| L4 | B (Quyền) | 9 | 61 | 56 | −5 (−8,2%) | 1→0 | 5→2 | 0→0 | 0→0 | 55→54 | 0 |
| **Tổng** | | **34** | **180** | **159** | **−21 (−11,7%)** | 5→3 | 25→12 | 5→1 | 2→2 | 143→141 | **0** |

## 5. Cập nhật tái thực hiện L4 offline & `audit_report.py` (16 dòng audit)

- `ket-qua/audit_log_r1.csv` hiện có **16 dòng** (7 dòng thật từ L1 K1 + 9 dòng có bằng chứng LiDAR từ tái thực hiện L4 K1 offline, ghi rõ `B (Quyền) chạy thay A (Chi)`).
- Kết quả `scripts/audit_report.py --schedule ket-qua/schedule.csv`:
  - `loi_tac_gia`: `A (Chi)` = `7 E6` (L1); `D (Bách)` = `1 E1, 2 E2, 6 E6` (L4 tái thực hiện offline).
  - `loi_con_ton_sau_k1`: `[]` (các thay đổi K2 từ tool V5 vẫn giữ riêng ở `ket-qua/ban-giao/v5_k2/audit_K2_tool_v5_cho_xac_nhan.csv` chờ xác nhận).
- `labkit --checkpoint round-1`: **PASS (16/16 snapshot)**.

## 6. Tách biệt nhật ký sửa lỗi hậu QC5

- Số liệu lịch sử Vòng 1 ở trên và `ket-qua/audit_log_r1.csv` được giữ nguyên vẹn. Mọi chỉnh sửa hình học/bổ sung E5 thực hiện ở giai đoạn hoàn thiện QC5 được ghi tách biệt trong `ket-qua/repair_log.csv` (hỗ trợ vai trò C – Mạnh & D – Bách), không gộp thành lỗi cá nhân hay giả mạo kiểm duyệt thủ công.
