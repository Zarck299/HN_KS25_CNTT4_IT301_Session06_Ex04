# PHÂN TÍCH VÀ THIẾT KẾ - AHAMOVE ROUTE CLI

## 1. Input / Output & Xử lý bẫy dữ liệu

Lộ trình là danh sách các chuỗi tên điểm dừng theo thứ tự đi (`list[str]`), đánh số vị trí từ `1` đến `n` (`n = len(route)`).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả hợp lệ | Bẫy / Lỗi |
|---|---|---|---|
| **1. Xem lộ trình** | `route` (`list[str]`) | In dạng `1. A -> 2. B -> ...` | Rỗng: in thông báo lộ trình đang rỗng, không lỗi |
| **2. Chèn điểm dừng** (`insert_stop`) | `route` (`list[str]`), `pos` (`int`), `name` (`str`) | Chèn `name` vào vị trí `1` đến `n + 1`; dịch từ cuối về đầu tại chỗ; in `Đã chèn vào vị trí <i> (dịch <k> điểm).` | Bẫy 1: vị trí `1` dịch `n`, vị trí `n + 1` dịch `0`. Bẫy 2: dịch từ cuối về tránh ghi đè. Bẫy 5: `pos` sai/ngoài `1..n+1`, tên trống -> báo lỗi, không dừng |
| **3. Xóa điểm dừng** (`remove_stop`) | `route` (`list[str]`), `pos` (`int`) | Xóa điểm tại `1` đến `n`; dịch từ `pos` lên cuối theo chiều xuôi tại chỗ; in `Đã xóa <tên> (dịch <k> điểm).` | Bẫy 1: xóa vị trí cuối dịch `0` điểm. Bẫy 2: duyệt xuôi từ `pos` lên tránh ghi đè sai. Bẫy 5: lộ trình rỗng hoặc `pos` sai -> báo lỗi, không dừng |
| **4.1. Đảo ngược** (`reverse_route`) | `route` (`list[str]`) | Đảo toàn bộ tại chỗ bằng `reverse_range(route, 0, n - 1)`; in số lần đổi chỗ | Bẫy 3: rỗng hoặc `1` điểm giữ nguyên, `0` lần đổi chỗ, không lỗi |
| **4.2. Bắt đầu từ điểm thứ k** (`rotate_route`) | `route` (`list[str]`), `k` (`int`) | Xoay tại chỗ bằng 3 lần đảo đoạn để điểm thứ `k` lên đầu; in số lần đổi chỗ | Bẫy 3: `k = 1` giữ nguyên; `k = n` đưa điểm cuối lên đầu. Bẫy 4: `200.000` điểm chạy dưới `2` giây. Bẫy 5: `k` sai/ngoài `1..n` -> báo lỗi |
| **5. Thoát** | Phím `"5"` (`str`) | Dừng vòng lặp an toàn | Menu chính / menu phụ chọn sai -> báo lỗi và tiếp tục vòng lặp |

---

## 2. Luồng chương trình

1. Khởi tạo `route = make_route()` (5 điểm dừng mẫu).
2. Vào vòng lặp menu chính:
   - In tiêu đề và menu chính, đọc lựa chọn (`1-5`).
   - Bọc xử lý lựa chọn trong `try ... except ValueError` để mọi lỗi dữ liệu đều in thông báo lỗi và giữ chương trình tiếp tục chạy.
   - `1`: in lộ trình dạng `1. A -> 2. B -> ...`.
   - `2`: đọc vị trí và tên điểm dừng, gọi `insert_stop(route, pos, name)`, in `Đã chèn vào vị trí <i> (dịch <k> điểm).`.
   - `3`: đọc vị trí xóa, gọi `remove_stop(route, pos)`, in `Đã xóa <tên> (dịch <k> điểm).`.
   - `4`: mở menu phụ (`1` đảo ngược -> `reverse_route`; `2` bắt đầu từ điểm thứ `k` -> `rotate_route`), in kết quả và số lần đổi chỗ.
   - `5`: dừng vòng lặp.
   - Các trường hợp khác: in thông báo lựa chọn không hợp lệ.

---

## 3. Số điểm phải dịch

Với lộ trình ban đầu có `n` điểm (`1`-indexed từ `1` đến `n`, `0`-indexed từ `0` đến `n - 1`) và vị trí giữa `p` (`1 < p <= n`):

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | `n` điểm | `n - p + 1` điểm | `0` điểm | Thời gian `O(n)`, không gian phụ `O(1)` |
| Xóa | `n - 1` điểm | `n - p` điểm | `0` điểm | Thời gian `O(n)`, không gian phụ `O(1)` |

---

## 4. Xoay bằng ba lần đảo

Trên 5 điểm mẫu với `k = 3` (điểm thứ `3` là `"Nhà thờ Đức Bà"`, chỉ số `2`), chia thành đoạn trước `A = ["Kho Quận 1", "Chợ Bến Thành"]` và đoạn sau `B = ["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`:

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu (`A` -> `rev(A)`) | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` |
| Đảo đoạn sau (`B` -> `rev(B)`) | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` |
| Đảo cả list (`rev(rev(A) + rev(B))`) | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` |

**Vì sao ba lần đảo cho đúng kết quả:** Đảo một đoạn làm đảo ngược thứ tự các phần tử trong đoạn đó; đảo lại lần nữa đưa đoạn đó về thứ tự ban đầu. Khi đảo riêng từng đoạn `A` và `B` rồi đảo toàn bộ danh sách, thứ tự tương đối bên trong mỗi đoạn được khôi phục trong khi hai đoạn đổi chỗ cho nhau, đưa điểm thứ `k` lên đầu.

**Số lần đổi chỗ, bộ nhớ phụ:** Mỗi lần đảo đoạn độ dài `m` thực hiện `m // 2` lần đổi chỗ; tổng số lần đổi chỗ trên lộ trình `n` phần tử vào khoảng `n` lần (`(k - 1) // 2 + (n - k + 1) // 2 + n // 2`), thời gian `O(n)`. Bộ nhớ phụ là `O(1)` vì thao tác trực tiếp trên list bằng chỉ số, không cắt lát hay tạo list mới như `[k - 1:] + [:k - 1]`.