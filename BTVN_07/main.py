import numpy as np
def bai_1() -> np.ndarray:
    """Tạo mảng điểm kiểu số thực và in thông tin cơ bản."""
    print("BÀI 1")
    scores = [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]]
    
    # Chuyển sang mảng NumPy kiểu số thực (float)
    arr = np.array(scores, dtype=float)
    
    print("Mảng điểm:\n", arr)
    print("Shape:", arr.shape)
    print("Số chiều:", arr.ndim)
    print("Số phần tử:", arr.size)
    print("Cột Git (chỉ số 1):", arr[:, 1])
    
    return arr


def bai_2(arr: np.ndarray) -> None:
    """Tính trung bình theo học viên, theo môn và lọc điểm >= 8."""
    print("\n=== BÀI 2: TÍNH TRUNG BÌNH VÀ LỌC ĐIỂM ===")
    
    # axis=1: tính ngang theo từng hàng (mỗi học viên)
    student_means = arr.mean(axis=1)
    
    # axis=0: tính dọc theo từng cột (mỗi môn học)
    subject_means = arr.mean(axis=0)
    
    # Lọc các điểm từ 8 trở lên
    high_scores = arr[arr >= 8]
    
    print("Trung bình mỗi học viên:", student_means)
    print("Trung bình mỗi môn:", subject_means)
    print("Các điểm từ 8 trở lên:", high_scores)


def bai_3() -> None:
    """Thống kê nhiệt độ độ C và quy đổi sang độ F bằng vectorization."""
    print("\n=== BÀI 3: ĐỔI ĐƠN VỊ NHIỆT ĐỘ ===")
    celsius = np.array([25, 27, 26, 30, 28, 24, 29], dtype=float)
    
    mean_c = celsius.mean()
    min_c = celsius.min()
    max_c = celsius.max()
    
    # Phép toán trực tiếp trên cả mảng (không dùng vòng lặp)
    fahrenheit = celsius * 9 / 5 + 32
    
    print(f"Nhiệt độ trung bình: {mean_c}°C")
    print(f"Nhiệt độ thấp nhất: {min_c}°C")
    print(f"Nhiệt độ cao nhất: {max_c}°C")
    print("Mảng độ F:", fahrenheit)
    print("Số phần tử mảng độ F:", fahrenheit.size)


scores_arr = bai_1()
bai_2(scores_arr)
bai_3()