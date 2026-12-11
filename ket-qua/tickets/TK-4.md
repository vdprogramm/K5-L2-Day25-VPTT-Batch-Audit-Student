# TK-4 · Lô lo6 toàn bộ box bị bay cao hệ thống +0,45–0,55 m trên trục Z

- **Mã:** TK-4
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ `192` box của `lo6` bị nâng cao hơn mặt đường `ctx.ground_z` trung bình `+0,518 m` ở `Car` (`n = 128`) và `+0,555 m` ở `Cyclist` (`n = 59`), khiến `135/178 (75,8%)` box có nền xung quanh bị gắn cờ `E2`.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_base`: `median_base_car = -1,23 m` vs tham chiếu `-1,74 m`, `median_base_minus_ground_car = +0,518 m`, `e2_rate_car = 0,778`; `Cyclist +0,555 m`, `e2_rate_cyclist = 0,714`); `ket-qua/audit_log.csv` dòng 21–23 (`P1` mở `s01f43:p9`, `s03f57:p15`, `s04f47:p13` trên `cam06`/`cam01` và side view xác nhận đáy box bay lơ lửng phía trên mui/capo xe `+0,81 m` đến `+1,08 m`).
- **Ví dụ:** `s01f43, p9` (`Car`, `14,5 m`, `base - ground = +0,81 m`, `pts_in = 2` trên `cam06`) và `s04f47, p13` (`Car`, `20,5 m`, `base - ground = +1,08 m` trên `cam01`).
- **Tác động:** Ảnh hưởng `192/192` box trên mọi lớp; hầu hết tâm 3D lệch `> 0,3 m` theo trục Z, không thể dùng trực tiếp mà không hạ độ cao toàn lô.
- **Đề nghị:** Đội model và thu thập dữ liệu rà soát lại độ cao lắp cảm biến LiDAR hoặc tham số `delta_z` chuẩn hóa mặt đường cho phiên bản thu của `lo6`.
- **Đã làm:** Đã chạy `scripts/fix_lot.py --dz -0.45` tạo `ket-qua/lo6_fixed.json` (`192` box), đưa `median(base - ground_z)` của `Car` từ `+0,518 m → +0,068 m` (`E2` giảm `77,8% → 29,9%`), `Cyclist` từ `+0,555 m → +0,105 m`, tổng điểm LiDAR trên mặt đất trong box tăng `36.098 → 44.480` (`+23,2%`), xác minh lại trên `s01f43:p33` (`260` điểm).
