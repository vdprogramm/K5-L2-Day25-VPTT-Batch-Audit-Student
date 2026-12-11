# TK-3 · Lô lo4 lớp Car bị co kích thước hệ thống ~0,85×

- **Mã:** TK-3
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Toàn bộ `135` box `Car` của `lo4` bị thu nhỏ khoảng `0,85×` trên cả 3 chiều (`trung vị 3,54 × 1,49 × 1,27 m` so với `4,02–4,39 × 1,73–1,83 × 1,49–1,56 m` ở các lô khác), làm `0,0%` box `Car` lọt Bảng 4.3 và `35,6%` bị cờ `E3`.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_size`: `n_car = 135`, `median_lwh_car = [3,54, 1,486, 1,274]`, `in_table_4_3_car = 0,0`, `e3_rate_car = 0,356`); `ket-qua/audit_log.csv` dòng 16–18 (`P3` mở `s02f06:p25`, `s02f27:p18`, `s04f07:p22` trên `cam01`/`cam05`/`cam06` và LiDAR cho thấy nắp hộp thấp hơn nóc điểm LiDAR ~`0,11 m` và ngắn hơn thân xe).
- **Ví dụ:** `s04f07, p22` (`Car`, `14,4 m`, kích thước `2,85 × 1,42 × 1,32 m` lọt thỏm bên trong thân xe) và `s02f27, p18` (`Car`, `15,5 m`, `2,98 × 1,43 × 1,27 m`).
- **Tác động:** Toàn bộ `135/135` `Car` (`79,4%` lô `lo4`) bị sai cạnh `> 0,2 m`, nếu Release sẽ tốn công chỉnh tay toàn bộ kích thước xe con.
- **Đề nghị:** Đội model kiểm tra lại hệ số scale anchor hoặc bước denormalize kích thước cho class `Car` (riêng `Cyclist` `lo4` vẫn bình thường `96,7%` trong Bảng 4.3).
- **Đã làm:** Đã giãn riêng `Car` với `--scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base` vào `ket-qua/lo4_fixed.json` (`135` box), đưa trung vị về `4,18 × 1,75 × 1,50 m`, tỉ lệ đạt Bảng 4.3 tăng `0,0% → 65,2%`, `E3` giảm `35,6% → 0,7%` (`L-NONE`), xác minh lại qua `s03f52:p4` (`203` điểm).
