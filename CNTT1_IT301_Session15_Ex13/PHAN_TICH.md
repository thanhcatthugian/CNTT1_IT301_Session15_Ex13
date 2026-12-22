# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices` (`list[int \| float]`), `k` (`int`, `1 <= k <= len(prices)`) | Giá trị thấp thứ `k` trong `prices` (`int` hoặc `float`), không làm thay đổi `prices` gốc | Không tự kiểm tra biên; nếu `prices` rỗng hoặc `k` ngoài `[1, len(prices)]` sẽ lỗi `IndexError` hoặc trả sai phần tử (khi `k <= 0`) |
| `kth_cheapest_v2` | `prices` (`list[int \| float]`), `k` (`int`, `1 <= k <= len(prices)`) | Giá trị thấp thứ `k` trong `prices` (`int` hoặc `float`), không làm thay đổi `prices` gốc | Tương tự `v1`: không tự kiểm tra biên; cần hàm gọi (`reference_line`) kiểm tra trước |
| `reference_line` | `prices` (`list[int \| float]`), `k` (`int`) | `"Giá thấp thứ {k}: {data} nghìn"` (với `1 <= k <= 3` và `len(prices) > 0`) | - `k` ngoài `[1, 3]`: `"k phải từ 1 đến 3"`<br>- `prices` rỗng (`len(prices) == 0`): `"Không có sản phẩm"` |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước
- **Ý tưởng:** Dùng **Bubble Sort (Sắp xếp nổi bọt)** trên bản sao `arr = prices.copy()` để sắp xếp tăng dần. Sau đó lấy phần tử ở vị trí `k - 1`.
- **Minh họa với `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (lượt `i = 0`):**
  - So sánh từng cặp kề nhau `(arr[j], arr[j+1])`, nếu `arr[j] > arr[j+1]` thì đổi chỗ.
  - Sau lượt `i = 0`, giá trị lớn nhất (`459`) nổi về cuối mảng.
  - Lặp lại cho đến khi toàn bộ mảng tăng dần: `[75, 99, 99, 129, 149, 199, 259, 389, 459]`.
- **Giải thuật từng bước:**
  1. Tạo bản sao `arr = prices.copy()`.
  2. Cho `i` chạy từ `0` đến `len(arr) - 1`.
  3. Với mỗi `i`, cho `j` chạy từ `0` đến `len(arr) - 2 - i`:
     - Nếu `arr[j] > arr[j + 1]`, hoán đổi `arr[j]` và `arr[j + 1]`.
  4. Trả về `arr[k - 1]`.
## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước
- **Ý tưởng:** Dùng **Interchange Sort (Sắp xếp đổi chỗ trực tiếp)** trên bản sao `arr = prices.copy()` để sắp xếp tăng dần. Với mỗi vị trí `i`, so sánh `arr[i]` với mọi phần tử phía sau `arr[j]` (`j > i`), nếu `arr[i] > arr[j]` thì hoán đổi để đưa giá trị nhỏ hơn về vị trí `i`. Sau đó trả về `arr[k - 1]`.
- **Minh họa với `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (lượt `i = 0`):**
  - So sánh `arr[0]` lần lượt với các phần tử phía sau: `259 > 99` (đổi -> `99`), `99 > 75` (đổi -> `75`).
  - Sau lượt `i = 0`, giá trị nhỏ nhất (`75`) được chốt ở đầu mảng.
  - Lặp lại cho đến khi mảng tăng dần: `[75, 99, 99, 129, 149, 199, 259, 389, 459]`.
- **Giải thuật từng bước:**
  1. Tạo bản sao `arr = prices.copy()`.
  2. Cho `i` chạy từ `0` đến `len(arr) - 1`.
  3. Với mỗi `i`, cho `j` chạy từ `i + 1` đến `len(arr) - 1`:
     - Nếu `arr[i] > arr[j]`, hoán đổi `arr[i]` và `arr[j]`.
  4. Trả về `arr[k - 1]`.
## 4. Số phép so sánh và số đo

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500| 499.500| 564.05| 255.70|
| 2.000 | 1.999.000| 1.999.000| 2137.74| 1093.02|
| 4.000 | 7.998.000| 7.998.000  | 7087.06| 3410.75|

Phiên bản Python, máy đo: Python 3.14, Windows 10

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ | $O(n^2)$ |
| Bộ nhớ phụ (Big-O) | $O(n)$ (do `prices.copy()`) | $O(n)$ (do `prices.copy()`) |
| Kết quả đo | Cùng số phép so sánh $\frac{n(n-1)}{2}$; có thể chậm hơn khi dữ liệu có nhiều cặp nghịch thế phải đổi chỗ kề nhau | Cùng số phép so sánh $\frac{n(n-1)}{2}$; có xu hướng đổi chỗ trực tiếp về vị trí `i` |
| Dễ đọc, dễ bảo trì | Rất quen thuộc, dễ hiểu nhưng chỉ số vòng lặp trong `len(arr) - 1 - i` dài hơn | Ngắn gọn, trực quan: cố định `i`, tìm mọi `j > i` nhỏ hơn để đổi vào `i` |
| Phù hợp bối cảnh | Dùng tốt để minh họa, với `n` nhỏ | Dùng tốt với `n` nhỏ; được chọn trong `reference_line` |

## 6. Lựa chọn và lý do
- **Lựa chọn:** Chọn **Giải pháp 2 (`kth_cheapest_v2`)** trong `reference_line`.
- **Lý do:**
  - Cả hai đều đảm bảo không sửa list gốc `prices`, cùng độ phức tạp thời gian $O(n^2)$, bộ nhớ phụ $O(n)$ và cùng số phép so sánh $\frac{n(n-1)}{2}$.
  - Giải pháp 2 có cú pháp vòng lặp gọn hơn (`range(i + 1, len(arr))`), dễ đọc và phù hợp với việc lấy `k` giá trị nhỏ nhất (các lượt đầu `i = 0, 1, 2` đã chốt ngay các giá trị nhỏ nhất về đầu mảng).
  - Trong `reference_line`, hàm chỉ cho phép `1 <= k <= 3` và đã kiểm tra mảng rỗng trước khi gọi `kth_cheapest_v2`.
## 7. Chạy tay (k = 3)
Đầu vào: `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3` (dùng Giải pháp 2).

- Khởi tạo bản sao: `arr = [259, 99, 149, 389, 129, 99, 459, 75, 199]`
- **`i = 0`:** Đổi `259` với `99` -> `[99, 259, 149, 389, 129, 99, 459, 75, 199]`; đổi `99` với `75` -> **`[75, 259, 149, 389, 129, 99, 459, 99, 199]`**
- **`i = 1`:** Đổi `259` với `149` -> `[75, 149, 259, 389, 129, 99, 459, 99, 199]`; đổi `149` với `129` -> `[75, 129, 259, 389, 149, 99, 459, 99, 199]`; đổi `129` với `99` -> **`[75, 99, 259, 389, 149, 129, 459, 99, 199]`**
- **`i = 2`:** Đổi `259` với `149` -> `[75, 99, 149, 389, 259, 129, 459, 99, 199]`; đổi `149` với `129` -> `[75, 99, 129, 389, 259, 149, 459, 99, 199]`; đổi `129` với `99` -> **`[75, 99, 99, 389, 259, 149, 459, 129, 199]`**
- Sau khi hoàn tất các lượt còn lại (`i = 3..8`), mảng tăng dần là: `[75, 99, 99, 129, 149, 199, 259, 389, 459]`.
- Trả về `arr[k - 1] = arr[2] = 99`.
- `reference_line(prices, 3)` trả về: **`"Giá thấp thứ 3: 99 nghìn"`**.