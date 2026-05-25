raw_input = "   nGuyen vaN aN  ;  2004   "

while True: 
    print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1" :
        print("Chuỗi dữ liệu gốc hiện tại:")
        print(raw_input)
    elif choice == "2" :
        full_name, birth_year = raw_input.split(";")
        full_name = full_name.strip().title()
        birth_year = birth_year.strip()
        age = 2026 - int(birth_year)
        print("[KẾT QUẢ CHUẨN HOÁ DỮ LIỆU]")
        print("Họ và tên:",full_name)
        print("Tuổi hiện tại:",age)
    elif choice == "3" :
        full_name, birth_year = raw_input.split(";")

        full_name = full_name.strip().title()
        birth_year = birth_year.strip()

        name_parts = full_name.split()

        last_name = name_parts[0]
        middle_name = name_parts[1]
        first_name = name_parts[2]

        email = (
            last_name[0] + middle_name[0]+ first_name
            ).lower() + "@company.com"

        member_id = first_name.upper() + birth_year[-2:]

        print("\n==============================")
        print("THẺ THÀNH VIÊN MỚI")
        print("==============================")
        print(f"Họ tên:{full_name}")
        print(f"Mã ID:{member_id}")
        print(f"Email:{email}")
        print("==============================")
    elif choice == "4" :
        print("Chương trình đã dừng")
        break
    else :
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")