"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    arr = prices.copy()
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]:
                tmp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = tmp
    return arr[k-1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    arr = prices.copy()
    for i in range((len(arr))):
        for j in range(i+1,len(arr)):
            if arr[i]>arr[j]:
                tmp = arr[i]
                arr[i] = arr[j]
                arr[j] = tmp
    return arr[k-1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước."""
    if not(1<=k<=3):
        return "k phải từ 1 đến 3"
    if len(prices)>0:
        data = kth_cheapest_v2(prices,k)
        return f"Giá thấp thứ {k}: {data} nghìn"
    else:
        return "Không có sản phẩm"

if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)

