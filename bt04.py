# Khởi tạo danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

# Vòng lặp menu chính
while True:
    print("+=================================================+")
    print("|     HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS      |")
    print("+=================================================+")
    print("|  1. Hiển thị danh sách đơn hàng                 |")
    print("|  2. Cập nhật danh sách đơn hàng                 |")
    print("|  3. Thống kê đơn hàng theo trạng thái           |")
    print("|  4. Thoát chương trình                          |")
    print("+=================================================+")
    
    main_choice = input("> Nhập lựa chọn của bạn (1-4): ").strip()

    match main_choice:
        
        # Chức năng 1: Hiển thị danh sách đơn hàng
        case "1":
            print()
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i in range(len(order_list)):
                    print(f"{i + 1}. {order_list[i]}")
            print()

        # Chức năng 2: Menu con quản lý cập nhật danh sách
        case "2":
            while True:
                print()
                print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")
                print("---------------------------------------")
                
                sub_choice = input("> Chọn chức năng cập nhật (1-4): ").strip()
                
                match sub_choice:
                    
                    # 2.1 Thêm đơn hàng
                    case "1":
                        print()
                        raw_code = input("- Nhập mã đơn hàng: ")
                        raw_status = input("- Nhập trạng thái đơn hàng: ")
                        
                        # Bẫy 1: Chuẩn hóa khoảng trắng và viết hoa
                        clean_code = raw_code.strip().upper()
                        clean_status = raw_status.strip().upper()
                        
                        new_order = f"{clean_code} - {clean_status}"
                        order_list.append(new_order)
                        print(f"Đã thêm đơn hàng: {new_order}")
                    
                    # 2.2 Sửa đơn hàng theo vị trí
                    case "2":
                        print()
                        pos_str = input("- Nhập vị trí cần sửa: ").strip()
                        
                        # Bẫy 3: Người dùng nhập chữ thay vì số
                        if not pos_str.isdigit():
                            print("Vị trí không hợp lệ!")
                        else:
                            pos = int(pos_str)
                            # Bẫy 2: Vị trí ngoài phạm vi danh sách
                            if pos < 1 or pos > len(order_list):
                                print("Không tồn tại đơn hàng ở vị trí này!")
                            else:
                                raw_code = input("- Nhập mã đơn hàng mới: ")
                                raw_status = input("- Nhập trạng thái mới: ")
                                
                                clean_code = raw_code.strip().upper()
                                clean_status = raw_status.strip().upper()
                                updated_order = f"{clean_code} - {clean_status}"
                                
                                # Cập nhật qua index (phải trừ 1 vì Python đếm từ 0)
                                order_list[pos - 1] = updated_order
                                print(f"Đã cập nhật thành công thành: {updated_order}")

                    # 2.3 Xóa đơn hàng theo vị trí
                    case "3":
                        print()
                        pos_str = input("- Nhập vị trí cần xóa: ").strip()
                        
                        if not pos_str.isdigit():
                            print("Vị trí không hợp lệ!")
                        else:
                            pos = int(pos_str)
                            if pos < 1 or pos > len(order_list):
                                print("Không tồn tại đơn hàng ở vị trí này!")
                            else:
                                # Dùng pop() để lấy ra và xóa phần tử
                                deleted_order = order_list.pop(pos - 1)
                                print(f"Đã xóa đơn hàng: {deleted_order}")
                    
                    # 2.4 Thoát menu con, quay về menu chính
                    case "4":
                        print()
                        break
                        
                    # Bẫy 4: Bắt lỗi nhập sai menu con
                    case _:
                        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
            print()

        # Chức năng 3: Thống kê đơn hàng theo trạng thái
        case "3":
            print()
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0
            
            # Duyệt danh sách để đếm. Nếu list rỗng (Bẫy 5), vòng lặp sẽ bị bỏ qua và các biến đếm vẫn là 0
            for order in order_list:
                # Tách chuỗi dựa trên ký tự " - " để lấy trạng thái ở index 1
                parts = order.split(" - ")
                if len(parts) == 2:
                    status = parts[1]
                    if status == "PENDING":
                        pending_count += 1
                    elif status == "DELIVERING":
                        delivering_count += 1
                    elif status == "COMPLETED":
                        completed_count += 1
                    elif status == "CANCELLED":
                        cancelled_count += 1
                        
            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {pending_count}")
            print(f"DELIVERING: {delivering_count}")
            print(f"COMPLETED: {completed_count}")
            print(f"CANCELLED: {cancelled_count}")
            print(f"Tổng số đơn hàng: {len(order_list)}")
            print()

        # Chức năng 4: Thoát chương trình
        case "4":
            print()
            print("Thoát chương trình")
            print()
            break

        # Bẫy 4: Bắt các lỗi nhập sai menu chính
        case _:
            print()
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            print()