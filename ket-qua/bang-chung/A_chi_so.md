# Chỉ số cải thiện của A (chốt trước vòng 2, gửi C)

**Chỉ số:** số lỗi đã xác nhận do tác giả để lại ở L1 trên 10 hộp của snapshot tác giả.

- Tử số: số dòng duy nhất (frame, box_id, ma_loi) trong `audit_log_rN.csv` có `lat=L1` và `nguon_loi=T`.
- Mẫu số: số hộp trong `rN_L1_T.csv`. Vòng 1 là 95 hộp.
- Cùng định nghĩa, đơn vị và phần việc ở cả hai vòng, vì A là T của L1 ở vòng 1 lẫn vòng 2.

| | Vòng 1 | Mục tiêu vòng 2 | Vòng 2 |
|---|---|---|---|
| Lỗi T trên 10 hộp L1 | *X₁ = (điền khi C gom xong `audit_log_r1.csv`)* | **≤ X₁ / 2** (giảm ít nhất một nửa) | |

**Điểm yếu vòng 1 (có số):** A xuất `r1_L1_T.csv` khi còn 37 hộp đã đánh dấu `can_xem` và 3 chỗ nghi thiếu Pedestrian chưa xử lý (`A_L1_soat_camera.csv`). `rule_clutter` còn gắn cờ 30/95 hộp trong bản T, trong đó 24 hộp nằm trong nhóm `can_xem`.

**Hành động vòng 2 (đo được):**
1. Trước khi xuất `r2_L1_T.csv`, chạy `checks.py` (kèm `rule_ego`, `rule_clutter`) và xử lý 100% hộp có cờ trên camera. Mỗi cờ được giữ lại phải ghi lý do vào bảng soát.
2. Đóng hết hàng `can_xem` và `them` trong bảng soát camera L1: 0 hàng còn mở khi xuất.
3. Áp dụng các đề xuất `da_duyet` trong `guideline_v1.md`. Riêng ĐX-03: 0 hộp ego trong `r2_L1_T.csv`.

Đo: `python local/chi_so_A.py ket-qua/audit_log_rN.csv ket-qua/snapshots/rN_L1_T.csv`.
