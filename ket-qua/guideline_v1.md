# Guideline v1 · Nhóm N38 · Day 24 Cuboid

> **Trạng thái: nháp, chờ coach duyệt `cr_form.csv`.** Hiện chưa có đề xuất nào `da_duyet`, nên mọi quy tắc dưới đây **giữ nguyên v0**. Sau khi coach duyệt, A chỉ thay câu chữ của Rule ID có đề xuất `da_duyet` (cột "Nếu được duyệt" ở changelog), cập nhật cột Trạng thái và xóa khối này.

Phạm vi: chỉ gán cuboid **Shape** cho 5 lớp **Car, Truck, Bus, Cyclist, Pedestrian**, tâm hộp cách xe ego **≤ 50 m** theo phương ngang. Trục x trái, y sau, z lên; l/w/h theo mét, yaw theo radian. Mỗi dòng audit phải ghi Rule ID hoặc số đo làm bằng chứng.

## Quy tắc

| Rule ID | Chủ đề | Quy tắc (tiêu chí đo được) | Lỗi nếu vi phạm |
|---|---|---|---|
| R-N38-01 | Che khuất | `occluded=1` khi ≥ 20% thân vật bị che trên camera hoặc mất cụm điểm LiDAR tương ứng; < 15% để `0`; 15–20% quyết theo camera và ghi lý do. | E8 |
| R-N38-02 | Thưa điểm | Vật có ≥ 5 điểm LiDAR trong hộp **hoặc** thấy rõ trên camera thì phải có hộp. < 5 điểm và camera không thấy thì không gán. Vật thưa điểm giữ kích thước theo Bảng 4.3, không co theo cụm điểm. | E5 / E6 / E3 |
| R-N38-03 | Hướng đầu | Mũi tên yaw chỉ về đầu vật, xác định trên camera (đèn pha, kính chắn gió, bánh trước; người: hướng mặt hoặc hướng đi). Lệch ≤ 30° là đạt; 30–90° là E1 chính; > 90° là ngược đầu, E1 nặng. | E1 |
| R-N38-04 | Đáy chạm đường | Ở view Side: \|z đáy − mặt đường\| ≤ 0,3 m. Sửa bằng cách hạ/nâng **cả hộp**, không kéo riêng cạnh đáy. | E2 |
| R-N38-05 | Car/Truck/Bus | Bán tải, van, SUV là **Car** nếu l ≤ 5,3 m **và** h ≤ 2,1 m; vượt một trong hai thì **Truck**. **Bus** khi l ≥ 10 m và có hàng cửa sổ khách dọc thân; còn lại là Truck. | E4 |
| R-N38-06 | Kích thước, tâm | Mỗi chiều nằm trong Bảng 4.3 ± 15% và lệch ≤ 15% so với vật; tâm hộp lệch ≤ 0,3 m so với tâm cụm điểm ở view Top. | E3 / E7 |
| R-N38-07 | Người/xe hai bánh | Người đang ngồi trên và điều khiển xe hai bánh (xe đạp, xe máy) là **Cyclist**, một hộp bao cả người và xe. Người dắt xe, chân chạm đường, là **Pedestrian**, không gán hộp cho xe. Xe hai bánh đỗ không người: không gán. Thiếu bằng chứng tư thế thì ghi chờ phân xử. Nhầm Pedestrian ↔ Cyclist là E4 nặng. | E4 |

Bảng 4.3 và bảng mã lỗi E1–E8: giữ nguyên như `guideline_v0.md`.

## Đơn đổi yêu cầu của coach

Chưa công bố (phút 145). Khi có đơn, ghi đơn và quy tắc thay đổi tại đây; với đơn A (30 m, ±5% xe, ±10% người) báo B sửa ngưỡng `rule_size` trong `checks.py`.

## Changelog v0 → v1

| Rule ID | Mã đề xuất | Nếu được duyệt (câu chữ thay vào v1) | Bằng chứng (từ `cr_form.csv`) | Trạng thái | Người duyệt |
|---|---|---|---|---|---|
| R-N38-02 | ĐX-01 | Thêm: "Cụm điểm trên bụi cây, hàng rào, thân cây, cột mà camera không thấy vật thì xóa hộp dù ≥ 5 điểm; chỉ gán khi camera thấy vật thuộc 5 lớp." | 87/208 hộp L1 là hộp ma trên thực vật, 85/87 có ≥ 5 điểm; luật E6 của B bắt 2/114 hộp cần xóa, `rule_clutter` bắt 91/114 | cho_duyet → giữ v0 | |
| R-N38-07 | ĐX-02 | Thêm: "Cyclist chỉ khi camera thấy người ngồi trên yên và xe không nằm trong hàng xe đỗ; người đứng cạnh xe là Pedestrian." | 3/86 hộp Cyclist L1 có người lái thật; 16 hộp xe đỗ | cho_duyet → giữ v0 | |
| R-N38-08 (mới) | ĐX-03 | Thêm quy tắc: "Hộp chứa gốc tọa độ hoặc có tâm cách gốc < 2,5 m là xe ego, phải xóa." | 26 hộp ego trong 24/24 frame pre-label; `rule_ego` bắt 6/6 ở L1 | cho_duyet → chưa thêm | |
| R-N38-05 | ĐX-04 | Thêm: "Xe dài thấy trên camera trong 50 m phải có một hộp Bus/Truck bao trọn thân xe; xóa các mảnh Car/Cyclist dính trên thân." | 0 hộp Truck/Bus trong 710 hộp pre-label; xe buýt 27,6 m ở s01f18 bị thiếu | cho_duyet → giữ v0 | |

Chỉ đề xuất `da_duyet` được đưa vào quy tắc. Đề xuất `tu_choi` hoặc còn `cho_duyet` giữ quy tắc v0.
