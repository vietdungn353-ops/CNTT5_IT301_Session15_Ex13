"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices.

    Ý tưởng: Selection / partial selection k lượt — mỗi lượt tìm phần tử nhỏ nhất
    trong phần chưa cố định rồi đưa về vị trí đầu.
    Độ phức tạp: thời gian O(n * k), bộ nhớ phụ O(n) do sao chép list.
    """
    arr = list(prices)
    n = len(arr)
    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices.

    Ý tưởng: Insertion Sort đầy đủ trên bản sao, sau đó lấy phần tử tại chỉ số k - 1.
    Độ phức tạp: thời gian O(n^2) xấu nhất / O(n) tốt nhất, bộ nhớ phụ O(n).
    """
    arr = list(prices)
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > current:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước.

    Ý tưởng: kiểm tra danh mục rỗng và khoảng k trước khi gọi kth_cheapest_v1
    (nhanh hơn rõ rệt khi k nhỏ so với n).
    Độ phức tạp: thời gian O(n * k), bộ nhớ phụ O(n).
    """
    n = len(prices)
    if n == 0:
        return "Không có sản phẩm"
    if k < 1 or k > n:
        return f"k phải từ 1 đến {n}"
    value = kth_cheapest_v1(prices, k)
    return f"Giá thấp thứ {k}: {value} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
