# TEAM · Day 24 · Cuboid Chain

- **Nhóm / Mã nhóm:** BTSD (Nhóm N38)
- **Lớp:** L2A
- **SEED:** `38` · **Phạm vi:** 24 frame (`sequence_01..04`), `≤ 50 m`
- **Thẩm quyền nghiệm thu QC5:** Coach giao quyền quyết định nghiệm thu QC5 cho nhóm (`RELEASE` tại `ket-qua/decision.md`); các đề xuất CR trong `cr_form.csv` vẫn giữ `cho_duyet` (không giả mạo phê duyệt của Coach).

## Danh sách thành viên & vai trò

| Mã | Thành viên | Vai trò chính |
|---|---|---|
| **A** | Chi | Guideline owner (`guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`) |
| **B** | Hoàng Quảng Quyền | Script / Điều phối (`checks.py`, pre-label, tối ưu offline) |
| **C** | Hồ Đăng Mạnh | Audit & Snapshot lead (`audit_log_r1/r2.csv`, đối soát hồ sơ & bàn giao) |
| **D** | Phạm Gia Bách | QA & QC5 lead (`qc5.csv`, `qc5-frames.csv`, nghiệm thu QC5) |

## Lịch phân công cố định (Vòng 1 & Vòng 2)

| Phần việc | 6 frame | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | Người kiểm QC5 |
|---|---|---|---|---|---|---|---|
| **L1** | `s01f09 s01f18 s01f31 s01f32 s01f49 s01f52` | A (Chi) | B (Quyền) | C (Mạnh) | C (Mạnh) | B (Quyền) | D (Bách) |
| **L2** | `s02f09 s02f18 s02f31 s02f32 s02f49 s02f52` | B (Quyền) | C (Mạnh) | D (Bách) | D (Bách) | C (Mạnh) | A (Chi) |
| **L3** | `s03f10 s03f11 s03f16 s03f43 s03f50 s03f51` | C (Mạnh) | D (Bách) | A (Chi) | A (Chi) | D (Bách) | D (Bách) |
| **L4** | `s04f02 s04f10 s04f27 s04f30 s04f37 s04f48` | D (Bách) | A (Chi) | B (Quyền) | B (Quyền) | A (Chi) | C (Mạnh) |

*Lưu ý minh bạch: Mọi lượt có hỗ trợ làm thay hoặc dùng công cụ offline/V5 đều được ghi rõ nguồn gốc tại `ket-qua/provenance.json` và `ket-qua/ban-giao/`.*
