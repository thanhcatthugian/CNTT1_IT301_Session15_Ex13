# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices` (`list[int \| float]`), `k` (`int`, `1 <= k <= len(prices)`) | Giá trị thấp thứ `k` (`int`/`float`), không sửa `prices` | Không tự kiểm tra biên |
| `kth_cheapest_v2` | `prices` (`list[int \| float]`), `k` (`int`, `1 <= k <= len(prices)`) | Giá trị thấp thứ `k` (`int`/`float`), không sửa `prices` | Không tự kiểm tra biên |
| `reference_line` | `prices` (`list[int \| float]`), `k` (`int`) | `"Giá thấp thứ {k}: {data} nghìn"` | - Danh mục rỗng: `"Không có sản phẩm"` (kiểm tra trước `k`)<br>- `k` ngoài `[1, len(prices)]`: `"k phải từ 1 đến {len(prices)}"` |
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
- **Ý tưởng:** Không cần sắp xếp toàn bộ `n` phần tử. Ta chỉ chạy đúng `k` lượt của Selection Sort trên bản sao `arr = prices.copy()`: ở lượt thứ `i` (`0 <= i < k`), tìm phần tử nhỏ nhất trong đoạn `[i, n - 1]` và đổi chỗ về vị trí `i`. Sau `k` lượt, `arr[k - 1]` chính là giá thấp thứ `k`.
- **Minh họa với `[259, 99, 149, 389, 129, 99, 459, 75, 199]`, `k = 3`:**
  - Lượt `i = 0`: tìm min là `75`, đưa về vị trí `0`.
  - Lượt `i = 1`: tìm min trong phần còn lại là `99`, đưa về vị trí `1`.
  - Lượt `i = 2`: tìm min trong phần còn lại là `99`, đưa về vị trí `2`.
  - Dừng ngay và trả về `arr[2] = 99`.
- **Giải thuật từng bước:**
  1. **B1:** Tạo bản sao `arr = prices.copy()`, gọi `n = len(arr)`.
  2. **B2:** Lặp `i` từ `0` đến `k - 1`:
     - Đặt `min_idx = i`.
     - Lặp `j` từ `i + 1` đến `n - 1`: nếu `arr[j] < arr[min_idx]` thì gán `min_idx = j`.
     - Hoán đổi `arr[i]` và `arr[min_idx]`.
  3. **B3:** Trả về `arr[k - 1]`.
## 4. Số phép so sánh và số đo

- **Giải pháp 1 (Bubble Sort toàn bộ):** `n * (n - 1) / 2` phép so sánh (không phụ thuộc `k`).
- **Giải pháp 2 (k lượt chọn nhỏ nhất):** `k * n - k * (k + 1) / 2` phép so sánh.

| n | Giải pháp 1 (công thức/đếm) | Giải pháp 2 (công thức/đếm, k=3) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 2.994 | 564.05 | 1–2 |
| 2.000 | 1.999.000 | 5.994 | 2137.74 | 2–4 |
| 4.000 | 7.998.000 | 11.994 | 7087.06 | 4–8 |
Phiên bản Python, máy đo: Python 3.14, Windows 10

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n·k) |
| Bộ nhớ phụ (Big-O) | O(n) (do `prices.copy()`) | O(n) (do `prices.copy()`) |
| Kết quả đo | Rất chậm khi `n` lớn (`n = 5.000` không thể đạt yêu cầu 100 lần < 2 giây) | Cực nhanh khi `k` nhỏ (chỉ khoảng `3n` phép so sánh) |
| Dễ đọc, dễ bảo trì | Dễ hiểu | Ngắn gọn, trực quan, rất dễ hiểu |
| Phù hợp bối cảnh | Không phù hợp khi `n` lớn | Rất phù hợp với bài toán `k = 3`, gọi nhiều lần |
## 6. Lựa chọn và lý do
- **Lựa chọn:** Chọn **Giải pháp 2 (`kth_cheapest_v2` — k lượt chọn nhỏ nhất)** cho `reference_line`.
- **Lý do:** Với `k = 3` và `n = 5.000`, Giải pháp 2 chỉ thực hiện khoảng `15.000` phép so sánh (thay vì `12.500.000` phép của Giải pháp 1 — nhanh hơn hàng trăm lần), đảm bảo chạy 100 lần trong dưới 2 giây.
- **Khi nào lựa chọn này không còn tốt:**
  - Khi **`k` lớn (gần bằng `n`)**, ví dụ `k = n / 2` hoặc `k = n`: độ phức tạp `O(n·k)` sẽ trở thành **`O(n²)`**, không còn lợi thế về tốc độ.
  - Khi **cần truy vấn nhiều giá trị `k` khác nhau** trên cùng một danh mục: nếu cứ gọi lại `kth_cheapest_v2` cho từng `k` sẽ lặp lại việc quét mảng nhiều lần; khi đó nên sắp xếp 1 lần (ví dụ Merge Sort / Quick Sort `O(n log n)`) rồi tra cứu `arr[k - 1]` trong `O(1)`.
## 7. Chạy tay (k = 3)
Đầu vào: `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`).

### Giải pháp 1 (Bubble Sort toàn bộ)
- Lượt `i = 0` (8 so sánh): `[99, 149, 259, 129, 99, 389, 75, 199, 459]`
- Lượt `i = 1` (7 so sánh): `[99, 149, 129, 99, 259, 75, 199, 389, 459]`
- Lượt `i = 2` (6 so sánh): `[99, 129, 99, 149, 75, 199, 259, 389, 459]`
- Lượt `i = 3..8` (15 so sánh): mảng tăng dần `[75, 99, 99, 129, 149, 199, 259, 389, 459]`
- Tổng số phép so sánh: `8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 36` phép.
- Kết quả: `arr[2] = 99`.

### Giải pháp 2 (k lượt chọn nhỏ nhất)
- Lượt `i = 0` (8 so sánh): tìm `min_idx = 7` (`75`), đổi với `arr[0]` (`259`) -> **`[75, 99, 149, 389, 129, 99, 459, 259, 199]`**
- Lượt `i = 1` (7 so sánh): tìm `min_idx = 1` (`99`), giữ nguyên -> **`[75, 99, 149, 389, 129, 99, 459, 259, 199]`**
- Lượt `i = 2` (6 so sánh): tìm `min_idx = 5` (`99`), đổi với `arr[2]` (`149`) -> **`[75, 99, 99, 389, 129, 149, 459, 259, 199]`**
- Dừng ngay sau 3 lượt. Tổng số phép so sánh: `8 + 7 + 6 = 21` phép.
- Kết quả: `arr[2] = 99`.