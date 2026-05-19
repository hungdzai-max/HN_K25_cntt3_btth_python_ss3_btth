import sys

while True:
    try: 
        number_staff = int(input("Nhập số lượng nhân viên: "))
        if number_staff <= 0: 
            print("Số lượng nhân viên phải lớn hơn 0!")
            continue 
    except ValueError:
        print("Vui lòng nhập đúng kiểu dữ liệu!")
        continue

    current_staff = 1
    while current_staff <= number_staff:
        print(f"\nNhân viên {current_staff}")
        name_staff = input("Tên nhân viên: ")
        
        while True:
            try:
                days_worked = int(input("Số ngày đi làm: "))
                if days_worked >= 0:
                    break
                print("[!] LỖI: Số ngày đi làm không thể âm. Vui lòng nhập lại!")
            except ValueError:
                print("[LỖI] Vui lòng nhập một số nguyên hợp lệ.")

        print("Thông tin nhân viên:")
        print(f"Tên: {name_staff}")
        print(f"Số ngày đi làm: {days_worked}")

        if days_worked < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")
            
        current_staff += 1

    print("") 
    is_active = True
    while is_active:
        user_input = input("Tiếp tục chương trình? (y/n): ").strip().lower()
        if user_input == "y":
            is_confirm = True
            break
        elif user_input == "n":
            is_confirm = False
            break
        else:
            print("Vui lòng nhập y hoặc n")
    if is_confirm:
        print("") 
        continue
    else:
        print("Chương trình kết thúc")
        break