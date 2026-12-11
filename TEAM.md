# TEAM · Day 25

- Mã nhóm: VPTT
- Lớp: K5 · L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 603130 | Võ Tiến Phát | P1 | Phụ trách nhật ký (`audit_log.csv`, `fix_log.csv`, ngân sách 40 lượt), `model_defect_report.md`, phiếu lỗi (`TK-*`); V1: `lo1, lo2`, V2: `lo6`, V3: `lo5` |
| 603044 | Đinh Thành Vinh | P2 | Phụ trách script (`batch_checks.py`, `fix_lot.py`), xuất `batch_report.json`, `script_note.md`, `lo<n>_fixed.json`; V1: `lo3, lo4`, V2: `lo1, lo2`, V3: `lo6` |
| 603144 | Nguyễn Khánh Tùng | P3 | Phụ trách hướng dẫn (`audit_plan.md`, mã lỗi, luật quyết định, `root_cause`), kiểm soát T1–T2, nhắc giờ/đổi vòng; V1: `lo5`, V2: `lo3, lo4`, V3: `lo1, lo2` |
| 603182 | Phạm Đức Thọ | P4 | Phụ trách QC (`qc.csv` ≥ 60 box, `decision.md`, `diagnosis.json`), tổng hợp `group_report.md` & `present.pdf`; V1: `lo6`, V2: `lo5`, V3: `lo3, lo4` |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P3 · Nguyễn Khánh Tùng |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Đinh Thành Vinh |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P1 · Võ Tiến Phát |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Phạm Đức Thọ |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | Nhóm 4 người — kiêm nhiệm: P3 nhắc giờ/đổi vòng, P1 soát tên tệp/labkit, P4 ghép slide |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
