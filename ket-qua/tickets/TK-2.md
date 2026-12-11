# TK-2 · Lô lo3 toàn bộ lớp Cyclist bị ngược hướng yaw 180°

- **Mã:** TK-2
- **Batch:** lo3
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Lớp `Cyclist` (`38` box `≤ 50 m`) trong `lo3` bị đảo ngược hướng đầu–đuôi `180°` (`π rad`), khiến `18/21 (85,7%)` `Cyclist` chạy dọc làn đường quay ngược chiều lưu thông và `7/17 (41,2%)` lệch `> 135°` so với `Car` cạnh bên trong `8 m`.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_yaw`: `cyclist_lane_opposite_rate = 0,857`, trong khi `lo2` chỉ `0,08` và `lo5` là `0,357`); `ket-qua/audit_log.csv` dòng 13–15 (`P3` mở `s03f45:p10`, `s04f59:p9`, `s05f24:p30` trên `cam08` và `cam06` xác nhận mặt trước xanh lá và mũi tên `yaw` của box chỉ về đuôi xe máy/xe đạp).
- **Ví dụ:** `s03f45, p10` (`Cyclist`, `15,2 m`, xe máy chạy sang trái nhưng `yaw = 181°` chỉ sang phải trên `cam08`) và `s05f24, p30` (`Cyclist`, `13,8 m`, xe máy chạy sang phải nhưng `yaw = 296°` chỉ ngược sang trái).
- **Tác động:** Ảnh hưởng trực tiếp `38/38` `Cyclist` (`20,8%` tổng số box của `lo3`); nếu Release nguyên trạng thì toàn bộ `Cyclist` đều bị phạt `E1` nặng (lệch `yaw > 10°`), hỏng dữ liệu dự báo hướng chuyển động.
- **Đề nghị:** Đội model kiểm tra lại quy ước góc `yaw` cho lớp `Cyclist` trong khâu hậu xử lý/chuyển trục KITTI→VF (có thể bị cộng nhầm `π` khi ánh xạ riêng lớp này).
- **Đã làm:** Đã xoay riêng lớp `Cyclist` bằng `scripts/fix_lot.py --class Cyclist --dyaw 3.14159` ra `ket-qua/lo3_fixed.json` (`38` box), xác minh lại trên `s03f45:p5` (`cam08`) và `s04f59:p14` (`cam06`), tỉ lệ ngược làn giảm từ `85,7%` xuống `14,3%` (`L-NONE`).
