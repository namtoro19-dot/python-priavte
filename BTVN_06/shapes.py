from abc import ABC, abstractmethod
import math

# 1. TRỪU TƯỢNG (Abstraction)
class Shape(ABC):
    def __init__(self, size: float) -> None:
        if size <= 0:
            raise ValueError("kích thước phải lớn hơn 0")
        # 2. ĐÓNG GÓI (Encapsulation)
        self._size = size

    @property
    def size(self) -> float:
        return self._size

    @abstractmethod
    def area(self) -> float:
        pass

# 3. KẾ THỪA (Inheritance)
class Square(Shape):
    def __init__(self, side: float) -> None:
        super().__init__(side)

    def area(self) -> float:
        return self.size ** 2


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        super().__init__(radius)

    def area(self) -> float:
        return math.pi * (self.size ** 2)

# 4. ĐA HÌNH (Polymorphism)
'''def total_area(shapes: list[Shape]) -> float:
    total = 0.0
    for shape in shapes:
        total += shape.area()
    return total'''
def total_area(shapes: list[Shape]) -> float:
    return sum(shape.area() for shape in shapes)


sq = Square(3)
ci = Circle(2)

print("Cạnh hình vuông:", sq.size)               
print("Diện tích hình vuông:", sq.area())          
print(f"Diện tích hình tròn: {ci.area():.2f}")      
print(f"Tổng diện tích: {total_area([sq, ci]):.2f}") 
print("Tổng diện tích rỗng:", total_area([]))       

'''  
for invalid_call in [lambda: Circle(0), lambda: Square(-1)]:
    try:
        invalid_call()
    except ValueError as e:
        print("Bắt lỗi thành công:", e)

    try:
        s = Shape(3)
    except TypeError as e:
        print("Không thể tạo Shape trực tiếp:", e)'''