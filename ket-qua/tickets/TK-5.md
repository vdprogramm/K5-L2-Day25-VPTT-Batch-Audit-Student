# TK-5 · Lỗi lẻ của model PointPillars (box rỗng E6 ở 15–50 m và ngược hướng E1 cá biệt)

- **Mã:** TK-5
- **Batch:** lo5 (và rải rác ở lo1, lo3, lo4, lo6)
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E6, E1, E2
- **Hiện tượng:** Ngay cả trên lô sạch `lo5` (`L-NONE`) và các lô đã gỡ lỗi hệ thống, model PointPillars vẫn sinh ra `10/123 (8,1%)` box `Car` ít/rỗng điểm (`E6`) toàn bộ ở khoảng cách `15–50 m`, cùng các ca ngược hướng cá biệt `E1` ở cự ly gần và lệch `E2` trên `Pedestrian` đứng vỉa hè.
- **Bằng chứng:** `ket-qua/flags.csv` (`lo5 Car`: `8` cờ `E6` ở `15–30 m`, `2` cờ `E6` ở `30–50 m`, `0` cờ `E6` ở `< 15 m`; tổng `lo1+lo3+lo4+lo5+lo6` còn hàng chục cờ `E6`/`E2` lẻ sau sửa); `ket-qua/audit_log.csv` dòng 19 (`P4` mở `lo5 s04f13:p17` `Car` `14,6 m` thấy đáy bám đất `0,00 m` nhưng hộp quay ngược đầu về đuôi xe van trắng trên `cam05`) và dòng 30 (`lo4 s04f07:p2` gần hàng rào ven đường).
- **Ví dụ:** `lo5: s04f13, p17` (`Car`, `14,6 m`, `E1` cá biệt trên `cam05`) và `lo6: s05f41, p19` (`Car`, `13,7 m`, `E7` nhẹ trước xe buýt, `24` điểm).
- **Tác động:** Tuy không phải lỗi cả lô (không làm hỏng toàn lô), mỗi box ma `E6` hoặc ngược đầu `E1` vẫn tốn `0,3–0,5` công xóa/sửa tay và có thể lọt qua bước kiểm tự động nếu không soi camera.
- **Đề nghị:** Đội model bổ sung lọc điểm tối thiểu theo cự ly (`min_points` phân tầng `15–50 m`) và tăng cường mẫu `van/truck` và `Pedestrian` vỉa hè trong tập huấn luyện.
- **Đã làm:** Nhóm giữ nguyên lô sạch `lo5` không chạy phép biến đổi toàn lô (`final_file: ""`) và ghi nhận các ca lỗi lẻ này để kiểm tra tiếp trong khâu QC `60` box.
