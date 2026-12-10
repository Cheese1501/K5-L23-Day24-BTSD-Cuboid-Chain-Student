# Phân công nhóm · Lab Day 24 · Dây chuyền cuboid

> Đọc hết file này trước 14:00. Mỗi người tìm chữ cái của mình (A / B / C / D) để biết việc của mình.

| Chữ cái | Thành viên |
|---|---|
| A | ……………… |
| B | ……………… |
| C | ……………… |
| D | ……………… |

---

## 1. Bài lab này làm gì?

Hôm nay nhóm **sửa nhãn cuboid 3D trên CVAT**. Nhãn gợi ý (pre-label) do PointPillars tạo ở Day 14.

- Nhóm nhận **24 frame**, chia thành **4 phần việc L1–L4**, mỗi phần 6 frame.
- Mỗi phần việc được **chuyền qua 3 người**: Tác giả (T) → Người kiểm 1 (K1) → Người kiểm 2 (K2).
- Làm **2 vòng**. Mỗi lượt đều phải xuất snapshot CSV và ghi nhật ký lỗi (mã E1–E8).
- Giữa hai vòng: viết script tự gắn cờ lỗi (`checks.py`) và cập nhật guideline.
- Cuối buổi: nghiệm thu **QC5** rồi ký quyết định cho cả lô: **Release** (giao) / **Hold** (chờ kiểm thêm) / **Rework** (sửa lại). Coach so với gold để chấm.

**Ai cũng làm đủ ba vai T, K1, K2.** Vai phụ trách ở mục 3 là việc **thêm**, không thay cho việc gán nhãn và kiểm.

---

## 2. Lịch chuyền: mỗi lượt ai làm phần nào

| Phần việc | Tác giả (T) | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
|---|---|---|---|---|---|
| L1 | **A** | B | C | C | B |
| L2 | **B** | C | D | D | C |
| L3 | **C** | D | A | A | D |
| L4 | **D** | A | B | B | A |

- Phần việc nằm **trên máy tác giả**. K1 và K2 **sang máy tác giả** để kiểm, không chuyển task sang máy khác.
- Vòng 2 giữ nguyên tác giả và frame, chỉ **đổi chỗ K1 và K2**.
- Xuất snapshot **ngay sau khi lưu, trước khi chuyền máy**. Đặt tên:
  - Vòng 1: `r1_L<n>_T.csv`, `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv`
  - Vòng 2: `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`
- Ghi nhật ký (audit) **ngay khi kiểm**, đừng để cuối buổi mới ghi.

---

## 3. Vai phụ trách (giữ cả buổi)

### A · Guideline owner
- Viết `guideline_v0.md`: **tối đa 1 trang**, **ít nhất 5 Rule ID đo được**.
- Giữ bảng mã lỗi E1–E8.
- Gửi **ít nhất 3 đề xuất đổi quy tắc** trong `cr_form.csv`, chờ coach duyệt.
- Viết `guideline_v1.md` kèm changelog: mỗi thay đổi ghi mã đề xuất đã được duyệt.
- ⚠️ Không đổi quy tắc ngoài quy trình (bị trừ 5 điểm).

### B · Script lead + điều phối
- **Đầu buổi:** fork repo, để **Public**, đặt tên `K5-<Level>-DAY24-TenNhom-CuboidChain`, rồi mời A, C, D làm collaborator.
- Chạy `session.py` ra `schedule.csv` và `schedule_r2.csv`. Truyền bí danh **đúng thứ tự A B C D** để lịch khớp bảng ở mục 2:
  ```sh
  python scripts/session.py local/frames.txt A B C D --out ket-qua/schedule.csv
  python scripts/session.py local/frames.txt A B C D --round 2 --out ket-qua/schedule_r2.csv
  ```
- Ghi `ket-qua/session.md` (mã nhóm, SEED, SHA256) và chép `TEAM.md` vào `ket-qua/TEAM.md` (labkit kiểm file trong `ket-qua/`).
- Giữ `checks.py`: **ít nhất 6 luật** (starter có sẵn 3). Chia mỗi người viết 1–2 luật mới.
- Chạy `script_eval.py`, viết `script_report.md`: recall/precision **kèm tử số/mẫu số**.
- Canh giờ, chạy `python -m labkit` ở từng mốc.

### C · Audit lead
- Gom nhật ký vào `audit_log_r1.csv` và `audit_log_r2.csv`. Ít nhất 90% số dòng phải có mã lỗi, mức và bằng chứng.
- Gom đủ snapshot vào `ket-qua/snapshots/`.
- Chạy `audit_report.py`, viết `member_report_v0.md` và `member_report_v1.md`.
- ⚠️ Không xếp hạng người kiểm (bị trừ 5 điểm).

### D · QA lead
- Lấy mẫu **ít nhất 60 cuboid trong 50 m** từ bộ `r2_L<n>_K2.csv`, theo hạn ngạch từng phần việc.
- Chia cả nhóm quét frame tìm vật chưa có hộp (E5). Mỗi người quét phần việc **không phải của mình**.
- Điền `qc5.csv` và `qc5-frames.csv`, viết `decision.md` (hoặc `qc5.pdf`).
- Ghi số coach công bố vào `gold_report.md`.

---

## 4. Việc chung của cả nhóm

| Việc | Ai |
|---|---|
| Viết 1–2 luật `rule_*` cho `checks.py` | Cả 4 người (B gom lại) |
| Quét frame tìm E5 ở bước QC5 | Cả 4 người (D chia) |
| **Trước vòng 2:** chốt 1 chỉ số + mục tiêu cải thiện của mình (ví dụ: số lỗi trên 10 hộp) | Từng người, báo cho C |
| Exit ticket 3 câu cuối buổi | Từng người tự làm |
| Nộp link fork lên LMS | Từng người |

**Slide `present.pdf` (5 slide, mỗi kết luận phải có số):**

| Slide | Nội dung | Ai |
|---|---|---|
| 1 | Pre-label: accept / edit / delete / missed trên một phần việc | A |
| 2 | Sơ đồ dây chuyền và lượt chuyền | B |
| 3 | Điểm yếu → hành động → kết quả vòng 2 (số trước/sau) | C |
| 4 | Script: luật nào bắt tốt nhất, recall/precision | B |
| 5 | Quyết định lô + một bài học từ gold | D |

> Chỉ số cải thiện chiếm 7 điểm, tính trung bình cả nhóm. Thiếu số liệu hoặc không cải thiện thì người đó được 0, kéo điểm cả nhóm xuống. **Ai cũng phải chốt chỉ số trước vòng 2.**

---

## 5. Lịch buổi chiều (240 phút)

| Giờ | Chặng | Phải có khi xong |
|---|---|---|
| 14:00–14:45 | Chia vai, guideline v0, pre-label | `schedule.csv`, `guideline_v0.md`, `r0_L1..L4.csv` |
| 14:45–15:30 | Vòng 1: T → K1 → K2 | 12 snapshot `r1_*`, `audit_log_r1.csv` |
| 15:30–16:30 | Viết luật, tìm điểm yếu, duyệt đề xuất | `checks.py`, `script_report.md`, `guideline_v1.md`, `cr_form.csv` |
| 16:30–17:10 | Vòng 2 có cổng QC | 12 snapshot `r2_*`, `audit_log_r2.csv` |
| 17:10–17:35 | QC5 + đối chiếu gold | `qc5.csv`, `qc5-frames.csv`, `decision.md`, `gold_report.md` |
| 17:35–18:00 | Trình bày + exit ticket | `present.pdf` đủ 5 slide |

---

## 6. Chuẩn bị trước buổi (mỗi người)

1. Clone fork của nhóm (B sẽ gửi link), dùng Python 3.11 trở lên.
2. Bật CVAT local (cổng 8080), xem phiên bản CVAT rồi cài SDK cùng phiên bản, ví dụ:
   ```sh
   python -m pip install -r requirements.txt "cvat-sdk==2.83.0"
   ```
3. Giải nén ZIP Data-VF của coach rồi chạy kiểm tra, phải thấy **"Sẵn sàng"**:
   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
   ```
4. (Nên làm) Tự làm bài bằng ảnh thật `docs/lab/nhap-mon-day-24.html` (25–35 phút) để quen cách căn cuboid.

---

## 7. ⚠️ Không được làm

- **Không commit** BIN/PCD, ảnh camera, ảnh BEV (`ket-qua/bev/`), gold hay mật khẩu CVAT.
- Trong PDF **không chèn** ảnh camera, ảnh chụp màn hình CVAT hay ảnh BEV. Chỉ dùng bảng, biểu đồ, sơ đồ.
- Không đưa ra kết luận nào mà không có số (bị trừ 5 điểm mỗi câu).

Trước khi push, chạy:
```sh
python -m labkit --checkpoint submit
git add -- ket-qua/
git diff --cached --name-only
```
Hạn nộp mặc định: **23:59 ngày lab**. Mỗi người nộp link trang chính của fork lên LMS.
