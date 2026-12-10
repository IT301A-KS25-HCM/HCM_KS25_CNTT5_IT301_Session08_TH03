# Phân tích và thiết kế: đặt cọc CellphoneS

Danh sách đặt cọc là **danh sách liên kết đơn** có `head` (khách đầu) và `tail` (khách cuối). Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0, nên `chỉ số = vị trí - 1`. Gọi `n` là số khách hiện tại.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn (chuỗi) | Chạy chức năng 1–5 | Khác 1–5, kể cả rỗng, chữ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem danh sách | Cách xem (chuỗi `1`/`2`) | `1`: `to_text()` và `Tổng: <n> khách` | Khác `1`/`2`: `Lựa chọn không hợp lệ.` |
| 1.2 Xem một trang | Vị trí bắt đầu (chuỗi → số nguyên) | Tối đa 3 dòng `<vị trí>. <mã>` | Trang cuối chỉ còn 1–2 khách thì in đúng số đó; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; ngoài khoảng (0, > n): `Lỗi: Vị trí phải từ 1 đến <n>`; danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống` |
| 2. Khách đặt cọc | Mã khách (chuỗi) | `Đã nhận cọc của <mã>, vị trí <n+1>.` | Sai dạng: `Lỗi: Mã khách phải có dạng KH và 3 chữ số`; trùng: `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn ưu tiên | Mã khách (chuỗi), vị trí (chuỗi → số nguyên 1..n+1) | `Đã chèn <mã> vào vị trí <p>.` | Mã sai/trùng như trên (**kiểm tra mã trước**); vị trí: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4. Hủy suất | Vị trí (chuỗi → số nguyên 1..n) | `Đã hủy suất của <mã> (vị trí <p>).` | Rỗng: `Lỗi: Danh sách đặt cọc đang trống`; vị trí sai: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | — | `Đã lưu danh sách đặt cọc. Tạm biệt!` | — |

Ghi chú các bẫy:

- **Bẫy 1, 2 (đầu/cuối):** chèn vị trí `n+1` và hủy vị trí `n` phải cập nhật `tail`; chèn/hủy vị trí 1 phải cập nhật `head`; danh sách rỗng thì node mới vừa là `head` vừa là `tail`; hủy node duy nhất thì `head` và `tail` cùng về `None`.
- **Bẫy 3 (trang cuối):** trang bắt đầu ở vị trí `n-1` chỉ có 2 khách, ở vị trí `n` chỉ có 1 khách.
- **Bẫy 4 (vị trí sai):** `0`, `-1`, lớn hơn giới hạn, `1.5`, `abc`, rỗng. Giới hạn in theo `n` **hiện tại** (chèn: `n+1`, hủy/xem trang: `n`), nên sau mỗi lần chèn/hủy giới hạn đổi theo.
- **Bẫy 5 (nhập sai):** mã được `strip()` và viết hoa trước khi kiểm tra (`" kh106 "` → `KH106`); sai dạng kiểm tra trước, rồi mới đến trùng.

## 2. Luồng chương trình

```
main():
    customers = make_list()
    lặp mãi:
        in menu chính; đọc choice
        nếu choice = "5": in lời tạm biệt; dừng
        nếu choice không thuộc 1..4: in thông báo menu sai; quay lại đầu vòng lặp
        thử:
            "1": đọc cách xem
                 "1" → in to_text() và Tổng
                 "2" → đọc vị trí; in từng dòng của page()
                 khác → in "Lựa chọn không hợp lệ."
            "2": đọc mã → deposit() → in kết quả
            "3": đọc mã, đọc vị trí → prioritize() → in kết quả
            "4": đọc vị trí → cancel_at() → in kết quả
        bắt ValueError, IndexError → in "Lỗi: <thông báo>"   (chương trình không dừng)
```

Các hàm nghiệp vụ (`deposit`, `prioritize`, `cancel_at`, `page`) **không** gọi `input()`/`print()`: chúng nhận chuỗi, trả kết quả hoặc `raise`. Chỉ `main.py` làm việc vào/ra.

Luồng trong `prioritize(customers, text, position_text)`:

```
code = check_code(customers, text)            # sai dạng / trùng → ValueError, dừng ở đây
n = customers.count()
position = parse_position(position_text, n+1) # không phải số / ngoài 1..n+1 → ValueError
customers.insert_at(position - 1, code)
trả về (code, position)
```

`cancel_at`: đếm `n`; nếu `n = 0` báo rỗng; `parse_position(text, n)`; `remove_at(position - 1)`.

## 3. Sơ đồ con trỏ khi chèn, hủy

Danh sách ví dụ (n = 4): `head → A → B → C → D → None`, `tail → D`.

**Chèn vào vị trí 1** (chỉ số 0): đổi `head`, không đổi `tail`.

```
Trước:   head → A → B → C → D → None          tail → D
Bước 1:  N.next = head            (N → A)
Bước 2:  head = N
Sau:     head → N → A → B → C → D → None      tail → D (giữ nguyên)
```

Danh sách rỗng: `head = N` rồi vì `tail` đang `None` nên `tail = N` (head và tail cùng là N).

**Chèn vào giữa** (ví dụ vị trí 3, tức giữa B và C): chỉ node đứng trước (B) đổi `next`; `head`, `tail` không đổi.

```
Trước:   A → B → C → D
Bước 1:  N.next = B.next          (N → C)      ← làm trước để không mất C
Bước 2:  B.next = N               (B → N)
Sau:     A → B → N → C → D        head, tail giữ nguyên
```

**Chèn vào vị trí n+1** (sau tail): node cũ `D` đổi `next`, **đổi `tail`**.

```
Trước:   A → B → C → D → None      tail → D
Bước 1:  N.next = D.next          (N → None)
Bước 2:  D.next = N               (D → N)
Bước 3:  tail = N                 ← nếu quên, đợt đặt cọc sau bị chèn sai chỗ
Sau:     A → B → C → D → N → None  tail → N
```

**Hủy vị trí n** (node cuối): node đứng trước (`C`) đổi `next` thành `None`, **đổi `tail`** lùi về `C`. Singly linked không đi lùi được từ `tail`, nên phải duyệt từ `head` để tìm `C`.

```
Trước:   A → B → C → D → None      tail → D
Bước 1:  C.next = D.next          (C → None)
Bước 2:  tail = C                 ← nếu quên, tail vẫn trỏ node đã bị hủy → danh sách hỏng
Sau:     A → B → C → None         tail → C
```

**Hủy vị trí 1:** `head = head.next`; nếu `head` thành `None` (danh sách chỉ có 1 node) thì `tail = None`.

Tóm tắt:

| Thao tác | Node đổi `next` | Đổi `head`? | Đổi `tail`? |
|---|---|---|---|
| Chèn vị trí 1 | node mới | Có | Chỉ khi danh sách rỗng |
| Chèn giữa | node mới, node đứng trước | Không | Không |
| Chèn vị trí n+1 | node mới, tail cũ | Không | Có |
| Hủy vị trí 1 | (không node nào) | Có | Chỉ khi chỉ còn 1 node |
| Hủy giữa | node đứng trước | Không | Không |
| Hủy vị trí n | node đứng trước (thành `None`) | Chỉ khi n = 1 | Có |

## 4. Số node đi qua và Big-O

Gọi `k` là vị trí (đếm từ 1), `n` là số node.

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `count()` | `n` | O(n) |
| `add_last` | 0 (dùng `tail`) | O(1) |
| `get` (vị trí k) | `k` node (từ head đến node k) | O(k) ⊂ O(n) |
| `insert_at` (vị trí k) | `k-1` node để tới node đứng trước (k = 1: 0 node) | O(k) ⊂ O(n) |
| `remove_at` (vị trí k) | `k-1` node để tới node đứng trước (k = 1: 0 node; k = n: `n-1` node) | O(k) ⊂ O(n) |
| `page` (bắt đầu s) | `s+2` node (tối đa), cộng `n` của `count()` | O(n) |

Ghi chú:

- Đầu danh sách (k = 1) là trường hợp rẻ nhất: O(1), không duyệt node nào.
- Chèn vào `n+1` đi qua `n` node nếu dùng `insert_at`, nhưng thêm cuối bằng `add_last` chỉ O(1) nhờ `tail`.
- Hủy vị trí `n` vẫn là O(n) dù có `tail`, vì không có con trỏ ngược để lùi từ `tail`.
- Ở tầng nghiệp vụ, `prioritize`, `cancel_at`, `page`, `deposit` còn gọi `count()` (O(n)) để biết giới hạn hợp lệ, và `check_code` duyệt toàn bộ danh sách để tìm mã trùng (O(n)). Vì vậy cả 4 hàm này là O(n).

## 5. So với list Python

| | Danh sách liên kết (bài này) | `list` Python |
|---|---|---|
| Chèn ở vị trí 1 | Tạo 1 node, đổi `head`: **O(1)**, không dời phần tử nào | `insert(0, x)`: dời **n phần tử** sang phải: O(n) |
| Hủy ở vị trí 1 | `head = head.next`: O(1) | `pop(0)`: dời n−1 phần tử sang trái: O(n) |
| Thêm cuối | O(1) nhờ `tail` | O(1) (khấu hao) |
| Hủy cuối | O(n) (phải tìm node trước tail) | `pop()`: O(1) |
| Truy cập vị trí k | O(k): phải duyệt | O(1): truy cập trực tiếp |
| Chèn/hủy giữa | O(k) tìm vị trí + O(1) nối con trỏ | O(1) tìm + O(n−k) dời phần tử |
| Bộ nhớ | Mỗi node thêm 1 con trỏ `next` | Mảng liên tục, gọn hơn |

Kết luận: với danh sách đặt cọc, thao tác hay làm là chèn ưu tiên ở đầu hoặc gần đầu và hủy suất — liên kết đơn có lợi khi chèn/hủy ở **đầu** (O(1) so với O(n) của `list`) và thêm cuối nhờ `tail`. Đổi lại, xem trang bắt đầu ở vị trí sâu và hủy ở cuối phải duyệt O(n). Với vài chục đến vài trăm khách thì chênh lệch thời gian thực tế nhỏ; điểm cần nắm là **lý do** của mỗi chi phí.
