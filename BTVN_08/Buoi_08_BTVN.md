# Buổi 08 · Phân tích bảng điểm sinh viên

**Bối cảnh:** CLB cần tổng hợp điểm và vẽ biểu đồ kết quả học tập. Làm trong `lesson8.py`, dùng Pandas, NumPy và Matplotlib. File CSV `sinhvien` đặt cùng thư mục với `lesson8.py`, đọc bằng đường dẫn `./sinhvien`.

## Bài 1 · Đọc và kiểm tra dữ liệu

Đọc dữ liệu vào DataFrame `df`. Hiển thị 5 dòng đầu, số dòng và số cột. Đếm số sinh viên theo `class`, sau đó đếm số điểm thiếu của từng môn `giải tích`, `triết`, `dstt`.

**Đối chiếu:** Bảng có 15 dòng, 7 cột. Lớp `AI01` có 6 sinh viên, `AI02` có 5, `AI03` có 4. Môn Giải tích và Triết mỗi môn thiếu 2 điểm, DSTT thiếu 1 điểm.

## Bài 2 · Tính điểm trung bình và lọc sinh viên

Tạo cột `average` bằng trung bình cộng của 3 môn. Sinh viên thiếu bất kỳ môn nào thì giữ `average` là thiếu, không tự điền bằng 0. Lọc các bạn đủ điểm, sắp xếp `average` giảm dần và hiển thị 3 bạn cao nhất với các cột `name`, `class`, `average`.

| Sinh viên | Lớp | Điểm trung bình |
|---|---|---:|
| Bui Thi H | AI01 | Xấp xỉ 9.17 |
| Le Van C | AI02 | 9.00 |
| Truong Thi O | AI01 | Xấp xỉ 8.83 |

Chỉ làm tròn lúc hiển thị. **Đối chiếu thêm:** Có 10 sinh viên đủ điểm và 5 sinh viên chưa tính được `average`.

## Bài 3 · Xử lý thiếu trên bản sao

Tạo `df_filled` là bản sao của `df`. Điền điểm thiếu bằng trung vị của từng môn, sau đó tính lại `average` trên bản sao. Giữ nguyên bảng `df` để đối chiếu.

**Đối chiếu:** Trung vị để điền của cả ba môn đều là 7.5. Sau khi điền và tính lại, `df_filled` có đủ điểm trung bình cho cả 15 sinh viên; `df` vẫn còn 5 giá trị `average` thiếu.

## Bài 4 · Tổng hợp và vẽ biểu đồ

Dùng bảng **`df` gốc**, tính điểm `dstt` trung bình theo lớp bằng `groupby()`. Trung bình chỉ tính các điểm đã có.

| Lớp | Số điểm DSTT đã có | Điểm DSTT trung bình |
|---|---:|---:|
| AI01 | 6 | 8.25 |
| AI02 | 4 | 7.25 |
| AI03 | 4 | 7.25 |

Vẽ biểu đồ cột từ kết quả trên và histogram điểm `dstt` trên cùng một hình gồm 1 hàng, 2 vùng vẽ. Histogram dùng `bins=[0, 2, 4, 6, 8, 10]`, bỏ các điểm thiếu trước khi vẽ. Mỗi biểu đồ có tiêu đề và nhãn trục; biểu đồ cột đặt trục điểm từ 0 đến 10. Lưu hình thành `bao_cao_diem.png` trước khi gọi `show()`.

## Bài 5 · Biểu đồ đường: so sánh giờ tự học

Cho số giờ tự học của An và Binh trong 5 tuần:

| Tuần | An | Binh |
|---|---:|---:|
| 1 | 3 | 2 |
| 2 | 5 | 3 |
| 3 | 4 | 5 |
| 4 | 6 | 5 |
| 5 | 8 | 6 |

Vẽ hai đường trên cùng một hình. Dùng màu và marker khác nhau, đặt `label` cho từng bạn, hiện `legend()` và lưới. Trục ngang chỉ hiển thị các tuần từ 1 đến 5. Lưu hình thành `gio_tu_hoc.png`.

**Đối chiếu:** Tuần 3, Binh học nhiều hơn An 1 giờ. Tuần 5, An học nhiều hơn Binh 2 giờ. Viết một câu nhận xét về sự thay đổi của mỗi bạn.

## Bài 6 · Scatter: điểm hai môn theo lớp

Dùng `df` gốc, lấy các sinh viên đủ điểm `giải tích` và `dstt`. Vẽ scatter với Giải tích trên trục ngang và DSTT trên trục dọc. Mỗi lớp dùng một màu, thêm chú thích để phân biệt `AI01`, `AI02`, `AI03`. Đặt cả hai trục từ 0 đến 10 và lưu thành `diem_hai_mon.png`.

**Đối chiếu:** Có 12 sinh viên đủ hai điểm để vẽ. Không bỏ những bạn chỉ thiếu điểm `triết`. Viết một câu nhận xét về các chấm trên hình.

**Làm thêm:** Tạo một hình gồm 2 hàng, 2 vùng vẽ mỗi hàng: cột điểm DSTT theo lớp, histogram DSTT, biểu đồ đường ở bài 5 và scatter ở bài 6. Căn bố cục để tiêu đề và nhãn không chồng nhau, lưu thành `tong_quan_diem.png`.

**Nộp:** `lesson8.py` chạy được bằng `python lesson8.py`, `sinhvien_ketqua.csv` lưu bảng `df_filled` không kèm index, cùng các ảnh `bao_cao_diem.png`, `gio_tu_hoc.png`, `diem_hai_mon.png`. Thêm hai câu nhận xét: lớp nào có điểm DSTT trung bình cao nhất, và việc điền điểm thiếu có làm thay đổi điểm trung bình của từng sinh viên không.
