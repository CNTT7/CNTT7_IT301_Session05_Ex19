"""Bãi đỗ xe điện GrabBike nhiều hàng, nhiều cột tại trạm sạc."""


def make_lot(rows, cols):
    """Bãi đỗ rows hàng x cols cột, mỗi ô là None (trống); mỗi hàng là một list riêng. rows, cols phải là số nguyên dương, nếu không báo ValueError("Kích thước bãi không hợp lệ")."""
    if (
        not isinstance(rows, int)
        or isinstance(rows, bool)
        or not isinstance(cols, int)
        or isinstance(cols, bool)
        or rows <= 0
        or cols <= 0
    ):
        raise ValueError("Kích thước bãi không hợp lệ")
    return [[None for _ in range(cols)] for _ in range(rows)]


def find(lot, code):
    """Bộ (hàng, cột) của xe có mã code; không có trả None."""
    for row in range(len(lot)):
        for col in range(len(lot[row])):
            if lot[row][col] == code:
                return row, col
    return None


def park(lot, code):
    """Đỗ xe vào ô trống đầu tiên theo thứ tự hàng 0 trái sang phải, rồi hàng 1...; trả (hàng, cột). Xe đã có trong bãi hoặc bãi đầy trả None."""
    first_empty = None

    for row in range(len(lot)):
        for col in range(len(lot[row])):
            if lot[row][col] == code:
                return None
            if lot[row][col] is None and first_empty is None:
                first_empty = (row, col)

    if first_empty is None:
        return None

    row, col = first_empty
    lot[row][col] = code
    return row, col


def leave(lot, code):
    """Xe rời bãi: ô của xe trở về None; trả True nếu có xe đó."""
    position = find(lot, code)
    if position is None:
        return False

    row, col = position
    lot[row][col] = None
    return True


def slot_number(lot, row, col):
    """Số thứ tự ô (đếm từ 1) in trên vạch sơn: đánh số theo từng hàng, trái sang phải."""
    if (
        not isinstance(row, int)
        or isinstance(row, bool)
        or not isinstance(col, int)
        or isinstance(col, bool)
        or row < 0
        or col < 0
        or row >= len(lot)
        or col >= len(lot[row])
    ):
        raise IndexError("Ô ngoài bãi")
    return row * len(lot[row]) + col + 1


def occupancy(lot):
    """List số xe đang đỗ ở từng hàng."""
    result = []
    for row in lot:
        occupied = 0
        for vehicle in row:
            if vehicle is not None:
                occupied += 1
        result.append(occupied)
    return result


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    lot = make_lot(2, 3)
    for code in ("XE01", "XE02", "XE03", "XE04"):
        spot = park(lot, code)
        print(f"{code} đỗ tại {spot}, ô số {slot_number(lot, *spot)}")
    print("Đỗ lại XE02:", park(lot, "XE02"))
    print("XE02 rời bãi:", leave(lot, "XE02"), "| XE09 rời bãi:", leave(lot, "XE09"))
    print("XE05 đỗ tại:", park(lot, "XE05"), "| số xe mỗi hàng:", occupancy(lot))
    print("XE06, XE07 đỗ tại:", park(lot, "XE06"), park(lot, "XE07"), "| bãi:", lot)
