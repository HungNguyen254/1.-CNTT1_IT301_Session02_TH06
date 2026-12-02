"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)

def show_mini_menu():
    """Có sẵn. In menu phụ."""
    print()
    print("===== MENU PHỤ =====")
    print("1. Xem toàn bộ sổ quỹ kèm số dư sau mỗi giao dịch")
    print("2. Xem k giao dịch gần nhất (mới nhất trước)")
    print("0. Quay lại menu chính")
    choice_mini = input('Nhập lựa chọn của bạn(0-2):')
    return choice_mini
def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx, note=""):
    """Định dạng một dòng giao dịch."""
    line = f"{tx[0]} | {tx[1]} | {money(tx[2])}"
    if note:
        line += f" | {note}"
    return line

def tx_close(book):
    """k giao dịch gần nhất, mới nhất trước."""
    k_text = input('Nhập số lượng giao dịch gần nhất muốn xem:').strip()
    if not k_text.isdigit() or int(k_text) <= 0:
        print("Lỗi: Số giao dịch phải là số nguyên dương")
        return []
    k = int(k_text)
    return list(reversed(book[-k:]))

def view_menu(book):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm số dư sau mỗi giao dịch; 2 k giao dịch gần nhất (mới nhất trước)."""
    choice_mini = show_mini_menu()
    if choice_mini == '1':
        balances = running_balances(book)
        for tx, bal in zip(book, balances):
            print(format_tx(tx, f"số dư {money(bal)}"))
    elif choice_mini == '2':
        for tx in tx_close(book):
            print(format_tx(tx))
    elif choice_mini != '0':
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Chức năng 2: hỏi loại và số tiền; in mã mới và số dư hoặc "Lỗi: <thông báo>"."""
    new_tx_kind = input('Loại giao dịch mới(Thu/Chi):')
    new_amount_tx = input('Số tiền của loại giao dịch:')
    try:
        tx = add_tx(book, new_tx_kind, new_amount_tx)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as error:
        print(f"Lỗi: {error}")

def active_3_menu():
    """Có sẵn. In menu phụ."""
    print()
    print("===== MENU PHỤ =====")
    print("1.tổng thu, tổng chi, số dư ")
    print("2.top 3 khoản chi lớn nhất")
    print("0.Quay lại menu chính")
    choice_active_3 = input('Nhập lựa chọn của bạn(0-2):')
    return choice_active_3

def report_menu(book):
    """Chức năng 3, menu phụ: 1 tổng thu, tổng chi, số dư; 2 top 3 khoản chi lớn nhất."""
    choice_active_3 = active_3_menu()
    if choice_active_3 == '1':
        total_earn, total_pay, final_balance = totals(book)
        print(f"Tổng thu: {money(total_earn)} | Tổng chi: {money(total_pay)} | Số dư: {money(final_balance)}")
    elif choice_active_3 == '2':
        for i, tx in enumerate(top_expenses(book, 3), 1):
            print(f"{i}. {format_tx(tx)}")
    elif choice_active_3 != '0':
        print("Lựa chọn không hợp lệ.")
        


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000."""
    results = benchmark(list(SIZES))
    print()
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    for n, ms, byte in results:
        print(f"{n} | {ms:.4f} | {byte}")


def main():
    book = make_book()
    show_menu()
    choice = input('Nhập lựa chọn của bạn(1-5):')
    while choice != '5':
        if choice == '1':
            view_menu(book)
        elif choice == '2':
            add_menu(book)
        elif choice == '3':
            report_menu(book)
        elif choice == '4':
            benchmark_menu()
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        show_menu()
        choice = input('Nhập lựa chọn của bạn(1-5):')
    print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")


if __name__ == "__main__":
    main()
