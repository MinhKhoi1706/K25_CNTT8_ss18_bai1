def display_orders(orders):
    """
    Hiển thị danh sách đơn hàng
    """
    if len(orders) == 0:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return

    print("\nDANH SÁCH ĐƠN HÀNG ĐẠI LÝ")
    print("=" * 75)
    print(f"{'MÃ ĐƠN':<10}{'TÊN ĐẠI LÝ':<30}{'GIÁ TRỊ(VND)':>15}{'TRẠNG THÁI':>20}")
    print("=" * 75)

    for order in orders:
        print(
            f"{order['id']:<10}"
            f"{order['name']:<30}"
            f"{order['price']:>15,}"
            f"{order['status']:>20}"
        )


def add_order(orders):
    """
    Thêm đơn hàng mới
    """
    print("\nTẠO MỚI ĐƠN HÀNG")

    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()

        if order_id == "":
            print("Mã đơn hàng không được để trống!")
            continue

        break

    for order in orders:
        if order["id"] == order_id:
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return

    while True:
        name = input("Nhập tên đại lý: ").strip()

        if name == "":
            print("Tên đại lý không được để trống!")
            continue

        break

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): "))

            if price <= 0:
                print("Giá trị đơn hàng phải lớn hơn 0!")
                continue

            break

        except:
            print("Vui lòng nhập số nguyên hợp lệ!")

    new_order = {
        "id": order_id,
        "name": name,
        "price": price,
        "status": "Unpaid"
    }

    orders.append(new_order)

    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")


def update_payment_status(orders):
    """
    Cập nhật trạng thái thanh toán
    """
    print("\nCẬP NHẬT TRẠNG THÁI THANH TOÁN")

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in orders:

        if order["id"] == order_id:

            if order["status"] == "Paid":
                print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
                return

            print(
                f"Tìm thấy đơn hàng của: {order['name']} "
                f"(Giá trị: {order['price']:,})"
            )

            order["status"] = "Paid"

            print(
                f"[Thành công]: Đơn hàng {order_id} "
                f"đã được cập nhật trạng thái ĐÃ THANH TOÁN!"
            )
            return

    print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{order_id}]! (ERR-03)")


def calculate_revenue_discount(orders):
    """
    Tính doanh thu và chiết khấu

    Return:
        total_revenue
        discount_rate
        discount_amount
    """
    total_revenue = 0

    for order in orders:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    if total_revenue >= 100_000_000:
        discount_rate = 5
    else:
        discount_rate = 0

    discount_amount = total_revenue * discount_rate / 100

    return total_revenue, discount_rate, discount_amount


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:

        print("\n=========================")
        print("QUẢN LÝ ĐƠN HÀNG - AGENT ORDER")
        print("=========================")
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("=========================")

        try:
            choice = int(input("Mời chọn chức năng (1-5): "))

            if choice == 1:
                display_orders(orders)

            elif choice == 2:
                add_order(orders)

            elif choice == 3:
                update_payment_status(orders)

            elif choice == 4:
                total, rate, discount = calculate_revenue_discount(orders)

                print("\nBÁO CÁO TÀI CHÍNH DOANH NGHIỆP")
                print(
                    f"+ Tổng doanh thu thực tế (Đã thanh toán): "
                    f"{total:,.0f} VND"
                )
                print(
                    f"+ Tỷ lệ chiết khấu áp dụng: "
                    f"{rate}%"
                )
                print(
                    f"+ Số tiền chiết khấu đại lý nhận lại: "
                    f"{discount:,.0f} VND"
                )

            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                break

            else:
                print("Vui lòng chọn từ 1 đến 5!")

        except:
            print("Vui lòng nhập số từ 1 đến 5!")


main()
