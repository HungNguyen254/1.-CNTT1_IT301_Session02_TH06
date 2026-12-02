"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
OPENING = 2000000          # tiền quỹ đầu ca
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Số dư cuối = OPENING + tổng THU - tổng CHI."""
    total_earn = 0
    total_pay = 0
    for i in book:
        if i[1] == 'THU':
            total_earn += i[2]
        if i[1] == 'CHI':
            total_pay += i[2]
    total_balance = OPENING + total_earn - total_pay
    return total_balance

def running_balances(book):
    """List số dư ngay sau từng giao dịch, theo thứ tự sổ. Phải làm trong một lượt duyệt (O(n)),
    không tính lại từ đầu cho mỗi dòng."""
    current_balance = OPENING
    balances = []
    for i in book:
        if i[1] == "THU":
            current_balance += i[2]
        elif i[1] == "CHI":
            current_balance -= i[2]
        balances.append(current_balance)
    return balances


def next_code(book):
    """Mã giao dịch tiếp theo: "GD" + số thứ tự (ít nhất 3 chữ số), số thứ tự = số giao dịch hiện có + 1."""
    if not book:
        return "GD001"
    last_value_code = book[-1][0]
    next_generate_code = int(last_value_code[2:])
    next_generate_code += 1
    new_code_generate = 'GD' + str(next_generate_code).zfill(3)
    return new_code_generate

def add_tx(book, kind_text, amount_text):
    """Ghi giao dịch vào cuối sổ, trả về giao dịch mới. Lỗi (sổ giữ nguyên):
    "Loại giao dịch phải là THU hoặc CHI", "Số tiền phải là số nguyên dương",
    "Không đủ tiền trong quỹ: số dư <tiền>" (khi CHI lớn hơn số dư)."""
    kind_text = str(kind_text).strip().upper()
    amount_text = str(amount_text).strip()
    if kind_text not in ('THU', 'CHI'):
        raise ValueError('Loại giao dịch phải là THU hoặc CHI')
    if not amount_text.isdigit() or int(amount_text) <= 0:
        raise ValueError('Số tiền phải là số nguyên dương')
    amount = int(amount_text)
    if kind_text == 'CHI' and amount > balance(book):
        raise ValueError(f'Không đủ tiền trong quỹ: số dư {money(balance(book))}')
    new_tx = [next_code(book),kind_text,amount]
    book.append(new_tx)
    return new_tx
def totals(book):
    """(tổng THU, tổng CHI, số dư cuối)."""
    total_earn = 0
    total_pay = 0
    for i in book:
        if i[1] == 'THU':
            total_earn += i[2]
        if i[1] == 'CHI':
            total_pay += i[2]
    return total_earn, total_pay, OPENING + total_earn - total_pay
def top_expenses(book, k):
    """k khoản CHI lớn nhất, lớn trước; bằng nhau giữ thứ tự trong sổ; không làm đổi book."""
    pays = [tx for tx in book if tx[1] == 'CHI']
    pays = sorted(pays, key=lambda tx: -tx[2])
    return pays[:k]


def benchmark(sizes, number=10):
    """Với từng n trong sizes, trên make_big_book(n): đo bằng timeit thời gian một lần balance (ms)
    và lấy sys.getsizeof của list sổ (byte). Trả về list bộ (n, ms, byte)."""
    import timeit
    import sys
    results = []
    for n in sizes:
        book = make_big_book(n)
        seconds = timeit.timeit(lambda: balance(book), number=number)
        ms = seconds / number * 1000
        byte = sys.getsizeof(book)
        results.append((n, ms, byte))
    return results
