'''
So sánh hai giải pháp xử lý dữ liệu khi nhập (Ép kiểu trực tiếp vs Nhập chuỗi rồi ép kiểu sau)

1. Về số lượng biến cần dùng:
- Giải pháp 1 (Ép kiểu trực tiếp khi nhập): Cần ít biến hơn vì hệ thống thực hiện nhập dữ liệu và tiến hành ép kiểu ngay lập tức.
- Giải pháp 2 (Nhập chuỗi rồi ép kiểu sau): Cần nhiều biến hơn do phải tốn thêm biến để lưu trữ chuỗi ban đầu trước khi thực hiện ép kiểu.

2. Về độ ngắn gọn của code:
- Giải pháp 1 (Ép kiểu trực tiếp khi nhập): Code ngắn gọn, súc tích hơn.
- Giải pháp 2 (Nhập chuỗi rồi ép kiểu sau): Code dài hơn vì phải tốn thêm các bước chuyển đổi trung gian.

3. Về khả năng dễ debug (dò lỗi):
- Giải pháp 1 (Ép kiểu trực tiếp khi nhập): Khó dò lỗi hơn nếu người dùng nhập sai, vì lỗi (exception) sẽ xảy ra ngay lập tức tại thời điểm nhập dữ liệu.
- Giải pháp 2 (Nhập chuỗi rồi ép kiểu sau): Dễ debug hơn vì lập trình viên có thể kiểm tra tính hợp lệ của chuỗi dữ liệu đầu vào trước khi tiến hành ép kiểu.

Input/Output
    Đầu vào:
        - mã bệnh nhân (str)
        - nhiệt độ cơ thể (float)
        - nhịp tim (int)
    Đầu ra:
        - hiển thị thông tin bệnh nhân
        - xác nhận kiểu dữ liệu chuẩn hóa

Giải pháp
cách 1: ép kiểu trực tiếp khi nhập
cách 2: nhập chuỗi rồi ép kiểu sau 

-> lựa chọn tốt nhất: cách 1 - ép kiểu trực tiếp khi nhập
Lý do: tốc độ nhập liệu nhanh, giảm thiểu sai sót, không cần thêm biến trung gian.

'''


print("--- HỆ THỐNG TIẾP NHẬN & CHUẨN HÓA SINH HIỆU ---")

# Nhập dữ liệu
patient_code = input("Nhập mã bệnh nhân (VD: BN1234): ")
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))


print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {patient_code}")
print(f"Nhiệt độ cơ thể: {temperature} độ C")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("----------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")