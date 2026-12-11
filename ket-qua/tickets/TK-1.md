# TK-1 · Lô lo1 lệch tọa độ mặt bằng XY toàn lô (+0,35; −0,35 m)

- **Mã:** TK-1
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Toàn bộ 220 box của `lo1` (`Car 142`, `Cyclist 69`, `Pedestrian 9`) bị dịch khỏi cụm điểm LiDAR thực tế trung bình `(+0,35; −0,35) m`, khiến `18` box rỗng điểm (`E6`) và số điểm LiDAR trên mặt đất lọt vào box giảm `33,5%` so với vị trí đúng.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_xy`: `shift_car = [-0,35, +0,35]` tăng điểm `23.798 → 34.484` `+44,9%`, `shift_cyclist = [-0,40, +0,35]` tăng `4.713 → 8.113` `+72,1%`, toàn lô `28.652 → 43.076` `+50,3%`); `ket-qua/audit_log.csv` dòng 8–10 (`P2` mở 3 box `s01f59:p28`, `s04f15:p9`, `s05f39:p43` đều thấy cụm điểm xe/người lệch ra ngoài khung box trên `cam09`/`cam01` và BEV).
- **Ví dụ:** `s01f59, p28` (`Car`, `12,2 m`, trước sửa chỉ có `1` điểm trong box trên `cam09`/BEV) và `s04f15, p9` (`Car`, `23,9 m`, trước sửa `0` điểm trong box).
- **Tác động:** Ảnh hưởng cả `220/220` box (`219` box `≤ 50 m`); nếu Release bản gốc sẽ làm lệch tâm `> 0,49 m` (vượt ngưỡng `0,3 m` của công sửa) trên gần như toàn bộ lô.
- **Đề nghị:** Đội model/pipeline kiểm tra lại ma trận biến đổi tọa độ và bước trừ/cộng offset LiDAR–ego khi xuất pre-label cho batch `lo1`.
- **Đã làm:** Đã chạy `scripts/fix_lot.py` dịch toàn lô `--dx -0.35 --dy 0.35` thành `ket-qua/lo1_fixed.json` (`220` box), xác minh lại `s01f29:p13` (`438` điểm) và `s05f39:p29` (`853` điểm, khớp xe trắng trên `cam01`), `batch_report_sau_sua.json` về `L-NONE` (`shift_car = [0, 0]`).
