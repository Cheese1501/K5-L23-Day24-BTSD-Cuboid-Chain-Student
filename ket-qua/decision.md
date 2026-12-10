# QC5 - Quyet dinh HOLD - Day 24

## 1. Ket qua nghiem thu do nhom xac nhan

| Chi so | Ket qua |
|---|---:|
| Cuboid trong pham vi 50 m | 296 |
| Cuboid QC5 | 60/60 |
| PASS | 60 |
| FAIL | 0 |
| Loi nang tren mau | 0 |
| Ty le loi chinh | 0% |
| Frame da quet | 24/24 |
| E5 xac nhan | 0 |
| Pending | 0 |
| Loi nhat ky | 0 |

## 2. Nguoi kiem theo xac nhan cua thanh vien

| Lo | Reviewer | PASS | Frame |
|---|---|---:|---:|
| L1 | D - Bach | 13 | 6 |
| L2 | A - Chi | 16 | 6 |
| L3 | D - Bach | 14 | 6 |
| L4 | C - Manh | 17 | 6 |

Nguon: qc5_member_confirmation.json.
Ket qua do Ho Dang Manh khai bao, khong phai chu ky so.

## 3. Ket qua sua va QC tu dong

- 280 -> 297 cuboid.
- 90 EDIT, 27 ADD_E5, 10 DELETE.
- Canh bao checks.py: 120 -> 105.
- 105 canh bao E7 con lai khong dong nghia 105 loi.
- Ket qua AI goc duoc bao ton trong qc5-auto-*.csv.
- QC5 thu cong do thanh vien bao cao: 60/60 PASS.
- Mau QC5 BEFORE va AFTER khong hoan toan trung nhau.

## 4. Quyet dinh

HOLD: Scope/version not confirmed.

Can Coach xac nhan pham vi, frame bay va ban
snapshot sau sua truoc khi chuyen RELEASE.

Gold: N/A - chua co ket qua tu Coach.

## 5. SHA-256

- `schedule.csv`: `4d64238699f7d2594c0a403e2742d64e183db8c58027d1863a4d1e32ba68d1a7`
- `schedule_r2.csv`: `90372535370a93819c471dc00377bf1f2a5b1d58f22d45d9f0b2081ce06ed6ed`
- `guideline_v1.md`: `2c949df268736491712fbe20e20a197596658b951aa9024df553c551b190d52f`
- `snapshots/r2_L1_K2.csv`: `514be9d5e7fc268acd521ea3604ffd267a699bf0ef5d3de7ac74119375a9339b`
- `snapshots/r2_L2_K2.csv`: `144725afbed3154a958e8aa4f0ac902800e16a097bbc9026ff3d750771416a2c`
- `snapshots/r2_L3_K2.csv`: `c8a3a084e755a7b6a5c21b48deb3c1e6b413c00e155161f812648a8688b0215a`
- `snapshots/r2_L4_K2.csv`: `17be3bc70c3683b6242e20c2cc196a072bc6b42d8627d1a2e1e46ad41ee7a878`
