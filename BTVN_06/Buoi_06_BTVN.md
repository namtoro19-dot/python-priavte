# Buổi 06 · Bản vẽ hình học

**Bối cảnh:** Chương trình cần tính tổng diện tích của nhiều loại hình trong cùng bản vẽ. Làm trong `shapes.py`, dùng `abc` và `math` có sẵn trong Python.

## Bài 1 · Tạo lớp cha Shape

Tạo lớp `Shape` kế thừa `ABC` và khai báo `area()` là phương thức trừu tượng. Lớp cha nhận một kích thước dạng số trong hàm khởi tạo, lưu vào `_size`, và cung cấp property `size` chỉ đọc. Kích thước bằng 0 hoặc âm phải báo `ValueError`.

**Đối chiếu sau khi có lớp con:** `Square(3).size` trả 3; `Circle(0)` báo `ValueError`. `Shape(3)` không tạo được vì chưa có cách tính `area()` cụ thể.

## Bài 2 · Tạo hình vuông và hình tròn

Viết `Square(side)` và `Circle(radius)` kế thừa `Shape`. Mỗi lớp chuyển cạnh hoặc bán kính vào lớp cha bằng `super()` và ghi đè `area()`. Hình vuông dùng cạnh nhân cạnh; hình tròn dùng π nhân bình phương bán kính (`math.pi`).

| Lời gọi | Diện tích |
|---|---:|
| `Square(3).area()` | 9 |
| `Circle(2).area()` | Xấp xỉ 12.57 |
| `Square(-1)` | Báo `ValueError` |

Chỉ làm tròn lúc in; giữ số thực trong hàm tính.

## Bài 3 · Cộng diện tích nhiều loại hình

Viết `total_area(shapes)`: gọi `area()` trên mỗi đối tượng và cộng kết quả; không phân nhánh dựa trên tên lớp hay `isinstance`. Danh sách rỗng trả 0.

**Đối chiếu:** `total_area([Square(3), Circle(2)])` xấp xỉ 21.57; `total_area([])` bằng 0. Nếu muốn làm thêm, tự tạo một lớp hình mới và kiểm tra hàm vẫn dùng được mà không sửa.

**Nộp:** `buoi_06/shapes.py` có lời gọi thử. Thêm bốn dòng chú thích chỉ ra chỗ thể hiện đóng gói, kế thừa, đa hình và trừu tượng.
