from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    print("1. Toàn bộ kèm số dư 2. k giao dịch gần nhất")
    chon = input("Chọn cách xem: ").strip()
    if chon == "1":
        ds_so_du = running_balances(book)
        for i in range(len(book)):
            print(f"{format_tx(book[i])} | số dư {money(ds_so_du[i])}")
    elif chon == "2":
        nhap_k = input("Số giao dịch: ").strip()
        if not nhap_k.isdigit() or int(nhap_k) <= 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        k = int(nhap_k)
        ds_gan_nhat = book[-k:]
        ds_gan_nhat.reverse()
        for tx in ds_gan_nhat:
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    loai = input("Loại (THU/CHI): ")
    so_tien = input("Số tiền (đồng): ")
    try:
        tx = add_tx(book, loai, so_tien)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as loi:
        print(f"Lỗi: {loi}")


def report_menu(book):
    print("1. Tổng thu, tổng chi, số dư 2. Top 3 khoản chi lớn nhất")
    chon = input("Chọn báo cáo: ").strip()
    if chon == "1":
        tong_thu, tong_chi, so_du = totals(book)
        print(f"Tổng thu: {money(tong_thu)} | Tổng chi: {money(tong_chi)} | Số dư: {money(so_du)}")
    elif chon == "2":
        top = top_expenses(book, 3)
        if len(top) == 0:
            print("Chưa có khoản chi nào.")
        else:
            for i in range(len(top)):
                print(f"{i + 1}. {format_tx(top[i])}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    ms_truoc = None
    for n, ms, bo_nho in benchmark(SIZES):
        if ms_truoc is not None:
            ti_le = f" (x{ms / ms_truoc:.1f})"
        else:
            ti_le = ""
        print(f"{n} | {ms:.2f}{ti_le} | {bo_nho}")
        ms_truoc = ms


def main():
    book = make_book()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            view_menu(book)
        elif chon == "2":
            add_menu(book)
        elif chon == "3":
            report_menu(book)
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()