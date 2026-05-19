print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for i in range(1, 4):
    print("--- Đang xử lý nhân viên số", i, "---")
    
    ngaycong = int(input("Nhập số ngày công trong tháng: "))
    
    if ngaycong == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("---------------------------")
        continue
    
    tienThuong = ngaycong * 280000
    
    print("-> Đã gửi Email: Chúc mừng nhận được", tienThuong, "VND tiền thưởng!")
    print("---------------------------")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")