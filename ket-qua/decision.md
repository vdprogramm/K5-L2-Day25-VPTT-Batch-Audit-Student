# Quyết định cho 6 batch · Nhóm VPTT

Seed QC: `random.seed("VPTT")` · lệnh: `python scripts/qc_sample.py draw data --group VPTT --fixed ket-qua --out ket-qua/qc.csv` · số box: `60`

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
| --- | --- | --- | ---: | ---: | --- | --- |
| `lo1` | **Release** | `L-XY` (đã sửa) | 0 (`0/9`; `3 E2/E7 nhe`) | 0 | `quy trình` | Sau dịch `dx=-0,35, dy=+0,35` (`220` box): điểm trong box tăng `28.652 → 43.076` (`+50,3%`), `batch_report_sau_sua.json = L-NONE`, QC `0/9` lỗi chính |
| `lo2` | **Release** | `L-NONE` | 0 (`0/9`) | 0 | — | Không vượt ngưỡng script (`Car 4,39×1,83×1,56`, `base = -1,75 m`, hướng đúng làn `86–92%`), QC `0/9` lỗi chính |
| `lo3` | **Release** | `L-YAW` (đã sửa) | 1 (`E4 1/8 = 12,5%`) | 0 | `model` | Sau xoay `Cyclist dyaw=3,14159` (`38` box): tỉ lệ ngược làn giảm `85,7% → 14,3%`, `L-NONE`, QC chỉ còn `1` lỗi lẻ `E4` (`12,5% ≤ 30%`) |
| `lo4` | **Release** | `L-SIZE` (đã sửa) | 1 (`E6 1/10 = 10,0%`) | 0 | `model` | Sau giãn `Car ×1,18` giữ đáy (`135` box): trung vị `(4,18; 1,75; 1,50)`, đạt Bảng 4.3 `0,0% → 65,2%`, `L-NONE`, QC chỉ còn `1` box ma bụi cây `E6` |
| `lo5` | **Release** | `L-NONE` | 2 (`E6 2/13 = 15,4%`) | 0 | — | Không có lỗi cả lô (`L-NONE`, `Pedestrian n=10 < 12`), giữ nguyên pre-label gốc; QC có `2/13` box ma cây ven lề (`15,4% ≤ 30%`) |
| `lo6` | **Release** | `L-Z` (đã sửa) | 3 (`E6 3/11 = 27,3%`) | 0 | `cảm biến` | Sau hạ `dz=-0,45` (`192` box): `Car base-g` giảm `+0,518 → +0,068 m`, `pts` tăng `+23,2%`, `L-NONE`; QC có `3/11` box ma bụi cây (`27,3% ≤ 30%`) |

Luật quyết định nhóm dùng: **Giữ nguyên luật quyết định trong `README.md` và `scripts/qc_sample.py`**: áp dụng phán quyết trên **tệp cuối sau sửa** (`final_file`), chỉ **Hold** khi thiếu bằng chứng / `< 8` box đủ điều kiện, **Rework** khi `batch_report_sau_sua.json` vẫn còn lỗi cả lô hoặc một mã lỗi chính lặp `> 30%` trong mẫu QC; còn lại **Release** và chuyển các lỗi lẻ (`E1`/`E4`/`E6`) vào phiếu lỗi `TK-*`.
