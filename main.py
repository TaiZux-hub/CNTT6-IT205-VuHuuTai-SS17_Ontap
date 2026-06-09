bus_trips = []


def classify_status(empty_seats, total_seats):
    if empty_seats == 0:
        return "Hết vé"

    empty_rate = empty_seats / total_seats

    if empty_rate < 0.15:
        return "Hút khách"
    elif empty_rate <= 0.80:
        return "Bình thường"
    else:
        return "Ế khách"


def calculate_revenue(ticket_price, empty_seats, total_seats):
    sold_seats = total_seats - empty_seats
    return ticket_price * sold_seats


def update_trip_data(trip):
    trip["revenue"] = calculate_revenue(
        trip["ticket_price"],
        trip["empty_seats"],
        trip["total_seats"]
    )
    trip["status"] = classify_status(
        trip["empty_seats"],
        trip["total_seats"]
    )


def display_table(trips):
    if len(trips) == 0:
        print("Danh sách chuyến xe đang trống.")
        return

    print("-" * 125)
    print(
        f"{'Mã CX':<10}"
        f"{'Tuyến đường':<30}"
        f"{'Giá vé':<15}"
        f"{'Ghế trống':<15}"
        f"{'Tổng ghế':<15}"
        f"{'Doanh thu':<20}"
        f"{'Trạng thái':<20}"
    )
    print("-" * 125)

    for trip in trips:
        print(
            f"{trip['trip_id']:<10}"
            f"{trip['route']:<30}"
            f"{trip['ticket_price']:<15}"
            f"{trip['empty_seats']:<15}"
            f"{trip['total_seats']:<15}"
            f"{trip['revenue']:<20}"
            f"{trip['status']:<20}"
        )

    print("-" * 125)


def find_trip_by_id(trip_id):
    for trip in bus_trips:
        if trip["trip_id"].lower() == trip_id.lower():
            return trip
    return None


def input_positive_integer(message):
    while True:
        value = input(message)

        if value == "":
            print("Dữ liệu không được để trống.")
        elif not value.isdigit():
            print("Dữ liệu phải là số nguyên dương.")
        elif int(value) <= 0:
            print("Dữ liệu phải lớn hơn 0.")
        else:
            return int(value)


def add_bus_trip():
    while True:
        trip_id = input("Nhập mã chuyến xe: ").strip()

        if trip_id == "":
            print("Mã chuyến xe không được để trống.")
        elif find_trip_by_id(trip_id) is not None:
            print("Mã chuyến xe đã tồn tại.")
        else:
            break

    while True:
        route = input("Nhập tuyến đường: ").strip()

        if route == "":
            print("Tuyến đường không được để trống.")
        else:
            break

    ticket_price = input_positive_integer("Nhập giá vé: ")
    total_seats = input_positive_integer("Nhập tổng số ghế: ")

    new_trip = {
        "trip_id": trip_id,
        "route": route,
        "ticket_price": ticket_price,
        "empty_seats": total_seats,
        "total_seats": total_seats,
        "revenue": 0,
        "status": ""
    }

    update_trip_data(new_trip)
    bus_trips.append(new_trip)

    print("Thêm chuyến xe mới thành công.")


def book_ticket():
    if len(bus_trips) == 0:
        print("Danh sách chuyến xe đang trống.")
        return

    trip_id = input("Nhập mã chuyến xe cần đặt vé: ").strip()
    trip = find_trip_by_id(trip_id)

    if trip is None:
        print("Không tìm thấy mã chuyến xe.")
        return

    ticket_quantity = input_positive_integer("Nhập số lượng vé muốn đặt: ")

    if ticket_quantity > trip["empty_seats"]:
        print("Số vé đặt vượt quá số ghế trống hiện tại.")
        return

    trip["empty_seats"] -= ticket_quantity
    update_trip_data(trip)

    print("Đặt vé thành công.")


def delete_bus_trip():
    if len(bus_trips) == 0:
        print("Danh sách chuyến xe đang trống.")
        return

    trip_id = input("Nhập mã chuyến xe cần hủy: ").strip()
    trip = find_trip_by_id(trip_id)

    if trip is None:
        print("Không tìm thấy mã chuyến xe.")
        return

    confirm = input("Bạn có chắc muốn xóa chuyến xe này khỏi lịch trình không? (Y/N): ").strip().lower()

    if confirm == "y":
        bus_trips.remove(trip)
        print("Xóa chuyến xe thành công.")
    else:
        print("Đã hủy thao tác xóa.")


def search_bus_trip():
    if len(bus_trips) == 0:
        print("Danh sách chuyến xe đang trống.")
        return

    keyword = input("Nhập mã chuyến xe hoặc tuyến đường cần tìm: ").strip().lower()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống.")
        return

    result = []

    for trip in bus_trips:
        if keyword == trip["trip_id"].lower() or keyword in trip["route"].lower():
            result.append(trip)

    if len(result) == 0:
        print("Không tìm thấy chuyến xe phù hợp.")
    else:
        display_table(result)


def statistic_status():
    if len(bus_trips) == 0:
        print("Danh sách chuyến xe đang trống.")
        return

    sold_out_count = 0
    hot_count = 0
    normal_count = 0
    bad_count = 0

    for trip in bus_trips:
        update_trip_data(trip)

        if trip["status"] == "Hết vé":
            sold_out_count += 1
        elif trip["status"] == "Hút khách":
            hot_count += 1
        elif trip["status"] == "Bình thường":
            normal_count += 1
        elif trip["status"] == "Ế khách":
            bad_count += 1

    print("===== THỐNG KÊ TRẠNG THÁI CHUYẾN XE =====")
    print("Hết vé:", sold_out_count)
    print("Hút khách:", hot_count)
    print("Bình thường:", normal_count)
    print("Ế khách:", bad_count)


def show_menu():
    print("\n========== MENU QUẢN LÝ CHUYẾN XE ==========")
    print("1. Hiển thị danh sách chuyến xe")
    print("2. Khai báo chuyến xe mới")
    print("3. Cập nhật đặt vé")
    print("4. Hủy chuyến xe khỏi lịch trình")
    print("5. Tìm kiếm chuyến xe")
    print("6. Thống kê trạng thái chuyến xe")
    print("7. Rà soát và phân loại trạng thái tự động")
    print("8. Thoát chương trình")


def review_all_data():
    if len(bus_trips) == 0:
        print("Danh sách chuyến xe đang trống.")
        return

    for trip in bus_trips:
        update_trip_data(trip)

    print("Đã rà soát và cập nhật lại toàn bộ dữ liệu chuyến xe.")


def main():
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case "1":
                display_table(bus_trips)
            case "2":
                add_bus_trip()
            case "3":
                book_ticket()
            case "4":
                delete_bus_trip()
            case "5":
                search_bus_trip()
            case "6":
                statistic_status()
            case "7":
                review_all_data()
            case "8":
                print("Thoát chương trình. Cảm ơn bạn đã sử dụng hệ thống.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 8.")


main()