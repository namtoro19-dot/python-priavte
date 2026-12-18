# Buổi 07 · Phân tích số liệu bằng NumPy

**Cài trong môi trường của bài:** `python -m pip install numpy`. Làm cả ba bài trong `main.py`, tính trực tiếp bằng NumPy.

## Bài 1 · Tạo và đọc mảng điểm

Mỗi hàng là một học viên. Ba cột, theo thứ tự, là Python, Git và Toán.

```python
scores = [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]]
```

Đổi list trên sang mảng NumPy kiểu số thực. In `shape`, số chiều, số phần tử và cột Git lấy bằng chỉ số.

**Đối chiếu:** `shape=(4, 3)`, 2 chiều, 12 phần tử. Cột Git có chỉ số 1, chứa `[6, 9, 7, 8]`.

## Bài 2 · Tính trung bình và lọc điểm

Từ mảng ở bài 1, dùng `mean(axis=...)` để lấy trung bình từng học viên và từng môn, rồi dùng điều kiện trên mảng để lấy mọi điểm từ 8 trở lên. In ba kết quả, không cần làm tròn trong lúc tính.

| Đại lượng | Kết quả đối chiếu |
|---|---|
| Trung bình mỗi học viên | Xấp xỉ `[7.00, 7.33, 7.33, 8.00]` (4 số) |
| Trung bình mỗi môn | `[7.0, 7.5, 7.75]` (3 số) |
| Điểm từ 8 trở lên | `[8, 9, 8, 9, 9, 8]` theo thứ tự đọc từng hàng |

Ví dụ Git có trung bình `(6 + 9 + 7 + 8) / 4 = 7.5`. Chọn `axis` sao cho số kết quả khớp số hàng hoặc số cột tương ứng.

## Bài 3 · Đổi đơn vị nhiệt độ

Tạo mảng độ C từ `[25, 27, 26, 30, 28, 24, 29]`. Tính trung bình, thấp nhất, cao nhất và đổi cả mảng sang độ F theo công thức `F = C * 9/5 + 32`. Đổi đơn vị bằng phép toán trên cả mảng, không dùng vòng lặp.

**Đối chiếu:** trung bình 27°C, thấp nhất 24°C, cao nhất 30°C. Hai phần tử đầu của mảng mới là 77°F và 80.6°F; mảng vẫn có 7 phần tử.

**Nộp:** `buoi_07/main.py`. Khi chạy `python main.py`, ghi nhãn cho mỗi kết quả để biết nó thuộc bài nào.
