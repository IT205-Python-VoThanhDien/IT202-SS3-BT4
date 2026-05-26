print("=== HỆ THỐNG KHAI BÁO NHÂN SỰ TECHCORP ===")
print("Bộ phận Tuyển dụng (HR) - Cấp phát thiết bị IT\n")

while True:
    try:
        new_employees = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
        
        if new_employees == 0:
            print("[!] LỖI: Số lượng không thể bằng 0. Nếu không có nhân sự mới, vui lòng không dùng phần mềm.")
            print("-> Yêu cầu nhập lại!\n")
            
        elif new_employees < 0:
            print(f"[!] LỖI: Không thể tạo ra {new_employees} cái laptop. Dữ liệu âm vô lý.")
            print("-> Yêu cầu nhập lại!\n")
            
        else:
            print("\n" + "="*45)
            print(f"GHI NHẬN THÀNH CÔNG: {new_employees} nhân sự mới.")
            print("Dữ liệu đã được gửi sang phòng IT để chuẩn bị thiết bị.")
            print("="*45)
            break 

    except ValueError:
        print("[!] LỖI: Bạn phải nhập một con số nguyên (VD: 1, 5, 10). Không nhập chữ cái.")
        print("-> Yêu cầu nhập lại!\n")

print("\n=== HOÀN TẤT CHƯƠNG TRÌNH ===")