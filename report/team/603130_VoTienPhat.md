# Báo cáo cá nhân · Võ Tiến Phát (`2A202603130` · `P1`)

- **MSSV:** `2A202603130` *(mã số rút gọn khớp regex `[0-9]+` của `labkit`: `603130`)*
- **Nhóm:** VPTT · **Lớp:** K5 · L2
- **Vai trò theo [TEAM.md](../../TEAM.md):** Phụ trách nhật ký (`audit_log.csv`, `fix_log.csv`, ngân sách `40` lượt), `model_defect_report.md`, phiếu lỗi (`TK-1`…`TK-5`), rà soát tên tệp/kiểm tra `labkit`.
- **Lô phụ trách theo vòng:** Vòng 1: `lo1, lo2` · Vòng 2: `lo6` (`3` box) · Vòng 3: `lo5` (`2` box) · QC `lo5` (`13` box).

## 1. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s02f10`) | Pre-label tiết kiệm `69,3%` công sửa (`4,3` vs `14,0`) nhưng không tin tuyệt đối `pp_score` | `p3` điểm `0,90` vẫn ngắn `3,67 m` và bay cao `E2`; sót `2` `Bus` thật (`#5050`, `#5051`) | Ghi nhận lỗi sót `Bus` vào mục `Chưa xem` của `model_defect_report.md` |
| Lô của tôi ở vòng 1 (`lo1`, `lo2`) | `lo1` mắc `L-XY`; `lo2` sạch (`L-NONE`) | `lo1` `shift_all=[-0,35; +0,35]` tăng điểm `+50,3%`; `lo2` `Car 4,39×1,83×1,56`, `base -1,75 m` | Chuyển `lo1` cho `P2` mở box xác nhận trên LiDAR/camera |
| Lô của tôi ở vòng 2 (`lo6`) | Xác nhận `lo6` mắc `L-Z` bay cao `+0,45–0,55 m` toàn lô | `s01f43:p9` (`+0,81 m`), `s03f57:p15` (`+1,04 m`), `s04f47:p13` (`+1,08 m`) lơ lửng trên ảnh `cam06/01` | Chạy `fix_lot.py --dz -0.45` ra `lo6_fixed.json`, ghi `fix_log.csv` |
| Lô của tôi ở vòng 3 (`lo5`) | `lo5` sạch ở mức cả lô (`L-NONE`), giữ pre-label gốc | `s05f19:p17` (`867` điểm) và `s01f40:p11` (`206` điểm) ôm xe đúng chiều | Theo dõi các box ma `E6` ven lề trong mẫu QC `lo5` (`13` box) |
| Một cảnh báo của script mà tôi cho là nhầm | `Pedestrian n=10` của `lo5` lệch `base-g = +0,494 m` | Nhiều người đi bộ đứng trên vỉa hè cao hơn lòng đường `ground_z`, cỡ mẫu `< 12` | Không sửa `lo5`, siết `MIN_CLASS_N = 12` để tránh báo nhầm `L-Z` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo6 s01f43:p9` (`Car`, `14,5 m`) | Ban đầu chỉ thấy bay `+0,81 m`, soi kỹ `cam06+BEV` thấy box còn trượt dọc nhẹ phần capo | Giữ phép sửa `dz=-0,45` cho cả lô và ghi chú lệch lẻ vào `TK-4` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Khi chấm `13` box QC của `lo5`, tôi nhận ra `2` box `s01f18:p11` và `s01f18:p19` thực chất là thân cây/gốc cây trên vỉa hè bị model nhận nhầm thành `Car`/`Cyclist` (`E6`); nếu không chiếu lên `cam01` mà chỉ nhìn số `E2` thì rất dễ hiểu nhầm thành lỗi độ cao của lô.

## 2. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi một box là sai sót cục bộ trên từng đối tượng riêng lẻ (ví dụ `lo5 s04f13:p17` bị ngược đầu `E1` hoặc một box ma `E6` dính bụi cây), còn **lỗi cả lô** là cùng một độ lệch lặp lại một chiều có hệ thống trên cả lớp hoặc toàn lô. Ví dụ mã **`L-Z`** ở `lo6`: toàn bộ `128` `Car` có trung vị `base - ground_z = +0,518 m` (`77,8%` bị `E2`) và `59` `Cyclist` có `+0,555 m` (`71,4%` bị `E2`) — bất kỳ ai chạy lại `src/batch_checks.py` hoặc mở 3 box ngẫu nhiên ở side view đều kiểm chứng được độ lệch dương đồng nhất này.
2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?** Phải thỏa đồng thời hai bằng chứng: (a) **chỉ số script hết cảnh báo và cải thiện thực chất trên toàn lô**, ví dụ ở `lo6` sau `--dz -0.45`, `median(base - ground_z)` của `Car` giảm từ `+0,518 m → +0,068 m`, `E2` giảm `77,8% → 29,9%`, số điểm LiDAR trong hộp tăng `36.098 → 44.480` (`+23,2%`), và `batch_report_sau_sua.json` trả `L-NONE`; và (b) **mở lại ít nhất 2 box khác ở Vòng 3** (như `s01f43:p33` với `260` điểm và `s05f41:p19` trên `cam05/cam06`) thấy đáy hộp hạ đúng xuống thân xe gần mặt đường. Nếu `base-g` bị âm quá sâu hoặc điểm trong hộp giảm thì phải hoàn tác ngay.
3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?** Nhóm bắt buộc chọn **`Hold`** (giữ nguyên đến lúc nộp `submit-d25`), đồng thời ghi lý do thiếu mẫu vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) và giải thích thêm trong `ket-qua/decision.md`.
