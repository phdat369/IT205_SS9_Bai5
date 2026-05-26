# Phân tích 
# Ở bài này chúng ta cần tạo 1 menu gồm 5 chức năng chính
# Để làm được menu này thì chúng ta cần duyệt 1 vòng while và nó sẽ kết thúc khi người dùng ấn 5 là sẽ break ra khỏi vòng lặp 
# Chức năng đầu tiên là hiển thị ra danh sách các đơn hàng 
# Thì để làm được chức năng đầu tiên thì chúng ta cần xem list đó có rỗng hay không nếu rỗng thì in ra thông báo còn nếu không thì mới đến bước tiếp theo 
# Bước tiếp theo là sau khi không rỗng thì bắt đầu duyệt vòng for và in ra tất cả phần tử trong list đó theo định dạng 
# Chức năng thứ 2 là chức năng là gán đơn cho tài xế, để làm chức năng này thì chúng ta có đơn hàng nào có trạng thái là pending hay không
# Nếu không có thì in ra thông báo còn nếu có đơn hàng trạng thái đó thì update cho nó thành assigned
# Chức năng 3 là cập nhật trạng thái, để làm chức năng này thì chúng ta cần xem trạng thái của các đơn hàng xem đơn hàng nào được cập nhật đơn nào không được 
# Sau đó mới tiến hành cập nhật cho các đơn 
# Và chức năng tiếp theo là hủy đơn hàng, cho phép hủy đơn hàng khi nó đang ở trạng thái là pending hoặc assigned 
# Nếu có 1 trong 2 trạng thái đó thì update cho nó thành cancelled và các trạng thái khác thì in ra thông báo thích hợp với từng cái
# Và chức năng cuối cùng là kết thúc chương trình bằng câu lệnh break 

# Viết code

order_list = [
"GE001 - PENDING",
"GE002 - ASSIGNED",
"GE003 - DELIVERING"
]
while True:
    choose = int(input("""===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình
Chọn chức năng của bạn: """))
    match choose:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list):
                    print(f"{index+1}. {order}")
            print()
        case 2:
            search_order_id = input("Nhập mã đơn cần gán tài xế: ")
            valid = True
            for index,order in enumerate(order_list):
                order_id = order.strip().split(" - ")[0]
                if search_order_id == order_id:
                    order_status = order.strip().split(" - ")[1]
                    if order_status == "PENDING":
                        order_status = "ASSIGNED"
                        order_list[index] = order.strip().split(" - ")[0] + " - " + order_status
                        valid = False
                        print("Đã gán đơn cho tài xế thành công")
            if valid == True:
                print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý")
                print()
        case 3:
            input_order = input("Nhập mã đơn cần cập nhật: ")
            valid = True
            for index,order in enumerate(order_list):
                order_id = order.strip().split(" - ")[0]
                if input_order == order_id:
                    valid = False
                    order_status = order.strip().split(" - ")[1]
                    if order_status == "ASSIGNED":
                        order_status = "DELIVERING"
                        order_list[index] = order.strip().split(" - ")[0] + " - " + order_status
                    elif order_status == "DELIVERING":
                        order_status = "COMPLETED"
                        order_list[index] = order.strip().split(" - ")[0] + " - " + order_status
                    elif order_status == "PENDING":
                        print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                        print()
                    elif order_status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
                        print()
                    elif order_status == "CANCELLED":
                        print("Đơn hàng đã bị hủy, không thể cập nhật.")
                        print()
            if valid == True:
                print("Không tìm thấy mã đơn hàng")
        case 4:
            input_order = input("Nhập mã đơn hàng cần hủy")
            valid = True
            for index,order in enumerate(order_list):
                order_id = order.strip().split(" - ")[0]
                if input_order == order_id:
                    valid = False
                    order_status = order.strip().split(" - ")[1]
                    if order_status == "ASSIGNED" or order_status == "PENDING":
                        order_status = "CANCELLED"
                        order_list[index] = order.strip().split(" - ")[0] + " - " + order_status
                    elif order_status == "DELIVERING":
                        print("Đơn hàng đang được giao, không thể hủy.")
                        print()
                    elif order_status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể hủy.")
                        print()
                    elif order_status == "CANCELLED":
                        print("Đơn hàng đã được hủy trước đó.")
                        print()
            if valid == True:
                print("Không tìm thấy đơn hàng")
        case 5:
            print("=== CHƯƠNG TRÌNH KẾT THÚC ===")
        case _:
            print("Lựa chọn không hợp lệ")