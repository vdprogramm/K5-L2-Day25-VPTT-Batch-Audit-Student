# Kế hoạch kiểm định · Nhóm VPTT

- **Mã nhóm:** VPTT · **Lớp:** K5 · L2
- **Số liệu đầu vào (`check_setup.py --data data --counts`):**
  - `lo1`: 6 frame — Car 142, Cyclist 69, Pedestrian 9 (220 box)
  - `lo2`: 6 frame — Bus 4, Car 82, Cyclist 34, Pedestrian 14, Truck 11 (145 box)
  - `lo3`: 6 frame — Car 138, Cyclist 38, Pedestrian 7 (183 box)
  - `lo4`: 6 frame — Car 135, Cyclist 30, Pedestrian 5 (170 box)
  - `lo5`: 6 frame — Car 123, Cyclist 49, Pedestrian 10 (182 box)
  - `lo6`: 6 frame — Car 128, Cyclist 59, Pedestrian 5 (192 box)

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` — sai độ cao cả lô):** Ít nhất một trong 6 lô bị dịch trục z hệ thống trên các class đông (`Car`, `Cyclist`, n ≥ 12) do lệch hiệu chuẩn chiều cao hoặc tham số xuất pre-label. **Bác bỏ nếu** mọi lô đều có `|median(base - ground_z)| ≤ 0,35 m` (và lệch đáy tham chiếu README ≤ 0,25 m) trên tất cả các class có n ≥ 12.
- **H2 (`L-SIZE` — sai kích thước cả class):** Ít nhất một lô bị co/giãn kích thước hệ thống trên class đông (`Car` hoặc `Cyclist`, n ≥ 12). **Bác bỏ nếu** mọi lô đều có trung vị `(l, w, h)` nằm trong Bảng 4.3 và tỉ lệ lỗi `E3 < 40 %` trên tất cả các class có n ≥ 12.
- **H3 (`L-XY` — lệch vị trí mặt bằng cả lô):** Ít nhất một lô bị dịch ngang `(dx, dy)` có hệ thống giữa tọa độ box và đám mây điểm LiDAR. **Bác bỏ nếu** phép dò dịch ngang chung tốt nhất trong `±1,0 m` không vượt `0,25 m` hoặc không làm tăng ≥ 10 % số điểm LiDAR trên mặt đất lọt vào box đồng thời trên ≥ 2 class.
- **H4 (`L-YAW` — ngược hướng trên `Cyclist` hoặc xoay trục trên `Car`):** Có lô bị lật hướng `yaw` có hệ thống trên `Cyclist` (so với `Car` lân cận trong 8 m) hoặc xoay 90° trên `Car`. **Bác bỏ nếu** tỉ lệ `Cyclist` lệch `yaw > 135°` so với `Car` gần nhất trong 8 m đều `< 50 %` (khi có ≥ 8 cặp) và xác nhận camera trên ≥ 2 box không thấy ngược đầu, đồng thời tỉ lệ `Car` có điểm trải ngang rộng hơn dọc `< 50 %`.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box và `median(base - ground_z)` | Car, Cyclist, Pedestrian, Truck (cảnh báo khi n ≥ 12) | Mặt đất quanh box `ctx.ground_z` và đáy tham chiếu README | `|median(base - ground_z)| > 0,35 m` (dự phòng `|base - ref| > 0,25 m`) |
| Trung vị `l, w, h`, tỉ lệ trong Bảng 4.3, tỉ lệ `E3` | Car, Cyclist, Pedestrian, Truck (cảnh báo khi n ≥ 12) | Bảng 4.3 (README) và các lô còn lại | Trung vị ngoài Bảng 4.3 hoặc `E3 ≥ 40 %` |
| Phép dịch ngang `(dx, dy)` tối ưu điểm LiDAR trên mặt đất trong box | Các class có n ≥ 12 | Điểm LiDAR thực quanh box (`±1,0 m`, bước `0,1 m`) | `hypot(dx, dy) ≥ 0,25 m`, tăng ≥ 10 % điểm, ≥ 2 class đồng thuận (`≤ 0,3 m`) |
| Tỉ lệ `Cyclist` lệch `yaw > 135°` so với `Car` gần nhất trong 8 m; tỉ lệ `Car` xoay 90° | Cyclist, Car | Hàng xóm `ctx.neighbors(8 m)` và trục phân bố điểm `ctx.points_in` | `≥ 50 %` (với ≥ 8 cặp Cyclist hoặc ≥ 12 Car) |
| Tỉ lệ cờ từng box theo mã `E2`, `E3`, `E6` | Car, Cyclist, Pedestrian, Truck | Các lô còn lại | `E6 ≥ 50 %` trên class có n ≥ 12 (`L-OTHER`) |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 1 | 6 |
| lo2 | 0 | 3 | 2 | 1 | 6 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| Dự phòng chung | 0 | 0 | 0 | 3 | 3 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box: ưu tiên mở tối đa 3 box bị cảnh báo nặng nhất (khoảng cách 8–25 m, nhiều điểm LiDAR, thuộc các frame khác nhau) ở vòng 2; với lô đã sửa mở thêm 2 box khác ở vòng 3 để xác minh; với lô không bị script cảnh báo mở ngẫu nhiên 2 box (ưu tiên class nghi vấn như Cyclist hoặc box gần ego) để tránh bỏ sót.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** mở tối đa **3 box** (xem cả góc nhìn bên, góc nhìn từ trên và ảnh camera khi liên quan hướng `yaw`) để xác nhận trước khi chạy `fix_lot.py` sửa cả lô.
- **Coi batch không có lỗi hàng loạt (`L-NONE`) khi:** không có quy tắc `batch_rule_*` nào cảnh báo trên class đủ mẫu (`n ≥ 12`) và mở kiểm tra ngẫu nhiên 2 box không thấy cùng một lỗi lặp lại theo một chiều hệ thống.
- **Kết luận là lỗi hàng loạt (`L-*`) khi:** script chỉ ra độ lệch rõ rệt so với mặt đất/điểm LiDAR/Bảng 4.3 và vượt hẳn các lô còn lại trên class đủ mẫu (`n ≥ 12`), đồng thời mở xác nhận trên CVAT (≥ 2/3 box mở) cho thấy đúng cùng một kiểu lệch.
- **Sau khi sửa cả lô:** chạy lại `batch_checks.py --fixed ket-qua` và mở lại ít nhất **2 box khác** ở vòng 3; chỉ giữ phép sửa nếu chỉ số hết cảnh báo và box ôm khớp điểm tốt hơn bản gốc, ngược lại hoàn tác.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 15:35: Bổ sung kiểm tra hướng làn đường cho `Cyclist` (`|cos(yaw)| > 0,7`, làn `y < 0` đi `+x`, làn `y > 3` đi `-x`, ngưỡng ngược hướng `≥ 65%` với `n_aligned ≥ 10`) song song với chỉ số `Cyclist` vs `Car ≤ 8 m` trong `batch_rule_yaw`, vì ở `lo3` chỉ có `17` cặp trong bán kính `8 m` (xe đỗ/rẽ gây nhiễu còn `41,2%`) trong khi kiểm tra theo làn cho tín hiệu rõ `18/21 (85,7%)` ngược hướng và giảm tối thiểu `0,25 → 0,25 m` đồng thuận 2 lớp (`gain ≥ 15%`) ở `batch_rule_xy` để tránh báo nhầm `lo4` (chỉ co kích thước `Car`).

