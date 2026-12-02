import sys
import timeit

OPENING = 2000000
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    bal = OPENING
    for _, kind, amt in book:
        bal += amt if kind == "THU" else -amt
    return bal


def running_balances(book):
    bal = OPENING
    res = []
    for _, kind, amt in book:
        bal += amt if kind == "THU" else -amt
        res.append(bal)
    return res


def next_code(book):
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    kind = kind_text.strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")
    raw = amount_text.strip()
    if not raw.isdigit() or int(raw) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    amt = int(raw)
    cur = balance(book)
    if kind == "CHI" and amt > cur:
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(cur)}")
    tx = [next_code(book), kind, amt]
    book.append(tx)
    return tx


def totals(book):
    t_in = sum(amt for _, k, amt in book if k == "THU")
    t_out = sum(amt for _, k, amt in book if k == "CHI")
    return t_in, t_out, OPENING + t_in - t_out


def top_expenses(book, k):
    chis = [tx[:] for tx in book if tx[1] == "CHI"]
    chis.sort(key=lambda tx: tx[2], reverse=True)
    return chis[:k]


def benchmark(sizes, number=10):
    res = []
    for n in sizes:
        b = make_big_book(n)
        ms = timeit.timeit(lambda: balance(b), number=number) / number * 1000
        res.append((n, ms, sys.getsizeof(b)))
    return res