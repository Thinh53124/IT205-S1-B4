"""
- Phân tích và Đề xuất giải pháp

- Input:
+ Mã bệnh nhân -> str
+ Nhiệt độ cơ thể -> str
+ Nhịp tim -> str

- Output mong muốn:
+ Nhiệt độ cơ thể phải có kiểu float
+ Nhịp tim phải có kiểu int
+ Hiển thị đúng:
    <class 'float'>
    <class 'int'>

- Giải pháp 1:
+ Ép kiểu trực tiếp khi nhập dữ liệu

- Giải pháp 2:
+ Nhập dữ liệu dưới dạng str trước
+ Sau đó mới ép kiểu

- Bảng so sánh:

+ Giải pháp 1:
    - Ít biến hơn
    - Code ngắn gọn
    - Khó kiểm tra dữ liệu gốc khi debug

+ Giải pháp 2:
    - Nhiều biến hơn
    - Code dài hơn
    - Dễ debug và kiểm tra dữ liệu nhập ban đầu

=> Chốt giải pháp 2 vì môi trường bệnh viện cần dễ kiểm tra và dò lỗi dữ liệu đầu vào để tránh sai sót y khoa
"""

print(" --- HỆ THỐNG TIẾP NHẬN SINH HIỆU --- ")

patient_id = input("Nhập mã bệnh nhân: ")

temperature = input("Nhập nhiệt độ cơ thể: ")
temperature = float(temperature)

heart_rate = input("Nhập nhịp tim: ")
heart_rate = int(heart_rate)

print("\n --- KẾT QUẢ CHUẨN HÓA DỮ LIỆU --- ")

print("Mã bệnh nhân:", patient_id)

print("Nhiệt độ cơ thể:", temperature, "độ C")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))

print("Nhịp tim:", heart_rate, "nhịp/phút")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))

print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")