# Phân tích và thiết kế: bãi đỗ xe điện

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `make_lot` | `rows`, `cols`: hai số nguyên dương. | Bãi `R × C`, mỗi ô `None`, mỗi hàng là một list riêng. | `0`, số âm, float hoặc chuỗi: `ValueError("Kích thước bãi không hợp lệ")`. |
| `find` | `lot`: bãi hai chiều; `code`: mã xe. | `(hàng, cột)` đầu tiên chứa `code`. | Không tìm thấy: `None`. Bãi rỗng/ràng: không thay đổi bãi. |
| `park` | `lot`: bãi hai chiều; `code`: mã xe. | Tọa độ ô trống đầu tiên theo thứ tự hàng rồi cột. | Xe đã có hoặc bãi đầy: `None`; không sửa bãi. |
| `leave` | `lot`: bãi hai chiều; `code`: mã xe. | Có xe: `True` và ô đó được đổi thành `None`. | Không có xe: `False`, bãi không đổi. |
| `slot_number` | `lot`; `row`, `col`: hai chỉ số. | Số ô đếm từ 1 theo hàng trái sang phải. | Chỉ số sai, âm, float, bool hoặc ngoài bãi: `IndexError("Ô ngoài bãi")`. |
| `occupancy` | `lot`: bãi hai chiều. | Danh sách số ô khác `None` ở từng hàng. | Bãi rỗng `[]`; không tạo list ô gộp và không thay đổi bãi. |

## 2. Sơ đồ tham chiếu; kiểm chứng bằng is

```text
[[None] * 3] * 2

lot[0] ─┐
        ├─> [None, None, None]
lot[1] ─┘
```

Hai phần tử ngoài trỏ tới cùng một list hàng. Ghi `lot[0][0] = "X"` thì `lot[1][0]` cũng đổi thành `"X"`.

```text
Cách hiện tại:
[[None for _ in range(cols)] for _ in range(rows)]

lot[0] ──> [None, None, None]
lot[1] ──> [None, None, None]
```

Mỗi lần chạy biểu thức list trong cùng vòng ngoài tạo một list riêng. Kiểm chứng: `lot[0] is lot[1]` trả `False`.

## 3. Công thức số ô và công thức ngược

Với số cột là `C`, ô `(row, col)` có số:

```text
slot = row * C + col + 1
```

Công thức ngược từ số ô `s`:

```text
row = (s - 1) // C
col = (s - 1) % C
```

Kiểm tra bãi 3 × 4:

- `(1, 0)`: `1 * 4 + 0 + 1 = 5`.
- `(2, 3)`: `2 * 4 + 3 + 1 = 12`.
- `s = 5`: hàng `(5 - 1) // 4 = 1`, cột `(5 - 1) % 4 = 0`.

## 4. Số ô phải xét trong park; duyệt một lần

Nếu dùng hai vòng riêng, kiểm tra xe trùng có thể xét `R × C` ô. Tìm ô trống trong trường hợp xấu nhất cũng có thể xét thêm `R × C` ô. Tổng trường hợp xấu nhất là khoảng `2RC` ô.

Hiện tại `park` duyệt bãi một lần và đồng thời ghi nhận ô trống đầu tiên, trong khi kiểm tra mã xe. Mỗi ô chỉ xét tối đa một lần. Khi gặp xe trùng, dừng ngay và trả `None`; nếu duyệt hết mà không có xe trùng, trả ô trống đã ghi.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `make_lot` | O(RC) | O(RC) cho bãi |
| `find` | O(RC) trường hợp xấu nhất | O(1) |
| `park` | O(RC) trường hợp xấu nhất | O(1) |
| `leave` | O(RC) do gọi `find` | O(1) |
| `slot_number` | O(1) | O(1) |
| `occupancy` | O(RC) | O(R) cho danh sách kết quả |

## Nghiên cứu mở rộng

Hai cách lưu bảng hai chiều:

| Cách lưu | Bộ nhớ (byte) | 1 triệu lần đọc (giây) |
|---|---|---|
| Lồng nhau `[[None] * 50 for _ in range(200)]` | 96.056 | 0.021512 |
| Phẳng `[None] * (200 * 50)` | 85.176 | 0.015802 |

Danh sách lồng nhau lưu một đối tượng list ngoài trỏ tới 200 list hàng, nên cần thêm bộ nhớ cho mỗi list hàng và chỗ trỏ của từng hàng. Danh sách phẳng chỉ lưu một list ngoài với 10.000 ô liên tiếp; trong phép đo này ít tốn bộ nhớ hơn 10.880 byte. Khi đọc theo chỉ số, list lồng nhau cần hai bước tra cú: tra hàng rồi tra cột trong hàng. List phẳng tra một lần theo công thức `hàng * cols + cột`. Đây là nguyên nhân list phẳng nhanh hơn trong phép đo 1 triệu lần đọc.

Tuy vậy, cỡ 200 × 50 không làm sai lệch đáng kể vì đọc trạm thường đi kèm tìm xe toàn bãi hoặc thao tác đỗ/rời xe. Với bãi 200 × 50, list lồng nhau vẫn tiện cho tọa độ `(hàng, cột)`, `occupancy` theo từng hàng và giữ trạm không cần tự tính lại chỉ số phẳng. Với yêu cầu hiện tại, em chọn **list lồng nhau** cho trạm sạc vì code dễ đọc, truy cập tự nhiên theo tọa độ và phù hợp với số hàng/cột thay đổi. Nếu trạm quy mô rất lớn và chỉ mục tiêu đọc liên tục theo dữ liệu mảng liền kề, list phẳng có thể phù hợp hơn.

Phiên bản Python và máy đo: Python 3.14.5 trên Windows 11 64-bit, CPU Intel64 Family 6 Model 154 (GenuineIntel). Số liệu được tạo bằng `sys.getsizeof` và `timeit.repeat(..., number=1_000_000, repeat=3)`, lấy giá trị nhỏ nhất. Kết quả có thể thay đổi tùy phiên bản Python và máy.

Nguồn đã đọc:

1. Python Documentation, "The Python Language Reference — Data Structures: Lists": mô tả list là cấu trúc lưu nhiều phần tử theo chỉ số.
2. Python Documentation, "Built-in Types — sys.getsizeof": cách lấy kích thước gần đúng của đối tượng Python tại runtime.
3. Python Documentation, "timeit — Measure execution time of small code snippets": cách lặp và đo thời gian thực thi.
