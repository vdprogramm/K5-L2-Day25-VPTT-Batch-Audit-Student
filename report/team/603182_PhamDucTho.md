# Báo cáo cá nhân · Phạm Đức Thọ (`2A202603182` · `P4`)

- **MSSV:** `2A202603182` *(mã số rút gọn khớp regex `[0-9]+` của `labkit`: `603182`)*
- **Nhóm:** VPTT · **Lớp:** K5 · L2
- **Vai trò theo [TEAM.md](../../TEAM.md):** Phụ trách QC (`qc.csv` `≥ 60` box, `decision.md`, `diagnosis.json`), tổng hợp `group_report.md` và ghép `present.pdf`.
- **Lô phụ trách theo vòng:** Vòng 1: `lo6` · Vòng 2: `lo5` (`2` box) · Vòng 3: `lo3, lo4` (`4` box) · QC `lo3, lo4` (`18` box) + tổng hợp `60` box toàn nhóm.

## 1. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s02f10`) | Pre-label giảm `69,3%` công nhưng không thay thế kiểm định | `p1, p5, p8` giữ nguyên tới `v1`, nhưng `p10, p12` lệch `0,35–0,63 m` và sót `2` `Bus` | Áp dụng quy trình rút mẫu `seed="VPTT"` để chốt độc lập ở T6 |
| Lô của tôi ở vòng 1 (`lo6`) | `lo6` mắc lỗi `L-Z` bay cao toàn lô | `Car base-g = +0,518 m` (`E2=77,8%`), `Cyclist +0,555 m` (`E2=71,4%`) | Chuyển `P1` soi xác nhận ở Vòng 2 trước khi hạ `dz = -0,45 m` |
| Lô của tôi ở vòng 2 (`lo5`) | `lo5` sạch ở cấp lô (`L-NONE`) nhưng có lỗi lẻ `E1` | `s01f40:p37` (`792` điểm) khớp hoàn toàn; `s04f13:p17` (`cam05`) xe van trắng quay ngược đầu `E1` | Không biến đổi cả lô `lo5`, lập phiếu `TK-5` cho lỗi lẻ của model |
| Lô của tôi ở vòng 3 (`lo3`, `lo4`) | Phép sửa ở `lo3` (`dyaw=π`) và `lo4` (`1,18×`) đạt yêu cầu | `lo3 s03f45:p5`, `s04f59:p14` (`cam06/08`) mũi tên `yaw` đúng chiều; `lo4 s03f52:p4` (`203` điểm) hết co | Rút mẫu QC `60` box (`qc_sample.py draw --group VPTT --fixed ket-qua`) |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `E2` (`base-g = +1,08 m`) trên `lo5 s02f33:p6` trong mẫu QC | Soi `cam05` + LiDAR thấy xe máy đi đúng mặt cầu/dải phân cách, `ground_z = -4,26 m` bị tụt xuống rãnh dốc | Chấm `OK` cho box này ở `qc.csv` và ghi chú nguyên nhân `ground_z` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo5 s04f13:p17` (`Car`, `14,6 m`) | Nhìn thông số LiDAR đáy `0,00 m`, kích thước `4,16×1,74×1,62` rất đẹp; nhưng soi `cam05` phát hiện hộp quay ngược `180°` | Đưa thành ví dụ trọng tâm của Slide 5 và phiếu lỗi `TK-5` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Khi tổng hợp mẫu QC `60` box, `lo6` có tỉ lệ lỗi chính `E6 = 3/11 (27,3%)` — tiệm cận ngưỡng `30%` gợi ý `Rework`. Tuy nhiên soi trực tiếp `cam01`/`cam08` cho thấy cả `3` box (`s02f34:p27`, `s03f57:p5`, `s03f57:p23`) đều là **box ma trên bụi cây/cột vỉa hè** (lỗi lẻ cố hữu của PointPillars, cũng gặp ở `lo4` và `lo5`), không phải lỗi cả lô còn sót, nên giữ **`Release`** cho `lo6` là có căn cứ.

## 2. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi một box là sai sót rời rạc (ví dụ `lo5 s04f13:p17` ngược đầu `E1` cá biệt), còn **lỗi cả lô** là lỗi lặp có hệ thống trên đa số box của một class hoặc cả lô. Ví dụ **`L-YAW`** ở `lo3`: **`18/21 (85,7%)`** `Cyclist` chạy dọc đường quay ngược chiều lưu thông (và `7/17 = 41,2%` đối đầu `Car ≤ 8 m`), xác nhận trên `cam06/08` ở `s03f45:p10`, `s04f59:p9`, `s05f24:p30` — bất kỳ ai kiểm tra `cyclist_lane_opposite_rate` trên `lo3` đều tái lập được kết quả này.
2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?** Giữ phép sửa khi: (a) chỉ số toàn lô chuyển về `L-NONE` và cải thiện đúng hướng (ở `lo3`, tỉ lệ `Cyclist` ngược làn giảm từ **`85,7% → 14,3%`** và ngược `Car ≤ 8 m` giảm `41,2% → 17,6%`), và (b) mở lại 2 box khác ở Vòng 3 (`s03f45:p5`, `s04f59:p14`) thấy mũi tên hướng đầu trên camera chỉ đúng chiều di chuyển của người lái. Nếu tỉ lệ ngược làn không giảm hoặc tăng lên thì phải hoàn tác.
3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?** Nhóm chọn quyết định **`Hold`** (và giữ nguyên `Hold` tới khi nộp `submit-d25`), ghi rõ số lượng còn lại vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** và nêu trong `ket-qua/decision.md`.
