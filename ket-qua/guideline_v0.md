# Guideline v0 · Nhóm N38 · Day 24 Cuboid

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

Bảng 4.3 (l / w / h, mét): Car 3,8–5,3 / 1,7–2,1 / 1,4–2,1 · Truck 2,0–16,0 / 1,5–2,6 / 0,8–4,1 · Bus 10,0–18,5 / 2,5–3,1 / 3,0–3,5 · Cyclist 1,6–3,5 / 0,5–1,5 / 1,4–2,0 · Pedestrian 0,3–0,9 / 0,3–0,9 / 0,9–1,95.

## Mã lỗi (chốt, không thêm E9/E10)

| Mã | Lỗi | Cách nhận ra | Mức |
|---|---|---|---|
| E1 | Sai hướng | Yaw lệch > 90° (ngược đầu) / 30–90° | nang / chinh |
| E2 | Sai đáy z | Đáy lơ lửng hoặc chìm > 0,3 m so với mặt đường | chinh |
| E3 | Sai kích thước | Một chiều lệch > 15% so với vật hoặc ngoài Bảng 4.3 | chinh |
| E4 | Sai lớp | Car/Truck, Bus/Truck sai; Pedestrian ↔ Cyclist | chinh; nang nếu Ped ↔ Cyc |
| E5 | Thiếu vật | Vật đủ điều kiện R-N38-02 trong 50 m mà không có hộp | nang nếu ≤ 30 m, còn lại chinh |
| E6 | Hộp ma | Không có vật thật (ít điểm, trùng đất, tường, cây) hoặc hộp trùng | chinh |
| E7 | Lệch tâm | Tâm lệch > 0,3 m so với cụm điểm | chinh |
| E8 | Sai che khuất | `occluded` sai theo R-N38-01 | nhe |

Ca mơ hồ: ghi bằng chứng quan sát được vào `ghi_chu`, chuyển phân xử, không tự đổi quy tắc. Mọi thay đổi đi qua `cr_form.csv` và chỉ áp dụng khi `trang_thai = da_duyet`.
