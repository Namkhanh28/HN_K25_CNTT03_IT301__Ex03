# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Input | Output thường | Output trong bẫy |
| --- | --- | --- | --- |
| Xem suất chiếu | Chuỗi chọn `1` hoặc `2` ở menu phụ | Các dòng `Mã | giờ | phim | ghế`, rồi `(xếp xong sau k lượt)` | Chọn khác `1/2`: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Thêm suất chiếu | Mã, tên phim, giờ, số ghế (đều nhập dạng chuỗi) | `Đã thêm suất Mã` | Mã trống/trùng: `Lỗi: Mã suất trống hoặc đã có: Mã`; tên rỗng: `Lỗi: Tên phim không được để trống`; giờ sai: `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`; ghế sai: `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| Đặt vé | Mã suất, số vé nhập dạng chuỗi | `Đặt vé thành công. Còn k ghế` | Mã không có: `Lỗi: Không có suất Mã`; vé sai: `Lỗi: Số vé phải từ 1 đến 10`; quá ghế: `Lỗi: Suất Mã chỉ còn k ghế` |
| Menu chính | Chuỗi chọn `1` đến `4` | Chạy chức năng; `4` in `Tạm biệt!` | Chọn khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Các hàm nghiệp vụ trả dữ liệu hoặc ném `ValueError`; không gọi `input()`/`print()`. Dữ liệu gốc không bị sửa khi xếp.

## 2. Luồng chương trình (cả menu phụ)

### Chức năng 1: Xem suất chiếu

1. Người dùng chọn `1`.
2. In menu phụ, đọc lựa chọn.
3. Nếu lựa chọn sai, in thông báo và quay lại menu chính.
4. Gọi `sort_shows()` với `gio` hoặc `ghe`; hàm sao từng dòng trước khi xếp.
5. In từng dòng; `0` ghế được in `Hết vé`.
6. In số lượt; quay lại menu chính.

### Chức năng 2: Thêm suất chiếu

1. Đọc mã, tên, giờ, ghế.
2. Gọi `add_show()`.
3. Chuẩn hóa mã hoa và bỏ khoảng trắng; kiểm tra mã trống/trùng.
4. Bỏ khoảng trắng tên; kiểm tra tên rỗng.
5. Kiểm tra giờ đúng `HH:MM`, giờ 08-23, phút 00-59.
6. Đổi ghế sang số nguyên; kiểm tra 0-200.
7. Hợp lệ thì thêm dòng và in mã; lỗi thì in `Lỗi: <thông báo>`.

### Chức năng 3: Đặt vé

1. Đọc mã và số vé.
2. Tìm suất không phân biệt hoa thường; không có thì ném lỗi.
3. Đổi số vé sang số nguyên; kiểm tra 1-10.
4. Nếu vé lớn hơn ghế trống thì ném lỗi và không đổi ghế.
5. Hợp lệ thì trừ ghế, trả số còn lại; menu in thông báo thành công.

Chức năng 4: in `Tạm biệt!` rồi kết thúc vòng lặp.

## 3. Hàm so sánh cho hai cách xếp

Suất `a` đứng trước `b` khi:

- Theo giờ: `a.giờ < b.giờ`; nếu bằng thì `a.mã.upper() < b.mã.upper()`.
- Theo ghế: `a.ghế > b.ghế`; nếu bằng thì `a.mã.upper() < b.mã.upper()`.

Không dùng `sort()`/`sorted()`.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

1. Sao danh sách bằng `rows = [row[:] for row in shows]`.
2. `pass_count = 0`.
3. Bắt đầu một lượt: tăng `pass_count`, đặt `swapped = False`.
4. Duyệt từng cặp kề `(rows[i], rows[i+1])`.
5. Nếu `a` không đứng trước `b`, đổi chỗ và đặt `swapped = True`.
6. Hết lượt, nếu `swapped` sai thì dừng; ngược lại lặp lại.
7. Trả `(rows, pass_count)`. Danh sách rỗng trả `( [], 0 )`.

### Lưu đồ

```text
[Bắt đầu]
   |
   v
Sao danh sách -> pass_count = 0
   |
   v
+--<Bắt đầu lượt>--+
| pass_count += 1   |
| swapped = False   |
| duyệt cặp kề      |
+---------+---------+
          |
          v
     Có cặp sai thứ tự?
       /        \
      Có        Không
       |          |
       v          v
Đổi chỗ; swapped=True   |
       \          /
        \        /
         v      v
   Còn cặp kề? --Có--> duyệt cặp kế tiếp
          |
        Không
          v
   swapped == False?
       /        \
      Có        Không
       |          |
       v          v
  [Trả rows, pass_count]   <--- quay lại lượt mới
```

### Chạy tay 5 suất theo giờ

Danh sách đầu: `S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)`.

| Lượt | Trạng thái sau lượt | Cờ |
| --- | --- | --- |
| 1 | `S2, S1, S3, S4, S5` | `True` |
| 2 | `S2, S3, S4, S1, S5` | `True` |
| 3 | `S2, S4, S3, S1, S5` | `True` |
| 4 | `S2, S4, S3, S1, S5` | `False` |

Chi tiết lượt 1: S1/S2 đổi; S1/S3, S1/S4, S1/S5 không đổi. Sau lượt 1, S1 đã dồn về cuối. Lượt 2 đưa S3/S4 về đúng vị trí; lượt 3 hoàn tất thứ tự. Lượt 4 duyệt lại toàn bộ nhưng không đổi chỗ; cờ `False` chứng tỏ danh sách đã xếp, nên dừng sau lượt 4. Dù lượt cuối không đổi chỗ, nó vẫn phải chạy để kiểm chứng không còn cặp sai thứ tự; không thể kết luận đã xếp chỉ bằng số phần tử hoặc lượt trước.
