# input: các lựa chon menu, dữ liệu đơn hàng, vị trí đơn hàng
# output: danh sách đơn hàng đã định dạng, thông báo lỗi hoặc thành công


order_list = []
    
while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
        print("1. Hiển thị danh sách đơn hàng")
        print("2. Cập nhật danh sách đơn hàng")
        print("3. Thống kê đơn hàng theo trạng thái")
        print("4. Thoát chương trình")
        
        choice = input("Nhập lựa chọn của bạn: ")
        
        if choice == '1':
            if not order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list, 1):
                    print(f"{i}. {order}")
                    
        elif choice == '2':
            print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            sub_choice = input("Nhập lựa chọn: ")
            
            if sub_choice == '1':
                ma = input("Nhập mã đơn hàng: ").strip().upper()
                trang_thai = input("Nhập trạng thái: ").strip().upper()
                order_list.append(f"{ma} - {trang_thai}")
                print("Thêm thành công!")
                
            elif sub_choice in ['2', '3']:
                pos_str = input(f"Nhập vị trí cần {'sửa' if sub_choice == '2' else 'xóa'}: ")
                if not pos_str.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue
                
                pos = int(pos_str) - 1
                if 0 <= pos < len(order_list):
                    if sub_choice == '2':
                        ma = input("Nhập mã mới: ").strip().upper()
                        tt = input("Nhập trạng thái mới: ").strip().upper()
                        order_list[pos] = f"{ma} - {tt}"
                        print("Cập nhật thành công!")
                    else:
                        removed = order_list.pop(pos)
                        print(f"Đã xóa: {removed}")
                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    
        elif choice == '3':
            stats = {"PENDING": 0, "DELIVERING": 0, "COMPLETED": 0, "CANCELLED": 0}
            for order in order_list:
                parts = order.split(" - ")
                if len(parts) == 2:
                    tt = parts[1]
                    if tt in stats:
                        stats[tt] += 1
            
            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            for k, v in stats.items():
                print(f"{k}: {v}")
            print(f"Tổng số đơn hàng: {len(order_list)}")
            
        elif choice == '4':
            print("Thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
