# Báo cáo cá nhân · Đinh Thành Vinh (`2A202603044` · `P2`)

- **MSSV:** `2A202603044` *(mã số rút gọn khớp regex `[0-9]+` của `labkit`: `603044`)*
- **Nhóm:** VPTT · **Lớp:** K5 · L2
- **Vai trò theo [TEAM.md](../../TEAM.md):** Phụ trách script (`src/batch_checks.py`, `fix_lot.py`), xuất `batch_report.json`, `flags.csv`, `script_note.md`, và các tệp `ket-qua/lo<n>_fixed.json`.
- **Lô phụ trách theo vòng:** Vòng 1: `lo3, lo4` · Vòng 2: `lo1, lo2` (`5` box) · Vòng 3: `lo6` (`2` box) · QC `lo6` (`11` box).

## 1. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s02f10`) | `prelabel.py cost` chứng minh giữ pre-label tiết kiệm `69,3%` công | `checks.py` Day 24 bắt `E2` trên `p3, p10, p12` nhưng bỏ sót `2` `Bus` lớn | Thiết kế `batch_checks.py` tách rõ bẫy mẫu nhỏ và cộng hưởng |
| Lô của tôi ở vòng 1 (`lo3`, `lo4`) | `lo3` mắc `L-YAW` (`Cyclist`); `lo4` mắc `L-SIZE` (`Car`) | `lo3` `18/21 (85,7%)` `Cyclist` ngược làn; `lo4` `Car med 3,54×1,49×1,27` (`0%` Bảng 4.3) | Giao `P3` mở box trên camera xác nhận trước khi chạy `fix_lot.py` |
| Lô của tôi ở vòng 2 (`lo1`, `lo2`) | Xác nhận `lo1` lệch `L-XY` (`-0,35; +0,35`), `lo2` sạch `L-NONE` | `lo1 s01f59:p28` (`1` điểm), `s04f15:p9` (`0` điểm) trên `cam09`; `lo2` `p10, p4` ôm khít xe (`103–866` điểm) | Chạy `fix_lot.py --dx -0.35 --dy 0.35` cho `lo1`; giữ nguyên `lo2` |
| Lô của tôi ở vòng 3 (`lo6`) | Phép sửa `--dz -0.45` đưa `lo6` về mặt đất chuẩn | `s01f43:p33` (`260` điểm) khớp xe trên `cam06`; `s05f41:p19` hạ đúng độ cao | Tiếp tục soi `11` box QC của `lo6` |
| Một cảnh báo của script mà tôi cho là nhầm | Ở bản nháp đầu `batch_rule_xy`, `lo4 Car` nhích nhẹ `+16,3%` điểm | Do hộp `Car` của `lo4` bị co nhỏ `0,85×` nên dịch tâm về mảng điểm nóc làm tăng giả | Siết điều kiện `L-XY` phải đồng thuận `≥ 2` lớp (`n ≥ 12`), loại bỏ báo nhầm ở `lo4` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo1 s01f29:p34` (`Car`, `26,1 m`) | Sau khi dịch XY, box vẫn có cờ `E2` (`base-g = -0,84 m`); soi `cam08` thấy `ground_z` dính bồn cây | Không sửa Z cả lô theo cờ giả này; ghi `E7` nhẹ ở `qc.csv` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Ở `lo6` mẫu QC (`11` box), dù chỉ số cả lô đã về `+0,068 m`, vẫn có `3/11 (27,3%)` box bị chấm `E6` (`s02f34:p27`, `s03f57:p5`, `s03f57:p23`) vì model nhận nhầm bụi cây/gốc cây thành xe — điều này cho thấy script `rule_points (< 5 điểm)` hoàn toàn bó tay trước box ma cây cối có hàng trăm điểm LiDAR.

## 2. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi một box xảy ra rời rạc ở từng trường hợp (như một box ma `E6` ở bụi cây), còn **lỗi cả lô** là sai lệch đồng loạt một chiều trên cả lớp hoặc cả batch. Ví dụ mã **`L-XY`** ở `lo1`: cả `Car` (`+44,9%` điểm), `Cyclist` (`+72,1%`), và `Pedestrian` (`+256%`) đều đạt cực đại điểm LiDAR tại cùng một vector dịch `dx = -0,35, dy = +0,35 m` (tổng điểm tăng `28.652 → 43.076`, `+50,3%`), đủ để bất kỳ ai chạy `batch_rule_xy` xác minh lại.
2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?** Giữ phép sửa khi: (a) quy tắc lô chuyển từ cờ sang **`L-NONE`** và chỉ số mục tiêu cải thiện mạnh (ví dụ ở `lo1`, `shift_car` về `[0, 0]`, số điểm `Car` tăng `23.798 → 34.517`, `E6` toàn lô giảm từ `18 → 5`), và (b) mở lại 2 box khác ở Vòng 3 (`s01f29:p13` đạt `438` điểm, `s05f39:p29` đạt `853` điểm ôm trọn xe trên `cam01`). Nếu số điểm trong hộp giảm hoặc xuất hiện lệch mới thì phải hoàn tác.
3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?** Chọn **`Hold`** (không đổi sang Release/Rework trước `submit-d25`) và ghi rõ lý do vào trường **`qc_shortfall`** của lô tương ứng trong **`ket-qua/diagnosis.json`**, kèm giải thích trong `ket-qua/decision.md`.
