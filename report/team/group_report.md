# Báo cáo nhóm · Day 25

- **Mã nhóm và lớp:** VPTT · **Lớp:** K5 · L2
- **Phân công:** Xem chi tiết tại [TEAM.md](../../TEAM.md) (`P1` Võ Tiến Phát · `2A202603130`, `P2` Đinh Thành Vinh · `2A202603044`, `P3` Nguyễn Khánh Tùng · `2A202603144`, `P4` Phạm Đức Thọ · `2A202603182`). *(Lưu ý: `TEAM.md` và tiền tố tên tệp báo cáo dùng 6 chữ số cuối `603xxx` để khớp regex `[0-9]+` của `labkit/git_gate.py`.)*

## 1. Bảng 6 batch: chẩn đoán ban đầu, phép sửa giữ lại, kết quả QC, quyết định

| Batch | Box (`≤50 m`) | Chẩn đoán ban đầu | Phép sửa giữ lại (`scripts/fix_lot.py`) | Kết quả sau sửa & QC (`seed="VPTT"`) | Nguyên nhân gốc | Quyết định cuối |
| --- | ---: | --- | --- | --- | --- | --- |
| `lo1` | 219 | `L-XY` (dịch mặt bằng toàn lô, `shift_all=[-0,35; +0,35]`, `pts +50,3%`) | `lo1_fixed.json`: `--dx -0.35 --dy 0.35` (`220` box) | `L-NONE` · QC `9` box: `0` `nang`, `0` `chinh` (`3` lỗi nhẹ `E2/E7`) | `quy trình` | **Release** |
| `lo2` | 114 | `L-NONE` (`Car 4,39×1,83×1,56`, `base -1,75 m`, hướng làn `86–92%`) | Không sửa (giữ `prelabel.json` gốc) | `L-NONE` · QC `9` box: `0` `nang`, `0` `chinh` | — | **Release** |
| `lo3` | 183 | `L-YAW` (`18/21 = 85,7%` `Cyclist` ngược làn, `41,2%` ngược `Car ≤ 8 m`) | `lo3_fixed.json`: `--class Cyclist --dyaw 3.14159` (`38` box) | `L-NONE` (`14,3%` ngược làn) · QC `8` box: `0` `nang`, `1` `chinh` (`E4` `12,5%`) | `model` | **Release** |
| `lo4` | 170 | `L-SIZE` (`Car med 3,54×1,49×1,27`, `0,0%` Bảng 4.3, `E3=35,6%`) | `lo4_fixed.json`: `--class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base` (`135` box) | `L-NONE` (`Car 4,18×1,75×1,50`, `65,2%` Bảng 4.3) · QC `10` box: `0` `nang`, `1` `chinh` (`E6` `10,0%`) | `model` | **Release** |
| `lo5` | 182 | `L-NONE` (`Pedestrian n=10 < 12`; `Car` & `Cyclist` bình thường) | Không sửa (giữ `prelabel.json` gốc) | `L-NONE` · QC `13` box: `0` `nang`, `2` `chinh` (`E6` `15,4%`) | — | **Release** |
| `lo6` | 192 | `L-Z` (`Car base-g = +0,518 m`, `Cyclist +0,555 m`, `E2=75,8%`) | `lo6_fixed.json`: `--dz -0.45` (`192` box) | `L-NONE` (`Car +0,068 m`, `pts +23,2%`) · QC `11` box: `0` `nang`, `3` `chinh` (`E6` `27,3%`) | `cảm biến` | **Release** |

## 2. Dẫn chứng trong [thư mục bài nộp](../../ket-qua/)

- **T1 (đo mốc đối chiếu):** [prelabel_report.md](../../ket-qua/prelabel_report.md) — frame Day 24 `s02f10`, công sửa `4,3` so với vẽ mới `14,0` (tiết kiệm **`69,3%`**), phát hiện điểm mù bỏ sót `2` `Bus`.
- **T2 (kế hoạch & ngân sách):** [audit_plan.md](../../ket-qua/audit_plan.md) — 4 giả thuyết bác bỏ được, chia ngân sách `40` lượt, ghi nhận 1 điều chỉnh sau khóa ở mục 5.
- **T3 (script đo cả lô):** [batch_checks.py](../../src/batch_checks.py), [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv) (`516` cờ box), [script_note.md](../../ket-qua/script_note.md) — bắt đúng `4/4` lô hỏng và `0` báo nhầm trên `lo2`, `lo5`.
- **T4 (mở box, sửa, xác minh):** [audit_log.csv](../../ket-qua/audit_log.csv) (**`28/40`** lượt `opened=Y`, dư `12` lượt), [fix_log.csv](../../ket-qua/fix_log.csv), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) (`394` cờ box, `6/6` `L-NONE`), cùng 4 tệp đã sửa `lo1_fixed.json`, `lo3_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`.
- **T5 (báo cáo lỗi model & phiếu lỗi):** [model_defect_report.md](../../ket-qua/model_defect_report.md) và 5 phiếu lỗi [TK-1.md](../../ket-qua/tickets/TK-1.md) … [TK-5.md](../../ket-qua/tickets/TK-5.md).
- **T6–T8 (QC, quyết định, trình bày):** [qc.csv](../../ket-qua/qc.csv) (`60` box hợp lệ, `seed="VPTT"`), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json), [present.pdf](../../ket-qua/present.pdf).

## 3. Kết luận sau phản biện và điều nhóm bỏ sót

- **Giữ nguyên 6 quyết định `Release` (không tạo `verdict_revised.json`):** Cả 4 lô hỏng đã được đưa về `L-NONE` với mức cải thiện chỉ số rõ rệt (`lo1 +50,3%` điểm, `lo3` ngược làn `85,7% → 14,3%`, `lo4` Bảng 4.3 `0% → 65,2%`, `lo6` lệch nền `+0,518 → +0,068 m`), đồng thời mẫu QC độc lập `60` box không ghi nhận bất kỳ lỗi `nang` nào và tỉ lệ lỗi chính lặp cao nhất chỉ là `E6 = 27,3%` (`< 30%`) ở `lo6`.
- **Điều nhóm bỏ sót:** (1) Nhiều cờ `E2` còn sót sau sửa ở `lo1/lo5/lo6` thực chất là **box ma bụi cây/gốc cây trên bồn vỉa hè (`E6`, 7/60 box QC)** chứ không phải xe thật bay khỏi mặt đường; (2) nhóm chưa quét toàn diện lỗi thiếu box **`E5`** trên toàn 36 frame (dù T1 đã chứng minh model sót `2` `Bus` tại `s02f10`); và (3) các lớp ít mẫu (`Bus n=2`, `Truck n=8`, `Pedestrian n=5–10`) chưa đủ cỡ mẫu để kết luận ở mức cả lô.
- **Báo cáo cá nhân từng thành viên:**
  - [603130_VoTienPhat.md](603130_VoTienPhat.md) (`P1` · MSSV chính thức `2A202603130`)
  - [603044_DinhThanhVinh.md](603044_DinhThanhVinh.md) (`P2` · MSSV chính thức `2A202603044`)
  - [603144_NguyenKhanhTung.md](603144_NguyenKhanhTung.md) (`P3` · MSSV chính thức `2A202603144`)
  - [603182_PhamDucTho.md](603182_PhamDucTho.md) (`P4` · MSSV chính thức `2A202603182`)
