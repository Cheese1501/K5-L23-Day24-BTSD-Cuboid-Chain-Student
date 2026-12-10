# L4 · Vòng 1 · Nguồn gốc & kế hoạch khôi phục (r0 → T → K1 → K2)

Cập nhật: 2026-12-10 17:25 (+07). Người lập: B (Quyền). Không sửa/ghi đè snapshot nào.

## 1. Truy cập CVAT task L4 — BLOCKED
| Kiểm tra | Kết quả |
|---|---|
| Vị trí task L4 | Theo `PHAN-CONG-DAY24.md`: "Phần việc nằm trên máy tác giả; K1, K2 sang máy tác giả để kiểm" → task L4 nằm trên **CVAT local máy Bách** (ID shape nhỏ 2078–2165 khớp CVAT local, khác ID CVAT cloud 2013…/2014… của L1–L3). |
| CVAT trên máy này | Docker không chạy; `localhost:8080` bị chặn bởi sandbox (`Port 8080 not allowed for HTTP`) — không vượt rào. |
| Thông tin đăng nhập | Không có `CVAT_PASSWORD`/host/task ID L4 trong môi trường; venv thiếu `cvat_sdk`. |
| Nguồn khác | Mọi nhánh GitHub + dangling objects, `~/Downloads` (kể cả nội dung ZIP), `~/Desktop`, `~/Documents`, `~/cvat`, `local/`, backup → **không có** export nào của task L4 ngoài `r1_L4_K1.csv`. |

## 2. Phân tích `r1_L4_K1.csv` (88 cuboid) — T hay K1?
| Bằng chứng | Ý nghĩa |
|---|---|
| Commit duy nhất `8326ae6` "update qc", tác giả `bach0962237670@gmail.com`, 12:42 | Bách đẩy file, nhưng K1 (Chi) cũng kiểm **trên máy Bách** → không phân biệt được T/K1. |
| ID 2078–2165 **liên tục, 0 khoảng trống** cho 88 box | Nếu sửa trực tiếp task đã push 114 pre-label (xóa 31, thêm 5) thì ID phải có khoảng trống. Không có → nhãn đã được **upload/thay toàn bộ một lần** rồi export. Lịch sử ID trong CVAT không còn giữ bản trung gian. |
| Tọa độ làm tròn 2 chữ số; 1 box vẽ mới yaw = 0.0 | Đi qua bước chuyển đổi làm tròn rồi nạp lại. |
| `prelabel.py cost pre_L4 → r1_L4_K1`: kept 68, edited 15, deleted 31, added 5 | Mới là **một** lần sửa so với pre-label; không có snapshot trung gian để tách T và K1. |

**Kết luận:** Không đủ bằng chứng để khẳng định là T hay K1. Giữ nguyên tên `r1_L4_K1.csv`. Không sao chép thành T, không đổi tên.

## 3. Cách hoàn tất (cần người có quyền vào CVAT)
**Bước A — Bách/Chi xác nhận bằng văn bản** (chat/issue): file 88 box là kết quả lượt nào, ai sửa, có bản T trước đó không. Trên máy Bách: kiểm tra task L4 → *Actions → Backup task* / *Export annotations* các job, và thư mục Downloads/backup.

**Bước B — r0_L4 (reconstructed baseline) bằng công cụ chính thức, task MỚI trống:**
```sh
pip install "cvat-sdk==<phiên bản CVAT>"
export CVAT_PASSWORD=...           # không commit
python scripts/prelabel.py push ket-qua/prelabel/pre_L4.csv --host http://localhost:8080 --user <user> --task <TASK_MOI>
python scripts/export_snapshot.py --host http://localhost:8080 --user <user> --task <TASK_MOI> --out ket-qua/snapshots/r0_L4.csv
```
Sau đó lưu mapping `p1..p114 → CVAT id` (ghép theo frame + tọa độ) vào `ket-qua/ban-giao/r0_L4_id_mapping.csv` và ghi trong kiểm kê: **"r0_L4 = reconstructed baseline từ pre_L4.csv (ef78cae), task mới <ID>, người thực hiện <tên>"**.

**Bước C — tùy kết quả Bước A:**
- Nếu file 88 box **là T**: đổi tên có bằng chứng thành `r1_L4_T.csv` (ghi rõ nguồn) → Chi làm **K1 mới** trên CVAT → export `r1_L4_K1.csv` mới → chạy lại V5 trên K1 mới để ra `r1_L4_K2.csv` (V5 hiện tại chạy trên file cũ phải thay).
- Nếu file **là K1** và T đã mất: khôi phục T từ backup task/máy Bách. Nếu không còn → báo Coach `r1_L4_T.csv` không thể khôi phục; **không** chép K1 thành T.

## 4. Trạng thái chuỗi L4
| Lượt | File | Trạng thái | Người thực tế |
|---|---|---|---|
| r0 | `r0_L4.csv` | THIẾU (có thể tái tạo theo Bước B) | — |
| T | `r1_L4_T.csv` | THIẾU (chờ Bước A/C) | — |
| K1 | `r1_L4_K1.csv` (88) | Có, **nguồn gốc chưa xác định T/K1** | Bách commit |
| K2 | `r1_L4_K2.csv` (88) | Có, tool V5 trên file trên, chờ xác nhận | Tool V5, Quyền chạy |

## Cập nhật offline 17:30
- **r0_L4.csv — ĐÃ TÁI TẠO OFFLINE (reconstructed baseline):** 114 cuboid lấy nguyên hình học từ `pre_L4.csv` (commit `ef78cae`), ID giữ `p1..p114`, không có ID CVAT. Cơ sở: trên L1/L2/L3, r0 export từ CVAT trùng hình học 100% với `pre_L*.csv` (208/208, 205/205, 183/183), chỉ khác ID. QC: 86 cờ (E7 59, E2 23, E6 3, E1 1). Provenance: `r0_L4_provenance.json`, mapping: `r0_L4_id_mapping.csv`.
- **r1_L4_K1.csv (88):** dữ liệu LiDAR/hình học chỉ đo được *chất lượng* box, không cho biết box do lượt nào sửa. `r0_L4 → 88 box` là một bước sửa duy nhất (kept 68, edited 15, deleted 31, added 5) → **vẫn chưa xác định T hay K1**.
- **r1_L4_T.csv — KHÔNG tái tạo:** nếu sinh T bằng tool rồi đặt trước bản 88 box (đã làm từ trước, không phát sinh từ T đó) thì chuỗi r0→T→K1 là giả. V5 hiện có giữ nguyên vì đầu vào K1 không đổi.
