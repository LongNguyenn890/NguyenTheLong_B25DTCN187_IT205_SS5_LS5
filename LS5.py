while True:
    print('===== MENU =====')
    print('1. Nhap du lieu va xem bao cao thong ke')
    print('2. Xem huong dan su dung')
    print('3. Thoat')
    print()

    choice = int(input('Nhap lua chon cua ban: '))

    match choice:
        
        case 1:
            
            branch_count = int(input("Nhap so luong chi nhanh: "))
            
            max_student = 0
            best_branch = ''

            for branch in range(branch_count):

                print(f'=== Chi nhanh {branch + 1} ===')

                while True:
                    class_count = int(input(f'Nhap so luong lop hoc cua chi nhanh {branch + 1}: '))

                    if class_count < 0:
                        print('So hoc vien khong duoc nho hon 0. Vui long nhap lai !')
                    else:
                        break

                total_student = 0
                has_low_student = False
                low_class = ''

                for classroom in range(class_count):
                    student_count = int(input(f'Nhap so hoc sinh cua lop {classroom + 1}: '))
                    total_student += student_count
                
                    if student_count < 10:
                        low_class += f'{classroom + 1} '
                        has_low_student = True

                print()

                print(f'Tong so hoc vien cua chi nhanh {branch + 1}: ', total_student)
                if has_low_student:
                    print('Cac lop co si so duoi 10 hoc vien: ', low_class)
                else:
                    print('Khong co lop nao duoi 10 hoc vien')

                if total_student > max_student:
                    max_student = total_student
                    best_branch = f'{branch + 1}'
                print()

            print(f'Chi nhanh co tong so hoc vien cao nhat: {best_branch}')

        case 2: 
            print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
            print("- Nhập số lượng chi nhánh")
            print("- Nhập số lớp học của từng chi nhánh")
            print("- Nhập số học viên của từng lớp")
            print("- Hệ thống sẽ thống kê tổng học viên")
            print("- Các lớp dưới 10 học viên sẽ được hiển thị")
            print("- Không được nhập số âm")

        case 3:
            print('Ban da thoat khoi chuong trinh.')
            break
        case _:
            print('Loi. Vui long nhap lai !')