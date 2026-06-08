danh_sach_cau_thu = []

def hien_thi(danh_sach):
    if len(danh_sach) == 0:
        print("Chưa có dữ liệu!!!")
        return
    else:
        print("----- Danh sách cầu thủ -----")
        print(f"{'Mã cầu thủ':<15} | {'Họ và tên cầu thủ':<20} | {'Số trận thi đấu':<15} | {'Số bàn thắng':<15} | {'Số đường kiến tạo':<18} | {'Điểm hiệu suất':<15} | {'Phân loại phong độ'}")
        
        for value in danh_sach:
            print(f"{value['ma']:<15} | {value['ten']:<20} | {value['so tran']:<15} | {value['ban thang']:<15} | {value['duong kien tao']:<18} | {value['diem']:<15} | {value['phong do']}")
            
def tinh_diem(so_tran, ban_thang, kien_tao):
    return (so_tran * 1) + (ban_thang * 3) + (kien_tao * 2)

def xep_loai(diem):
    if diem < 15:
        return "Cần thanh lý / Cho mượn"
    elif diem < 30:
        return "Dự bị chiến lược"
    elif diem < 50:
        return "Trụ cột đội bóng"
    else:
        return "Ngôi sao đẳng cấp"


def them(danh_sach):

    while True:
        ma = input("Nhập mã cầu thủ: ")

        if ma != "":
            trung = False

            for cau_thu in danh_sach:
                if cau_thu['ma'] == ma:
                    trung = True
                    break

            if trung:
                print("Mã cầu thủ đã tồn tại!!!")
            else:
                break
        else:
            print("Mời nhập lại!!!")

    while True:
        ten = input("Nhập tên cầu thủ: ")

        if ten != "":
            break
        else:
            print("Mời nhập lại!!!")

    while True:
        try:
            so_tran = int(input("Nhập số trận thi đấu: "))

            if 0 <= so_tran <= 50:
                break
            else:
                print("Số trận phải từ 0 đến 50!!!")

        except ValueError:
            print("Vui lòng nhập lại số trận!!!")

    while True:
        try:
            ban_thang = int(input("Nhập số bàn thắng: "))

            if ban_thang >= 0:
                break
            else:
                print("Số bàn thắng không được âm!!!")

        except ValueError:
            print("Vui lòng nhập lại số bàn thắng!!!")

    while True:
        try:
            kien_tao = int(input("Nhập số đường kiến tạo: "))

            if kien_tao >= 0:
                break
            else:
                print("Số kiến tạo không được âm!!!")

        except ValueError:
            print("Vui lòng nhập lại số kiến tạo!!!")

    diem = tinh_diem(so_tran, ban_thang, kien_tao)
    phong_do = xep_loai(diem)

    cau_thu_moi = {
        'ma': ma,
        'ten': ten,
        'so tran': so_tran,
        'ban thang': ban_thang,
        'duong kien tao': kien_tao,
        'diem': diem,
        'phong do': phong_do
    }

    danh_sach.append(cau_thu_moi)

    print("Thêm cầu thủ thành công!!!")
    
def danh_gia_phong_do(danh_sach):
    if len(danh_sach) == 0:
        print("Chưa có dữ liệu!!!")
        return

    for cau_thu in danh_sach:
        diem = tinh_diem(
            cau_thu['so tran'],
            cau_thu['ban thang'],
            cau_thu['duong kien tao']
        )

        cau_thu['diem'] = diem
        cau_thu['phong do'] = xep_loai(diem)

    print("Đánh giá phong độ thành công!!!")

while True:
    choice = input("""
     ----------------- Quản Lý Cầu Thủ ------------------
       1. Hiển thị danh sách cầu thủ
       2. Tiếp nhận cầu thủ mới
       3. Cập nhật thông tin và chỉ số
       4. Xóa cầu thủ
       5. Tìm kiếm cầu thủ
       6. Thống kê phân loại phong độ
       7. Thoát chương trình

       Mời bạn nhập lựa chọn (1-8): """)

    match choice:

        case "1":
            hien_thi(danh_sach_cau_thu)

        case "2":
            them(danh_sach_cau_thu)

        case "7":
            print("Thoát chương trình!!!")
            break

        case _:
            print("Lựa chọn không hợp lệ!!!")