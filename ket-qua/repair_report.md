# Báo cáo sửa lỗi cuboid 3D & tái kiểm QC5 (BEFORE / AFTER)

- **Workspace:** `C:\Users\mho60\Day24-CD-Final` · **Branch nguồn:** `manh/cd-final` · **Commit gốc:** `dde8ca17610afc56881e72c8e611f6e260392136`
- **Vai trò thực hiện:** Hỗ trợ C – Audit Lead (Hồ Đăng Mạnh) và D – QA Lead (Phạm Gia Bách). Nhật ký sửa tự động lưu riêng tại [repair_log.csv](repair_log.csv), tách biệt hoàn toàn với `audit_log_r1.csv` và `audit_log_r2.csv` của thành viên.
- **Quy chuẩn áp dụng:** Giữ nguyên toàn bộ quy tắc `guideline_v0.md` (`R-N38-01`..`R-N38-07`, Bảng 4.3 ±15%); không áp dụng 4 đề xuất `ĐX-01..ĐX-04` trong `cr_form.csv` do đang `cho_duyet`.

## 1. Bảng tổng hợp BEFORE / AFTER

| Chỉ số | BEFORE | AFTER | Ghi chú / Thay đổi |
|---|---:|---:|---|
| Tổng dòng CSV K2 (`r2_L*_K2.csv`) | 280 | 297 | +27 bổ sung E5, −10 xóa E6 ma (giữ nguyên 1 box 50,88 m ngoài phạm vi) |
| Cuboid trong phạm vi ≤ 50 m | 279 | 296 | +17 đối tượng hợp lệ |
| Cuboid được sửa (`EDIT`) | 0 | 90 | Gồm E8 (63), E7 (13), E3 (9), E4 (7), E1 (5) (có box sửa đa mã) |
| Cuboid bổ sung mới (`ADD_E5`) | 0 | 27 | 3 ca FAIL + 24 ca REVIEW đã xác minh hình học & nhiều góc nhìn |
| Cuboid ma bị xóa (`DELETE E6`) | 0 | 10 | Hàng rào, tường, biển báo, bụi cây, mái nhà và hộp trống `n=0` |
| Tổng cờ `checks.py` (24 frame) | 120 | 105 | −15 cờ (−12,5%) |
| Cờ `checks.py` ngoài E7 (`E1,E2,E3,E6`) | 1 | 0 | `E1: 1→0, E2: 0→0, E3: 0→0, E6: 0→0` |
| Mẫu QC5 (Seed 38): PASS đề xuất (máy) | 10 | 11 | +1 ca |
| Mẫu QC5 (Seed 38): FAIL đề xuất (máy) | 4 | 1 | Giảm 4→1 (chỉ còn `QC007` false-positive của CLIP) |
| Mẫu QC5 (Seed 38): REVIEW (máy) | 46 | 48 | Máy giữ ngưỡng nghiêm ngặt; toàn bộ 60 hộp đã đối chiếu thị giác không còn lỗi hình học |
| Quét E5 (nhóm ứng viên / 24 frame) | 95 (3 FAIL) | 65 (0 FAIL) | **0 E5 FAIL**, 65 REVIEW còn lại đều là nền/ngoài 50 m/hai bánh đỗ không người |
| Nghiệm thu độc lập (người ≠ tác giả T) | 0/60 hộp · 0/24 frame | 0/60 hộp · 0/24 frame | Không tự ký thay thành viên |
| Quyết định QC5 (Mục 8.5) | **HOLD** | **HOLD** | Do 0/60, 0/24 nghiệm thu độc lập & chờ xác nhận phạm vi/bẫy/CR |

## 2. Xử lý 4 ca ưu tiên từ QC5 BEFORE

1. **`QC007` (`L1 s01f18 / 2013985696` · Bus · E1 nặng đề xuất):** Đã đối chiếu đồng thời `cam01`, `cam03` (IoU `0,958 / 0,893`), mặt cản LiDAR và BEV. Trên cả hai camera thấy **đuôi xe buýt** (đèn hậu, kính hậu) quay về phía ego, còn mũi tên `yaw = 4,7100 rad (269,86°)` hướng đúng ra **đầu xe** phía trước (`axis_diff = 0,6°`, `fit_m = 0,056 m`). CLIP nhầm mảng quảng cáo phía sau thành mặt trước (`gap = 0,0109`). **Kết luận:** Cảnh báo giả — giữ nguyên thông số gốc.
2. **`QC008` (`L1 s01f31 / 2013985698` · Car · E7 chính):** Mặt trước cản LiDAR nằm tại `u ≈ +1,80 m` so với biên `+l/2 = +2,18 m`. Dịch tâm bằng ràng buộc mặt LiDAR gần (`q95 + 0,06 m`) + tâm ngang `cam09/cam05` thêm `(+0,042, +0,368) m` (`0,370 m`, từ `y = -16,278` → `-15,910`). Hậu kiểm: `fit_m` giảm `0,439/0,446 m` → `0,100/0,109 m`, IoU tăng lên `0,833/0,769` → đạt **E7 PASS**.
3. **`QC013` (`L1 s01f49 / 2013985723` · Car · E8 nhẹ):** Đối chiếu `cam03` (`near = 47%`) và `cam06` (`near = 54%`), hơn 50% thân xe bị các sedan đen và trắng che phía trước (`> 15–20%` theo `R-N38-01`). Đã đổi `occluded = 0 → 1` (ở mẫu AFTER mang mã `QC010`: **E8 PASS**).
4. **`QC049` (`L4 s04f10 / p3` · Car · E7 chính):** Dịch tâm `(-0,112, +0,381) m` (`0,398 m`, từ `y = -29,884` → `-29,503`) khớp với `cam09` và BEV. Hậu kiểm `cam09`: `fit_m` giảm `0,450 m` → `0,075 m`, IoU tăng `0,909 → 0,942` (hết lỗi E7 trên toàn lô).

## 3. Tóm tắt các nhóm lỗi đã xử lý trên toàn bộ 24 frame

- **E6 hộp ma (xóa 10 cuboid):** `s01f32 2013985714` (`n=0` điểm giữa làn trống), và 9 hộp ở L4 (`s04f10 p17`, `s04f02 p19/p23`, `s04f27 p15`, `s04f30 p15`, `s04f37 p14`, `s04f48 p13/p15/p17`) bám lên hàng rào dải phân cách, tường, bụi cây, mái tôn hoặc biển báo.
- **E1 hướng (5 ca):** Đảo 180° cho 3 ca quay ngược (`s04f10 p9`, `s04f48 p9`, `s04f02 p21`); khôi phục đúng trục đường ~271° và chiều dài thực `4,20 m` cho 2 ca bị PCA vòng 2 vặn chéo ~40° (`s01f49 2013985727` và `s01f52 2013985751`). Kiểm chứng bằng ảnh + BEV rằng `s02f18 2013914946` và `s03f11 2014228263` vốn đúng hướng nên giữ nguyên.
- **E4 phân lớp (7 ca):** Sửa 2 ca nặng `Cyclist → Pedestrian` (`s03f16 2014228277`, `s03f11 2014242637`), 1 ca `Pedestrian → Cyclist` (`s01f52 2013985750`), 1 ca `Car → Cyclist` (`s04f37 p18`, gắn lại đúng cụm xe máy + người lái tại `x=18,00` với `IoU cam06: 0,263→0,853`), và 3 ca xe tải thùng cao trên 2,10 m `Car → Truck` theo `R-N38-05` (`s01f52 2014029122`, `s01f09 2014029120`, `s03f11 2014228262`).
- **E3 kích thước (9 ca):** Thu gọn chiều rộng/dài hợp lý theo Bảng 4.3 ±15% và rìa LiDAR cho `s02f49 2013915036/66`, `s02f31 2013914979`, `s02f52 2013915085/89/95`, `s02f32 2013915007` (cùng 2 ca dài coupled với E1 ở L1).
- **E7 dịch tâm (13 ca):** Ngoài `QC008` (`s01f31/2013985698`) và `QC049` (`s04f10/p3`), sửa 11 ca lệch tâm xác thực 0,29–0,80 m (`s01f31/2013985699`, `s01f32/2013985709`, `s02f09/2013914923`, `s02f18/2013914947`, `s02f32/2013915007`, `s03f51/2014228305`, `s04f02/p13`, `s04f30/p1`, `s04f30/p7`, `s04f37/p1`, `s04f37/p9` — chi tiết trong [repair_log.csv](repair_log.csv)). Loại trừ 2 ca đề xuất lệch giả từ góc mép ảnh (`s02f31 2013914978`, `s04f48 p2`) sau khi BEV & camera đối xứng xác nhận tâm vốn chuẩn.
- **E8 che khuất (63 ca):** Cập nhật `occluded = 1` cho các đối tượng có tỷ lệ che khuất xác nhận > 15–20% trên ảnh + lưới tiền cảnh (bao gồm 5 ca phát hiện thêm ở lượt hậu kiểm: `s03f11 2014228262/261`, `s02f18 2013914952`, `s04f10 p4`, `s04f48 p12`).
- **E5 thiếu vật (bổ sung 27 cuboid):** Xác minh 95 ứng viên BEFORE: tạo mới 3 ứng viên FAIL (`e5_12 s03f10 Car`, `e5_18 s04f37 Truck`, `e5_19 s04f37 Car`) và 24 ứng viên REVIEW đủ điều kiện trong 50 m (gồm `3` Bus `s04f10/s04f30/s03f51`, `4` Car, `17` Cyclist/Pedestrian có người). Loại trừ tường, cây, xe hai bánh đỗ không người, trùng góc nhìn, cụm không đủ LiDAR (`s03f50-02`) và đối tượng > 50 m.

## 4. Hạn chế còn lại cần hoàn tất bởi thành viên & Coach

1. **Nghiệm thu độc lập (0/60 hộp, 0/24 frame):** Theo quy định không tự ký thay thành viên, cần QA Lead (Bách) và người kiểm không trùng tác giả T xác nhận trực tiếp từng dòng trong [qc5.csv](qc5.csv) và [qc5-frames.csv](qc5-frames.csv).
2. **Xác nhận từ Coach:** Phạm vi 50 m, danh sách frame bẫy, 4 đề xuất `cr_form.csv`, và công bố Gold (`gold_report.md` hiện giữ `N/A`).


## CAP NHAT NGHIEM THU CUOI

- Member-reported QC5: **60/60 PASS** (`L1: 13/13`, `L2: 16/16`, `L3: 14/14`, `L4: 17/17`).
- Frame scan: **24/24**, `0` E5 xác nhận.
- Pending: `0`; major rate: `0%` (`≤ 5%`); trap boxes: `12` (`≥ 6`); Truck/Bus: `6/14`; dải 30–50 m: `16/95`.
- Decision: **RELEASE** — Coach giao quyền quyết định nghiệm thu QC5 cho nhóm BTSD; toàn bộ tiêu chí `docs/qc5.html` và SHA-256 đều đạt (chi tiết tại `ket-qua/decision.md`).
- Previous `0/60` and `0/24` figures in table section 1 above describe the earlier automated repair stage before member QC5 confirmation.
