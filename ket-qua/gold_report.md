# Báo cáo đối chiếu Gold · Day 24 · BTSD

**Trạng thái: CHƯA ĐÁNH GIÁ (N/A) — cập nhật ngày 10/12/2026.** Chưa nhận bảng kết quả Gold do Coach công bố. Không suy diễn hoặc tự tạo dữ liệu Gold từ bộ nhãn của nhóm hoặc LiDAR.

## 1. Bộ snapshot K2 vòng 2 đã hoàn thiện dự kiến đối chiếu

Bộ snapshot AFTER trên nhánh `manh/cd-final` (tách từ commit gốc `dde8ca17610afc56881e72c8e611f6e260392136`; nhật ký thay đổi và băm BEFORE tại `ket-qua/provenance.json`):

| Snapshot | SHA-256 AFTER (`local/day24_cd/qc5/plan.json`) |
|---|---|
| r2_L1_K2.csv (AFTER) | `514be9d5e7fc268acd521ea3604ffd267a699bf0ef5d3de7ac74119375a9339b` |
| r2_L2_K2.csv (AFTER) | `144725afbed3154a958e8aa4f0ac902800e16a097bbc9026ff3d750771416a2c` |
| r2_L3_K2.csv (AFTER) | `c8a3a084e755a7b6a5c21b48deb3c1e6b413c00e155161f812648a8688b0215a` |
| r2_L4_K2.csv (AFTER) | `17be3bc70c3683b6242e20c2cc196a072bc6b42d8627d1a2e1e46ad41ee7a878` |

Tổng **297 dòng** (296 cuboid trong phạm vi 50 m). QC5 Seed 38 đã kiểm 60 mẫu (xác nhận thực tế của nhóm: **60/60 PASS**, 0 FAIL; đề xuất máy gốc bảo tồn trong `qc5-auto-boxes.csv`) và quét **24/24 frame** (0 E5). Quyết định QC5 hiện tại: **RELEASE** (theo ủy quyền nghiệm thu QC5 của Coach cho nhóm; chi tiết tại `ket-qua/decision.md`).

## 2. Kết quả Coach chiếu

| Lớp | Số hộp Gold | TP | FP | FN | F1 |
|---|---:|---:|---:|---:|---:|
| Car | N/A | N/A | N/A | N/A | N/A |
| Truck | N/A | N/A | N/A | N/A | N/A |
| Bus | N/A | N/A | N/A | N/A | N/A |
| Cyclist | N/A | N/A | N/A | N/A | N/A |
| Pedestrian | N/A | N/A | N/A | N/A | N/A |
| F1 có trọng số theo số hộp Gold | N/A | — | — | — | N/A |

Ghép đúng lớp và BEV-IoU ≥ 0,50. F1 = 2TP/(2TP+FP+FN) khi mẫu số khác 0; F1 nhóm lấy trọng số theo số hộp Gold từng lớp.

| Chỉ số hình học | Kết quả Gold | Tiêu chí |
|---|---|---|
| E7 trên cặp ghép | N/A | BEV-IoU từ 0,50 đến dưới 0,70 |
| Ca ngược đầu | N/A | Góc lệch > 90° |
| Sai số đáy trung bình | N/A | ≤ 0,20 m |
| Sai số kích thước trung bình | N/A | ≤ 15%; lấy sai số tương đối lớn nhất của l/w/h từng cặp rồi tính trung bình |

## 3. Chuyển tiếp theo Gold

| Cặp so sánh | Bắt thật (sai → đúng) | Gây thêm (đúng → sai) | Bỏ lọt (sai → sai) |
|---|---:|---:|---:|
| T → K1 hoặc K1 → K2 theo bảng Coach | N/A | N/A | N/A |

Ca giữ nguyên qua các lượt nhưng vẫn sai theo Gold: N/A, chưa có bằng chứng Gold để xác định.

## 4. Ba nhận xét cần bổ sung từ Gold

1. Lỗi còn sót sau bộ K2 sửa lỗi: N/A. Cần số liệu Gold để xác định loại lỗi và số ca.
2. Thao tác kiểm gây thêm lỗi và cách phòng tránh: N/A. Cần số chuyển tiếp đúng → sai và ca minh họa theo bảng Coach.
3. Sai sót pre-label cả nhóm bỏ lọt: N/A. Cần ca sai → sai từ Gold và đối chiếu snapshot/audit.

**Ghi chú đối chiếu local trước Gold:** Trong quá trình hoàn thiện, 10 hộp ma E6 bị xóa, 27 đối tượng E5 được bổ sung và 90 cuboid được hiệu chỉnh E1/E3/E4/E7/E8. Toàn bộ số liệu Gold giữ **N/A** cho đến khi Coach công bố bảng Gold chính thức.

Nguồn quy định: `SUBMISSION.md`, `RUBRIC.md`, `docs/lab-day24.html` (T8). Không đưa Gold gốc, ảnh camera, BEV hay dữ liệu VF vào repository.
