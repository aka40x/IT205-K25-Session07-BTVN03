# INPUT
# raw_data: chuỗi chứa thông tin nhiều nhân viên
# choice: lựa chọn menu từ người dùng (1-4)
# search_id: mã nhân viên cần tìm

# OUTPUT
# Chức năng 1: hiển thị chuỗi dữ liệu gốc
# Chức năng 2: hiển thị bảng dữ liệu đã chuẩn hóa
# Chức năng 3: hiển thị thông tin nhân viên tìm được hoặc thông báo không tìm thấy
# Chức năng 4: thông báo thoát chương trình
# Thông báo lỗi nếu người dùng nhập sai menu

""" Bắt đầu chương trình

Hiển thị menu

Người dùng nhập lựa chọn

Nếu chọn 1:
    Hiển thị chuỗi dữ liệu gốc

Nếu chọn 2:
    Tách dữ liệu thành từng nhân viên
    Chuẩn hóa ID, họ tên, phòng ban
    Xử lý số điện thoại
    In báo cáo dạng bảng

Nếu chọn 3:
    Nhập mã nhân viên cần tìm
    Chuẩn hóa mã tìm kiếm
    Duyệt danh sách nhân viên
    Nếu tìm thấy:
        Hiển thị thông tin nhân viên
    Nếu không tìm thấy:
        Thông báo không tìm thấy nhân viên

Nếu chọn 4:
    Hiển thị thông báo thoát
    Kết thúc chương trình

Nếu nhập giá trị khác 1-4:
    Hiển thị thông báo lỗi
    Quay lại menu

Lặp lại cho đến khi người dùng chọn 4 """

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    try:
        choose = int(input(
        "===== HỆ THỐNG QUẢN LÝ NHÂN SỰ ===== \n"
        "1. Hiển thị chuỗi gốc dữ liệu gốc \n"
        "2. Chuẩn hóa dữ liệu và in báo cáo \n"
        "3. Tìm kiếm nhân viên theo mã ID \n"
        "4. Thoát chương trình \n"
        "Lựa chọn của bạn: "
        ))
    except:
        print("Dữ liệu nhập vào không hợp lệ !")
        continue 
    
    match choose:
        case 1:
            print()
            print("====== ĐẦU VÀO RAW_INPUT ======")
            print(raw_data)
            print()        
        case 2:
            bind = "*"*6
            line = ""
            seprerate = raw_data.split(" | ")
            for i in seprerate:
                seprerate_con = i.split(";")
                employee_id = seprerate_con[0].upper().strip()
                employee_name = seprerate_con[1].title().strip()
                employ_phone = seprerate_con[2].strip().replace("-", "")
                if (employ_phone.isdigit()):
                    bind_phone = bind + employ_phone[-3:]
                else:
                    bind_phone = "Invalid Format"
                employee_dept = seprerate_con[3].upper().strip()
                
                print()
                print(
                    f"Mã: {employee_id} \n"
                    f"Họ và tên: {employee_name} \n"
                    f"Số điện thoại: {bind_phone} \n"
                    f"Văn phòng: {employee_dept} \n"
                )
                print()
        case 3:
            id_employ_input = input("Vui lòng nhập mã nhân viên cần tìm: ").strip().upper()
            seprerate = raw_data.split(" | ")
            
            print("=== NHÓM NGƯỜI BẠN ĐÃ NHẬP ==== \n")
            for i in seprerate:
                seprerate_con = i.split(";")
                if(id_employ_input in seprerate_con[0].strip().upper()):
                    print(
                        f"Mã ID: {seprerate_con[0].strip().upper()} \n"
                        f"Họ và tên: {seprerate_con[1].strip().title()} \n"
                        f"Số điện thoại: {seprerate_con[2].strip().replace("-", "")} \n"
                        f"Văn phòng: {seprerate_con[3].strip().upper()} \n"
                    )
            
        case 4:
            print("Cam on vi da den :>")
            break
        case _:
            print("Bạn không được chọn ngoài từ 1 -> 4")