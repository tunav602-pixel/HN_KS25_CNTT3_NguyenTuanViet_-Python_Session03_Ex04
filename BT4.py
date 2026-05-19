# 1. Định dạng đầu vào (Input): Chuỗi ký tự từ bàn phím -> Ép kiểu sang Số nguyên (int).
# 2. Đầu ra mong muốn (Output): Chỉ chấp nhận Số nguyên > 0 -> Xuất thông báo thành công.
# 3. Bẫy dữ liệu (Edge Cases) & Hướng xử lý bắt nhập lại:
#    - Nhập ký tự/chữ (ValueError) -> Thông báo sai định dạng -> Tiếp tục lặp.
#    - Nhập số <= 0 (Bẫy số 0 & số âm) -> Thông báo lỗi nghiệp vụ -> Tiếp tục lặp.

is_staff = True
while is_staff :
    try:
        number_staff = int(input("Nhập số lượng nhân sự mới tháng này: "))
        if number_staff <= 0:
            print("Nhân sự không được để trống!")
            continue

        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {number_staff} nhân sự mới!")
        print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
        break
    except ValueError:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một số lớn hơn 0.")


