"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def view_list(customers):
    """Menu phụ xem danh sách: toàn bộ hoặc một trang 3 khách."""
    print("1. Toàn bộ  2. Một trang 3 khách")
    way = input("Chọn cách xem: ").strip()
    if way == "1":
        print(customers.to_text())
        print("Tổng: %d khách" % customers.count())
    elif way == "2":
        start_text = input("Từ vị trí: ")
        for position, code in page(customers, start_text):
            print("%d. %s" % (position, code))
    else:
        print("Lựa chọn không hợp lệ.")


def handle_choice(customers, choice):
    """Thực hiện một chức năng 1-4. Lỗi dữ liệu (ValueError, IndexError) do hàm gọi xử lý."""
    if choice == "1":
        view_list(customers)
    elif choice == "2":
        text = input("Mã khách: ")
        code, position = deposit(customers, text)
        print("Đã nhận cọc của %s, vị trí %d." % (code, position))
    elif choice == "3":
        text = input("Mã khách: ")
        position_text = input("Vị trí chèn: ")
        code, position = prioritize(customers, text, position_text)
        print("Đã chèn %s vào vị trí %d." % (code, position))
    elif choice == "4":
        position_text = input("Vị trí hủy: ")
        code, position = cancel_at(customers, position_text)
        print("Đã hủy suất của %s (vị trí %d)." % (code, position))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Hết dữ liệu nhập: thoát êm thay vì dừng vì lỗi
            break
        if choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        if choice not in ("1", "2", "3", "4"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        try:
            handle_choice(customers, choice)
        except (ValueError, IndexError) as error:
            print("Lỗi: %s" % error)
        except EOFError:
            break


if __name__ == "__main__":
    main()
