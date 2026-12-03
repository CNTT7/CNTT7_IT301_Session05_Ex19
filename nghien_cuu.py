"""So sanh bo nho va toc do doc mot o voi hai cach luu bai do."""

import sys
import timeit

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


ROWS = 200
COLS = 50
READS = 1_000_000

nested_lot = [[None for _ in range(COLS)] for _ in range(ROWS)]
flat_lot = [None for _ in range(ROWS * COLS)]

nested_memory = sys.getsizeof(nested_lot) + sum(
    sys.getsizeof(row) for row in nested_lot
)
flat_memory = sys.getsizeof(flat_lot)

nested_time = min(
    timeit.repeat(
        "nested_lot[100][25]",
        globals={"nested_lot": nested_lot},
        number=READS,
        repeat=3,
    )
)
flat_time = min(
    timeit.repeat(
        "flat_lot[100 * 50 + 25]",
        globals={"flat_lot": flat_lot},
        number=READS,
        repeat=3,
    )
)

print(f"Phiên bản Python: {sys.version.split()[0]}")
print(f"Kích thước bãi: {ROWS} x {COLS}")
print(f"List lồng nhau: {nested_memory} byte")
print(f"List phẳng: {flat_memory} byte")
print(f"Đọc 1 triệu ô - list lồng nhau: {nested_time:.6f} giây")
print(f"Đọc 1 triệu ô - list phẳng: {flat_time:.6f} giây")
