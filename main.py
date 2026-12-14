"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""

from lo_trinh import (
    insert_stop,
    make_route,
    remove_stop,
    reverse_route,
    rotate_route,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw = input(prompt).strip()
    if not raw:
        raise ValueError("Vị trí phải là số nguyên")
    try:
        return int(raw)
    except ValueError as err:
        raise ValueError("Vị trí phải là số nguyên") from err


def show_route(route):
    """Chức năng 1: In lộ trình dạng '1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...'."""
    if not route:
        print("Lộ trình đang rỗng.")
        return
    parts = [f"{i + 1}. {route[i]}" for i in range(len(route))]
    print(" -> ".join(parts))


def reorder_menu(route):
    """Chức năng 4, menu phụ: 1 đảo ngược; 2 bắt đầu từ điểm thứ k; in số lần đổi chỗ."""
    print("1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
    elif choice == "2":
        k = read_pos("Bắt đầu từ điểm thứ: ")
        swaps = rotate_route(route, k)
        print(f"Đã xoay ({swaps} lần đổi chỗ).")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                show_route(route)
            elif choice == "2":
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifted = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifted} điểm).")
            elif choice == "3":
                pos = read_pos("Vị trí xóa: ")
                removed_name, shifted = remove_stop(route, pos)
                print(f"Đã xóa {removed_name} (dịch {shifted} điểm).")
            elif choice == "4":
                reorder_menu(route)
            elif choice == "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()