"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    arr = prices.copy()
    n = len(arr)
    for i in range(n):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    arr = prices.copy()
    n = len(arr)
    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước."""
    if len(prices) == 0:
        return "Không có sản phẩm"
    if not (1 <= k <= len(prices)):
        return f"k phải từ 1 đến {len(prices)}"
    data = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {data} nghìn"

if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)

