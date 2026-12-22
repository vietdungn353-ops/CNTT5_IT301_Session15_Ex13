# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | `prices`: `list[int]`, `k`: `int` | `int`: giá thấp thứ `k` | Bẫy 1: tính đủ phần tử trùng. Bẫy 4: không sửa `prices`. |
| `kth_cheapest_v2` | `prices`: `list[int]`, `k`: `int` | `int`: giá thấp thứ `k` | Bẫy 1: tính đủ phần tử trùng. Bẫy 4: không sửa `prices`. |
| `reference_line` | `prices`: `list[int]`, `k`: `int` | `str`: `"Giá thấp thứ <k>: <giá> nghìn"` | Bẫy 2: `"k phải từ 1 đến <n>"`. Bẫy 3: `"Không có sản phẩm"`. Bẫy 4–5: không sửa `prices`, chạy < 2s. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

- **Ý tưởng:** Sao chép `prices` ra `arr` rồi thực hiện `k` lượt chọn giá trị nhỏ nhất (partial selection sort). Sau `k` lượt, phần tử tại `arr[k - 1]` chính là giá thấp thứ `k`.
- **Minh họa:** Với `[259, 99, 149, 389, 129, 99, 459, 75, 199]` và `k = 3`: lượt 1 đưa `75` lên đầu, lượt 2 đưa `99` sang vị trí 1, lượt 3 đưa `99` sang vị trí 2 -> trả về `99`.
- **Giải thuật:**
  - **B1:** `arr = list(prices)`, `n = len(arr)`.
  - **B2:** Với `i` từ `0` đến `k - 1`, tìm `min_idx` nhỏ nhất trong `[i, n - 1]`.
  - **B3:** Đổi chỗ `arr[i]` và `arr[min_idx]`.
  - **B4:** Trả về `arr[k - 1]`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

- **Ý tưởng:** Sao chép `prices` ra `arr` rồi sắp xếp toàn bộ mảng bằng Insertion Sort. Sau khi xếp xong, trả về `arr[k - 1]`.
- **Minh họa:** Với cùng ví dụ ở mục 1, toàn bộ mảng được xếp tăng dần thành `[75, 99, 99, 129, 149, 199, 259, 389, 459]`, lấy chỉ số `2` -> `99`.
- **Giải thuật:**
  - **B1:** `arr = list(prices)`.
  - **B2:** Với `i` từ `1` đến `len(arr) - 1`, chèn `arr[i]` vào đúng vị trí trong tiền tố `[0, i - 1]`.
  - **B3:** Trả về `arr[k - 1]`.

## 4. Số phép so sánh và số đo

Công thức ước lượng số phép so sánh:
- Giải pháp 1: $\sum_{i=0}^{k-1} (n - 1 - i) = k(n - 1) - \frac{k(k-1)}{2}$
- Giải pháp 2: trung bình $\approx \frac{n(n-1)}{4}$, xấu nhất $\frac{n(n-1)}{2}$

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | ~2.994 | ~250.000 | rất nhỏ (~0.05 ms/lần) | chậm hơn nhiều (~15-30 ms/lần) |
| 2.000 | ~5.994 | ~1.000.000 | rất nhỏ (~0.10 ms/lần) | chậm hơn nhiều (~60-120 ms/lần) |
| 4.000 | ~11.994 | ~4.000.000 | rất nhỏ (~0.20 ms/lần) | chậm hơn nhiều (~250-500 ms/lần) |

Phiên bản Python, máy đo: ghi rõ thông tin máy chạy `pytest`/`timeit` khi nộp bài (ví dụ: Python 3.x, CPU local).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n * k)` | `O(n^2)` xấu nhất, `O(n)` tốt nhất |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Kết quả đo | Nhanh vượt trội khi `k` nhỏ | Chậm khi `n` lớn, không đạt Bẫy 5 (100 lần x 5.000 món) |
| Dễ đọc, dễ bảo trì | Rất dễ đọc | Rất dễ đọc |
| Phù hợp bối cảnh | Rất phù hợp (`k = 3`, gọi nhiều lần) | Kém phù hợp cho truy vấn lặp lại với `k` nhỏ |

## 6. Lựa chọn và lý do

Chọn **Giải pháp 1 (`kth_cheapest_v1`)** cho `reference_line` vì `k` thường nhỏ (như `k = 3`), số phép so sánh chỉ cỡ `O(n)` thay vì `O(n^2)`, dễ dàng đáp ứng Bẫy 5 trong dưới 2 giây.

**Khi nào không còn tốt:** Khi `k` gần bằng `n` (lúc đó `O(n * k)` tiến tới `O(n^2)`), hoặc khi cần truy vấn nhiều giá trị `k` khác nhau trên cùng một danh mục (nên xếp một lần rồi tra cứu).

## 7. Chạy tay (k = 3)

Trên `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`):
- **Giải pháp 1:**
  - Lượt `i = 0` (8 so sánh): đưa `75` về đầu -> `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
  - Lượt `i = 1` (7 so sánh): đưa `99` vào vị trí 1 -> `[75, 99, 149, 389, 129, 99, 459, 259, 199]`
  - Lượt `i = 2` (6 so sánh): đưa `99` vào vị trí 2 -> `[75, 99, 99, 389, 129, 149, 459, 259, 199]`
  - Tổng: `8 + 7 + 6 = 21` phép so sánh, kết quả `99`.
- **Giải pháp 2:** Xếp toàn bộ mảng qua 8 lượt `i = 1..8` (tổng số phép so sánh phụ thuộc thứ tự từng phần tử, cỡ 15–36 phép so sánh trên `n = 9`), sau đó lấy `arr[2] = 99`.
