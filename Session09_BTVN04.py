order_list = ["GE001 - PENDING","GE002 - DELIVERING","GE003 - CANCELLED"]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình""")
    try:
        choice = int(input("Nhập lựa chọn: "))
        if choice == 1:
            if len(order_list) > 0:
                print("\nDanh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, start = 1):
                    print(f"{index}. {order}")
            else:
                print("\nDanh sách đơn hàng hiện đang trống.")
        elif choice == 2:
            while True:
                print("""
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính""")
                try:
                    choice = int(input("Nhập lựa chọn: "))
                    if choice == 1:
                        new_id = input("\nNhập mã đơn hàng: ").strip().upper()
                        new_status = input("Nhập trạng thái: ").strip().upper()
                        new_order = f"{new_id} - {new_status}"
                        order_list.append(new_order)
                    elif choice == 2:
                        index_update = (input("\nNhập vị trí cần sửa: "))
                        if not index_update.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue
                        index_update = int(index_update)
                        if index_update < 1 or index_update > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue
                        new_id = input("Nhập mã đơn hàng mới: ").strip().upper()
                        new_status = input("Nhập trạng thái mới: ").strip().upper()
                        new_order = f"{new_id} - {new_status}"
                        order_list[index_update - 1] = new_order
                    elif choice == 3:
                        index_delete = (input("\nNhập vị trí cần xóa: "))
                        if not index_delete.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue
                        index_delete = int(index_delete)
                        if index_delete < 1 or index_delete > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue
                        delete_order = order_list.pop(index_delete - 1)
                        print("Đơn hàng vừa bị xóa:", delete_order)
                    elif choice == 4:
                        break
                    else:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                except:
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        elif choice == 3:
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0

            for order in order_list:
                status = order.split(" - ")[1]
                pending_count += status.count("PENDING")
                delivering_count += status.count("DELIVERING")
                completed_count += status.count("COMPLETED")
                cancelled_count += status.count("CANCELLED")
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING    : {pending_count}")
            print(f"DELIVERING : {delivering_count}")
            print(f"COMPLETED  : {completed_count}")
            print(f"CANCELLED  : {cancelled_count}")
            print("Tổng số đơn hàng:", len(order_list))
        elif choice == 4:
            print("Thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")