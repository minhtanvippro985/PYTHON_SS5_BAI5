while True:
    print("\n--- QUẢN LÝ HỌC VIÊN ---")
    print("1. Nhập dữ liệu")
    print("2. Hướng dẫn")
    print("3. Thoát")
    
    choice = input("Chọn chức năng: ")

    if choice == "1":
        # Nhập chi nhánh
        branch_count_str = input("Nhập số lượng chi nhánh: ")
        if branch_count_str.isdigit() and int(branch_count_str) > 0:
            branch_count = int(branch_count_str)
            
            max_students = -1
            best_branch = 0
            
            for i in range(1, branch_count + 1):
                print(f"\nChi nhánh {i}:")
                class_count_str = input("Nhập số lớp: ")
                
                # Validate số lớp
                if class_count_str.isdigit() and int(class_count_str) > 0:
                    class_count = int(class_count_str)
                    current_branch_total = 0
                    
                    for j in range(1, class_count + 1):
                        student_str = input(f"Nhập số học viên lớp {j}: ")
                        # Validate số học viên (phải là số và >= 0)
                        if student_str.isdigit():
                            students = int(student_str)
                            current_branch_total += students
                        else:
                            print("Số học viên không hợp lệ! (Bỏ qua lớp này)")
                    
                    print(f"Tổng chi nhánh {i}: {current_branch_total}")
                    
                    if current_branch_total > max_students:
                        max_students = current_branch_total
                        best_branch = i
                else:
                    print("Số lớp không hợp lệ!")
            
            print(f"\nChi nhánh có tổng cao nhất: {best_branch} với {max_students} học viên.")
        else:
            print("Số chi nhánh không hợp lệ!")

    elif choice == "2":
        print("Hướng dẫn: Nhập các con số dương để thống kê.")
    elif choice == "3":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ!")