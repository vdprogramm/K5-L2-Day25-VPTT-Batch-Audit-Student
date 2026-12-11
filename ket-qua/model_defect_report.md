# Báo cáo lỗi model · Nhóm VPTT

## 1. Tóm tắt

Trong 6 lô pre-label (`1.060` box `≤ 50 m`), kiểm định tự động kết hợp soi xác nhận `28/40` lượt trên CVAT/camera phát hiện **4 lô mắc lỗi cả lô** (`lo1: L-XY`, `lo3: L-YAW` trên `Cyclist`, `lo4: L-SIZE` trên `Car`, `lo6: L-Z`) và **2 lô sạch** (`lo2`, `lo5` đạt `L-NONE` dù vẫn còn lỗi lẻ rải rác). Toàn bộ `4` lô hỏng đã được sửa bằng một phép biến đổi toàn lô qua `scripts/fix_lot.py` (`220` box `lo1`, `38` `Cyclist` `lo3`, `135` `Car` `lo4`, `192` box `lo6`), kéo số cờ mức hộp từ **`516`** xuống **`394`** và đưa cả `6/6` lô về `L-NONE` trong `batch_report_sau_sua.json`. Sau sửa vẫn còn các lỗi lẻ đặc trưng của PointPillars ở dải xa `30–50 m` và đối tượng thưa điểm (`E6`, `E2` cục bộ, `E1` cá biệt như `lo5 s04f13:p17`), được tách riêng sang các phiếu lỗi `TK-1` … `TK-5`.

## 2. Lỗi theo class × khoảng cách × batch

Số liệu dạng `số box bị cờ / tổng box (chi tiết cờ)` từ `ket-qua/flags.csv` (bản gốc trước sửa) và `batch_report.json` (`L-YAW` của `lo3`).

| Batch | Class | `< 15 m` | `15–30 m` | `30–50 m` | Nguồn số |
| --- | --- | ---: | ---: | ---: | --- |
| `lo1` | `Car` | `10/29` (`E2:9,E6:2`) | `22/55` (`E2:18,E3:1,E6:6`) | `24/57` (`E2:23,E6:4`) | `flags.csv` + `L-XY` (`+44,9%` điểm) |
| `lo1` | `Cyclist` | `7/9` (`E2:7`) | `23/35` (`E2:21,E6:2`) | `8/25` (`E2:7,E6:2`) | `flags.csv` + `L-XY` (`+72,1%` điểm) |
| `lo1` | `Pedestrian` | `0/1` | `2/3` (`E2:2,E3:1,E6:1`) | `4/5` (`E2:3,E6:1`) | `flags.csv` + `L-XY` (`+256%` điểm) |
| `lo2` | `Car` | `1/17` (`E2:1`) | `3/17` (`E2:3`) | `4/27` (`E2:3,E3:1`) | `flags.csv` |
| `lo2` | `Cyclist` | `0/3` | `5/16` (`E2:4,E3:4`) | `4/11` (`E2:1,E3:4`) | `flags.csv` |
| `lo2` | `Pedestrian` | `1/3` (`E2:1`) | `0/5` | `1/5` (`E2:1,E6:1`) | `flags.csv` |
| `lo2` | `Truck` / `Bus` | `0/3` (`Truck`) | `1/3` (`E2:1`, `Truck`) | `1/4` (`E3:1`, `Bus`) | `flags.csv` |
| `lo3` | `Car` | `4/31` (`E2:3,E3:1`) | `6/43` (`E2:5,E6:2`) | `23/64` (`E2:22,E6:2`) | `flags.csv` |
| `lo3` | `Cyclist` | `4/9` (`E2:4`) | `5/15` (`E2:5`) | `6/14` (`E2:6`) | `flags.csv` + `L-YAW` (`18/21` ngược làn) |
| `lo3` | `Pedestrian` | `0/0` | `1/3` (`E2:1`) | `2/4` (`E2:1,E3:1`) | `flags.csv` |
| `lo4` | `Car` | `17/28` (`E2:10,E3:15`) | `24/51` (`E2:14,E3:18,E6:4`) | `24/56` (`E2:12,E3:15,E6:5`) | `flags.csv` + `L-SIZE` (`0%` Bảng 4.3) |
| `lo4` | `Cyclist` | `3/4` (`E2:3`) | `10/16` (`E2:10`) | `1/10` (`E2:1`) | `flags.csv` |
| `lo4` | `Pedestrian` | `0/0` | `0/2` | `2/3` (`E2:2,E3:1`) | `flags.csv` |
| `lo5` | `Car` | `8/29` (`E2:8`) | `17/36` (`E2:13,E6:8`) | `16/58` (`E2:15,E6:2`) | `flags.csv` |
| `lo5` | `Cyclist` | `3/4` (`E2:3`) | `9/24` (`E2:9`) | `6/21` (`E2:6`) | `flags.csv` |
| `lo5` | `Pedestrian` | `2/2` (`E2:2,E3:1`) | `3/6` (`E2:3,E3:1`) | `2/2` (`E2:2,E3:1`) | `flags.csv` (mẫu nhỏ `n=10`) |
| `lo6` | `Car` | `29/32` (`E2:29,E6:1`) | `32/51` (`E2:32,E6:3`) | `32/45` (`E2:30,E6:4`) | `flags.csv` + `L-Z` (`+0,518 m`) |
| `lo6` | `Cyclist` | `9/9` (`E2:9`) | `25/31` (`E2:25`) | `6/19` (`E2:6`) | `flags.csv` + `L-Z` (`+0,555 m`) |
| `lo6` | `Pedestrian` | `0/0` | `2/3` (`E2:2`) | `2/2` (`E2:2`) | `flags.csv` + `L-Z` (`+0,873 m`) |

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (`nhãn` / `model` / `cảm biến` / `quy trình`) | Bằng chứng |
| --- | --- | --- |
| `lo1` | `quy trình` | Toàn bộ `220` box (`Car`, `Cyclist`, `Pedestrian`) đều lệch chung `(+0,35; -0,35) m` so với LiDAR (dịch `(-0,35; +0,35)` tăng điểm từ `28.652 → 43.076`, `+50,3%`, hạ `E6` từ `18 → 5`) — dấu hiệu sai bước chuyển hệ tọa độ / extrinsic khi xuất pre-label. |
| `lo2` | `nhãn` | Lô sạch (`L-NONE`), không chứa `score` (`145/145` null), kích thước `Car` đạt chuẩn (`4,39 × 1,83 × 1,56 m`), `base = -1,75 m`, hướng đúng làn `86%–92%`; chỉ còn vài lỗi lẻ (`Bus` `9,36 m`, `E2` ở vỉa hè). |
| `lo3` | `model` | Chỉ riêng lớp `Cyclist` (`n = 38`) bị đảo ngược đầu–đuôi `180°` (`18/21 = 85,7%` ngược làn trong khi `Car` cùng lô đúng `70,7%` và kích thước/độ cao bình thường), xác nhận qua `cam06`/`cam08` ở `s03f45:p10`, `s04f59:p9`, `s05f24:p30`. |
| `lo4` | `model` | Chỉ riêng lớp `Car` (`n = 135`) bị co đồng đều ~`0,85×` giữ nguyên đáy (`med = 3,54 × 1,49 × 1,27 m`, `0,0%` đạt Bảng 4.3, `E3 = 35,6%`, đỉnh hộp thấp hơn điểm LiDAR `0,11 m`), trong khi `Cyclist` bình thường (`96,7%` đạt Bảng 4.3). |
| `lo5` | `model` | Lô sạch (`L-NONE`), giữ nguyên pre-label PointPillars gốc; còn lỗi lẻ tự nhiên của model như `E1` cá biệt (`s04f13:p17` xe van trắng ngược đầu), `E6` rỗng điểm ở `15–50 m` (`10/123` `Car`), và `Pedestrian` trên vỉa hè (`7/10` `E2`). |
| `lo6` | `cảm biến` | Toàn bộ `192` box trên mọi lớp đều nâng cao hệ thống `+0,45–0,55 m` (`Car base-g = +0,518 m`, `Cyclist +0,555 m`, `Pedestrian +0,873 m`; `E2 = 135/178`), đặc trưng của sai lệch chiều cao lắp LiDAR / mặt phẳng tham chiếu `z_ground` khi thu hoặc hiệu chuẩn dữ liệu. |

## 4. So với Day 24

Đối chiếu trực tiếp kết quả kiểm định 6 lô hôm nay với các điểm yếu nhóm VPTT đã ghi nhận ở Day 24 (`ket-qua/gold_report.md`, `ket-qua/script_report.md` và `ket-qua/decision.md` của Day 24):

1. **Suy giảm chất lượng ở dải `30–50 m` và lỗi `E2`/`E6` lặp lại từ Day 24:** Ở Day 24, `88/264` box (`33,3%`) nằm ở `30–50 m` với mật độ điểm thưa (dễ trôi tâm `E7` hoặc thiếu điểm), và trên pre-label gốc `r0_L1+L2` thì `E2` chiếm `28/139` cờ (`20,1%`) còn `E7` chiếm `29/139`. Ở Day 25, ngay cả hai lô sạch (`lo2`, `lo5`) vẫn tập trung phần lớn cờ ở `15–50 m` (`lo5` có `33/41` cờ `Car` ở `≥ 15 m`, gồm `10` cờ `E6` toàn bộ ở `15–50 m`), và `lo3 Car` có `23/64` cờ ở `30–50 m` so với chỉ `4/31` ở `< 15 m`.
2. **Thiên lệch tin tưởng pre-label khi giữ nguyên và bẫy người kiểm gây thêm lỗi trục Z:** Ở Day 24, nhóm ghi nhận **`122/264` box (`46,2%`)** được giữ nguyên qua cả 3 lượt mà không có dòng audit (làm lọt lỗi `E8` như `s01f18 #5009`), đồng thời `K1` từng gây lỗi nâng `+0,50 m` trục Z (`s02f10 #5024`). Sang Day 25, lỗi cá biệt `lo5 s04f13:p17` (`Car` bám đất `bg = 0,00 m` nhưng ngược đầu `E1` khi soi `cam05`) và sự kiện T1 ở `s02f10:p3` (`pp_score = 0,90` vẫn hụt kích thước & bay cao) chứng minh **điểm `pp_score` cao hoặc `0` cờ hình học không đồng nghĩa box đúng chuẩn** — nếu không chiếu lên ảnh camera rất dễ giữ nguyên lỗi `E1`/`E4`/`E8`.
3. **Điểm giống và khác giữa lỗi người gán (Day 24) và lỗi cả lô (Day 25):** Lỗi người gán ở Day 24 mang tính cục bộ theo ca khó (rặng cây che, vật cản ven đường gây lệch `E7` hoặc `E8`), trong khi Day 25 xuất hiện **lệch hệ thống toàn lô hoặc toàn class** do pipeline/model/calib (`L-XY`, `L-YAW`, `L-SIZE`, `L-Z`), đòi hỏi phát hiện bằng thống kê tổng hợp trước khi mở từng box.

## 5. Chưa xem

- **Các lớp ít mẫu (`n < 12`):** `Bus` (`lo2`, `n = 2`), `Truck` (`lo2`, `n = 8`), và `Pedestrian` (`lo1 n=9`, `lo3 n=7`, `lo4 n=5`, `lo5 n=10`, `lo6 n=5`) không đủ cỡ mẫu để kết luận quy tắc cả lô; nhóm mới soi xác nhận một số đại diện (`lo1 s05f39:p43`) chứ chưa kiểm toàn bộ `Pedestrian`/`Truck`/`Bus`.
- **Vùng ngoài `50 m` và lỗi bỏ sót (`E5`):** Script `batch_checks.py` và thước đo công sửa lọc `r ≤ 50 m` (có `1` box ở `lo1` và `31` box ở `lo2` ngoài `50 m` chưa đánh giá); đồng thời trong T4 nhóm chỉ soi theo box sẵn có nên chưa quét toàn diện `E5` (vật thật bị model bỏ sót như `2` xe `Bus` ở `s02f10` trong T1).
- **Thuộc tính bị che (`E8`) ngoài mẫu QC:** Các box không nằm trong `28` lượt soi T4 và `60` box mẫu QC T6 chưa được kiểm tra độ che khuất `occluded` trên camera.
