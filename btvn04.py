print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

# Gán giá trị ban đầu
employee_count = 0

# Lặp lại khi số nhập vào chưa hợp lệ
while employee_count <= 0:

    # Nhập số lượng nhân sự mới
    employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    # Kiểm tra dữ liệu
    if employee_count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập số lớn hơn 0.")

# Nếu nhập đúng
print("[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho", employee_count, "nhân sự mới!")

print("--- CHƯƠNG TRÌNH KẾT THÚC ---")