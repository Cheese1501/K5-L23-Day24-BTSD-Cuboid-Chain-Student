# Day 24 · Báo cáo script QC

**Trạng thái: bản nháp kỹ thuật. Chưa có số đo trên dữ liệu lab.**

| Luật | Cờ | Dấu hiệu | Giới hạn |
|---|---|---|---|
| R_DAY | E2 | Đáy lệch mặt đất hơn 0,30 m | Không chấm nếu thiếu điểm mặt đường |
| R_SIZE | E3 | Kích thước ngoài khoảng của lớp, có dung sai | Xe đặc thù có thể bị gắn cờ |
| R_PTS | E6 | Dưới 5 điểm trong hộp | Xe xa hoặc bị che cũng có thể ít điểm |
| R_DUP | E6 | BEV-IoU > 0,30, chồng theo z ≥ 50% hộp thấp hơn | Không tự xóa; kiểm hai xe sát nhau |
| R_YAW_AXIS | E1 | Trục điểm xe lệch yaw hơn 30°, đủ điểm và đủ kéo dài | Không phân biệt đầu–đuôi; cần camera |
| R_CENTER | E7 | Cụm điểm phi mặt đất lệch rõ tâm hộp | Một mặt xe có thể chiếm đa số điểm |

## Chạy khi đã có frame thật

```sh
python scripts/prepare_role_b.py local/frames.txt --group MA_NHOM --seed SEED_COACH
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv \
  --snapshots ket-qua/snapshots --data-vf "$DATA_VF" --round 1 \
  --schedule ket-qua/schedule.csv --out local/script_eval_r1.json --flags-out local/flags_r1.csv
python -m labkit --checkpoint round-1
```

Đo audit lượt 2 trên snapshot T, lượt 3 trên snapshot K1, không dùng K2 đã sửa. Recall = cờ khớp audit / lỗi audit có thể đối chiếu. Precision tối thiểu = cờ khớp audit / tổng cờ duy nhất. Mẫu số 0: N/A, không ghi 0%. E5 không có ID hộp, cần quét frame riêng. Cờ không khớp audit phải mở kiểm trước khi gọi là cờ nhầm.

- Recall / precision: chờ kết quả thật; ghi cả tử số và mẫu số.
- Theo mã lỗi và theo luật: chờ số liệu từ script_eval.
- Ca đúng/nhầm: ghi frame, ID, luật và bằng chứng sau khi rà; không dùng fixture giả làm kết quả thật.
- Vòng 2: chạy checks.py trên snapshot T/K1 trước lúc chuyền; kiểm cờ và lưu quyết định, không tự sửa nhãn. Đo lại bằng audit vòng 2 và schedule_r2.csv.
