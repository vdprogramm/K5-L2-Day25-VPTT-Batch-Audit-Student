# Pre-label có tiết kiệm công không · Nhóm VPTT

Frame Day 24 đã đo: `s02f10` (gói `L3` Day 24, không thuộc 6 lô Day 25) · bản CSV sau khi sửa: `local/t1_final.csv` (so với `local/t1_pre.csv` và bản khóa `local/day24_v1.csv`) · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s02f10`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
| --- | ---: | ---: | ---: | ---: | ---: |
| pre-label → bản bạn sửa (`local/t1_final.csv`) | 10 | 2 | 0 | 2 | 3,0 |
| pre-label → Day 24 v1 (`local/day24_v1.csv`) | 9 | 2 | 1 | 3 | 4,3 |
| bản bạn sửa → Day 24 v1 | 11 | 2 | 1 | 1 | 2,3 |

Vẽ mới toàn bộ tốn 1 × số box (`14` công cho `14` box ở `day24_v1.csv`). Sửa pre-label tiết kiệm được: **69,3%** công khi đối chiếu với bản khóa `day24_v1.csv` (`1 − 4,3/14 = 0,693`) và **78,6%** ở bước sửa vòng đầu `t1_final.csv` (`1 − 3,0/14 = 0,786`).

Một lỗi `checks.py` bắt được: `E2` (`R_DAY`) trên `s02f10:p3` (`z=-0,71`, đáy lơ lửng), `s02f10:p10` (`z=-0,56`, đáy lơ lửng), và `E2+E7` trên `s02f10:p12` (`Pedestrian` `z=-1,22`, lệch tâm & độ cao) · Một lỗi nó bỏ sót: **2 xe `Bus` thật bị model bỏ sót hoàn toàn (`E5`, `id 5050` ở `17,8 m` và `id 5051` ở `38,6 m`)** và sai lệch chiều dài nhẹ trên `p3` (`3,67 m` < 3,8 m Bảng 4.3 nhưng nằm trong ngưỡng ±15% của `rule_size`).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
| --- | --- | --- | ---: | --- |
| `s02f10` | `p1` | `Car` | 0,95 | Gần ego (`r = 11,0 m`), kích thước `4,23 × 1,86 × 1,42 m` nằm gọn trong Bảng 4.3, `0` cờ `checks.py`, giữ nguyên hoàn toàn tới bản khóa `day24_v1.csv` (`#5021`). |
| `s02f10` | `p5` | `Car` | 0,89 | Khoảng cách trung bình (`r = 21,2 m`), kích thước `4,39 × 1,90 × 1,49 m` sát xe điển hình, đáy `-1,57 m` khớp nền, giữ nguyên tới `day24_v1.csv` (`#5025`). |
| `s02f10` | `p8` | `Car` | 0,86 | Cận cảnh (`r = 11,3 m`), kích thước `4,46 × 1,82 × 1,48 m`, hướng `yaw = 1,36 rad` ôm cụm điểm LiDAR, giữ nguyên tới `day24_v1.csv` (`#5028`). |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
| --- | --- | --- | ---: | --- |
| `s02f10` | `p3` | `Car` | 0,90 | Dù `pp_score = 0,90` cao nhưng bị `checks.py` bắt `E2`: chiều dài `3,67 m` hụt dưới Bảng 4.3 và `z = -0,71 m` lơ lửng; bản `v1` phải kéo lên `4,20 m` và hạ `z = -1,06 m`. |
| `s02f10` | `p10` | `Car` | 0,76 | Ở `29,1 m`, kích thước co bất thường (`3,46 × 1,58 × 1,35 m`) và đáy bay cao (`z = -0,56 m`, bắt `E2`); bản `v1` phải sửa lại `4,55 × 1,85 × 1,50 m`, hạ `z = -1,14 m` và dịch tâm `0,35 m`. |
| `s02f10` | `p12` | `Pedestrian` | 0,60 | Độ tin cậy thấp nhất frame (`0,60`), ở `24,7 m`, bị `checks.py` bắt cả `E2` và `E7`; bản `v1` phải nâng `z` từ `-1,22 m` lên `-0,59 m` và dịch tâm `0,28 m`. |

Tôi tin model ở **class `Car` trong dải `< 25 m` khi `pp_score ≥ 0,85` và kích thước nằm trong Bảng 4.3** vì `9/12` box `Car` ở `s02f10` (`p1, p2, p4, p5, p6, p7, p8, p9, p11`) được giữ nguyên tọa độ từ pre-label tới bản khóa `v1`; ngược lại cần kiểm kỹ `Car` ngắn bất thường (`p3, p10`), `Pedestrian` (`p12`) và quét `E5` cho `Bus` (`2` xe bị bỏ sót vì lọc cấu hình Day 14).
