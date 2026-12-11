# Báo cáo cá nhân · Nguyễn Khánh Tùng (`2A202603144` · `P3`)

- **MSSV:** `2A202603144` *(mã số rút gọn khớp regex `[0-9]+` của `labkit`: `603144`)*
- **Nhóm:** VPTT · **Lớp:** K5 · L2
- **Vai trò theo [TEAM.md](../../TEAM.md):** Phụ trách hướng dẫn (`audit_plan.md`, mã lỗi, luật quyết định, `root_cause`), kiểm soát T1–T2, nhắc giờ/đổi vòng.
- **Lô phụ trách theo vòng:** Vòng 1: `lo5` · Vòng 2: `lo3, lo4` (`6` box) · Vòng 3: `lo1, lo2` (`4` box) · QC `lo1, lo2` (`18` box).

## 1. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s02f10`) | Mốc đối chiếu giảm `69,3%` công sửa (`4,3` vs `14,0`), `checks.py` bắt `3` box `E2/E7` | `p3` (`0,90`) vẫn sai `l=3,67 m` & `z=-0,71 m`; thiếu `2` `Bus` | Đưa bài học không tin `pp_score` đơn lẻ vào giả thuyết `audit_plan.md` |
| Lô của tôi ở vòng 1 (`lo5`) | `lo5` không mắc lỗi cả lô (`L-NONE`) | `Car (n=123)` và `Cyclist (n=49)` đều bình thường; `Pedestrian` chỉ có `n=10 < 12` | Giữ nguyên pre-label gốc, giao `P4` soi mẫu Vòng 2 |
| Lô của tôi ở vòng 2 (`lo3`, `lo4`) | Xác nhận `lo3` lỗi `L-YAW` (`Cyclist`) và `lo4` lỗi `L-SIZE` (`Car`) | Trên `cam06/08`, `3/3` `Cyclist` `lo3` (`s03f45:p10`, `s04f59:p9`, `s05f24:p30`) mũi tên `yaw` chỉ ngược đuôi; `3/3` `Car` `lo4` co `~0,85×` | Sửa `lo3` `--dyaw 3.14159` (`Cyclist`) và `lo4` `--scale 1.18 --keep-base` (`Car`) |
| Lô của tôi ở vòng 3 (`lo1`, `lo2`) | `lo1` sau dịch XY khớp chuẩn; `lo2` sạch ổn định | `lo1 s05f39:p29` (`853` điểm) & `s01f29:p13` (`438` điểm) ôm sát vật trên `cam01/07`; `lo2` `p8, p15` khớp `100%` | Rút và chấm `18` box QC cho `lo1` và `lo2` |
| Một cảnh báo của script mà tôi cho là nhầm | Ở `lo3`, quy tắc ban đầu chỉ xét `Cyclist vs Car ≤ 8 m` cho kết quả thấp (`41,2%`) | Vì chỉ có `17` cặp trong `8 m` và xe rẽ ở giao lộ gây nhiễu, dễ bỏ sót `lo3` | Cập nhật mục 5 `audit_plan.md` (15:35) thêm nhánh hướng làn (`85,7%`) |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo3 s01f33:p17` (`Cyclist`, `31,2 m`) trong mẫu QC | Sau xoay `π rad`, tưởng `Cyclist` đã đúng, nhưng soi `cam01` thấy box gán nhầm lên thân xe con trắng | Chấm lỗi lẻ `E4` (`chinh`) trong `qc.csv` thay vì `OK` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Ngay cả khi đã sửa đúng toàn bộ `4` lỗi hệ thống (`L-XY`, `L-YAW`, `L-SIZE`, `L-Z`), số cờ box còn lại vẫn là `394` (chủ yếu `E2` ở mép vỉa hè/dải cây và `E6` ở `30–50 m`). Điều đó nhắc rằng bước sửa cả lô chỉ gỡ bỏ sai lệch hệ thống chứ không thay thế được việc lọc box ma ở khâu hậu kiểm.

## 2. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào?** Lỗi một box chỉ ảnh hưởng cá biệt từng đối tượng (ví dụ `lo3 s01f33:p17` gán nhầm `Cyclist` lên xe con), còn **lỗi cả lô** là một phép biến dạng/sai lệch lặp hệ thống trên số đông box cùng lớp hoặc cả batch. Ví dụ **`L-SIZE`** ở `lo4`: cả `135` box `Car` có trung vị `(3,54 × 1,49 × 1,27 m)`, tỉ lệ lọt Bảng 4.3 là **`0,0%`** (so với `51–69%` ở 5 lô còn lại) và `E3 = 35,6%` — số đo trung vị và tỉ lệ Bảng 4.3 cho phép người khác kiểm chứng ngay trên `batch_report.json`.
2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?** Giữ phép sửa khi cả chỉ số định lượng toàn lô lẫn xác minh thị giác trên box mới đều tốt lên rõ rệt: ở `lo4`, sau `--scale-* 1.18 --keep-base` trên `Car`, trung vị kích thước tăng từ `(3,54; 1,49; 1,27)` lên **`(4,18; 1,75; 1,50) m`**, tỉ lệ đạt Bảng 4.3 nhảy từ **`0,0% → 65,2%`**, `E3` giảm **`35,6% → 0,7%`**, đáy giữ nguyên `-1,70 m`, và mở lại `s03f52:p4` (`203` điểm) ở Vòng 3 xác nhận box ôm vừa thân xe. Nếu tỉ lệ Bảng 4.3 giảm hoặc đáy lệch khỏi mặt đất thì phải hoàn tác.
3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?** Chọn **`Hold`** (giữ nguyên đến lúc nộp cuối), ghi số box thiếu và lý do vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (và nêu rõ trong `ket-qua/decision.md`).
