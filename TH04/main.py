"""Chương trình menu dòng lệnh bảng kê bưu phẩm Viettel Post. Chạy: python main.py"""
from bang_ke import make_offices, add_parcel, merge_all, in_window


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 06:55 | VP1003"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def handle_view_offices(offices):
    """In danh sách các bưu cục và số lượng bưu phẩm hiện có."""
    for index, (office_name, parcels) in enumerate(offices, start=1):
        print(f"{index}. {office_name}: {len(parcels)} bưu phẩm")


def handle_add_parcel(offices):
    """Nhận thông tin từ bàn phím và thêm bưu phẩm vào bưu cục tương ứng."""
    office_text = input("Bưu cục số: ")
    code = input("Mã bưu phẩm: ")
    time_text = input("Giờ nhận (HH:MM): ")
    try:
        added_code, office_name = add_parcel(offices, office_text, code, time_text)
        print(f"Đã nhận {added_code} tại bưu cục {office_name}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_view_manifest(offices):
    """Trộn bảng kê chung từ mọi bưu cục và in tổng số phép so sánh."""
    rows, comparisons = merge_all(offices)
    show_rows(rows)
    print(f"Tổng {len(rows)} bưu phẩm, {comparisons} phép so sánh")


def handle_view_window(offices):
    """Hiển thị các bưu phẩm nằm trong khung giờ người dùng chọn."""
    start_text = input("Từ giờ (HH:MM): ")
    end_text = input("Đến giờ (HH:MM): ")
    try:
        rows = in_window(offices, start_text, end_text)
        if not rows:
            print("Không có bưu phẩm trong khung giờ này")
        else:
            show_rows(rows)
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    offices = make_offices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_view_offices(offices)
        elif choice == "2":
            handle_add_parcel(offices)
        elif choice == "3":
            handle_view_manifest(offices)
        elif choice == "4":
            handle_view_window(offices)
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
