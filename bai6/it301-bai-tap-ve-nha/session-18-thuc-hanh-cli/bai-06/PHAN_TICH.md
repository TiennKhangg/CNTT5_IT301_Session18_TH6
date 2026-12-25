# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh sách ưu tiên** | Chọn `1` (`str`) | Danh sách hành khách đã sắp theo thứ tự ưu tiên:<br>`1. VN1003 Chi \| Bạch kim \| 150000 điểm \| 07:20`<br>... | - Danh sách trống: `Danh sách chờ đang trống.`<br>- Không làm thay đổi thứ tự đăng ký trong `waitlist` gốc. |
| **2. Thêm hành khách chờ** | Chọn `2` (`str`), sau đó nhập:<br>- Mã hành khách (`str`)<br>- Tên (`str`)<br>- Hạng thẻ (`str`)<br>- Điểm tích lũy (`str` số nguyên)<br>- Giờ check-in (`str`, `HH:MM`) | `Đã thêm <MÃ>` (ví dụ: `Đã thêm VN1008`) | Kiểm tra theo đúng thứ tự:<br>1. Mã sai dạng: `Lỗi: Mã hành khách phải có dạng VN và 4 chữ số`<br>2. Trùng mã: `Lỗi: Hành khách đã trong danh sách chờ: <mã>`<br>3. Tên rỗng: `Lỗi: Tên hành khách không được để trống`<br>4. Hạng sai: `Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`<br>5. Điểm sai: `Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000`<br>6. Giờ sai: `Lỗi: Giờ check-in phải có dạng HH:MM` |
| **3. Cấp ghế Thương gia** | Chọn `3` (`str`), sau đó nhập số ghế trống `k` (`str` số nguyên) | `Được nâng hạng:`<br>In `k` dòng người được cấp theo thứ tự ưu tiên<br>`Còn <n> hành khách chờ` | - Danh sách trống: `Lỗi: Danh sách chờ đang trống`<br>- Số ghế không phải số nguyên hoặc ngoài `[1, n]`: `Lỗi: Số ghế phải từ 1 đến <n>`<br>- Người còn lại giữ nguyên thứ tự đăng ký ban đầu. |
| **4. Thoát** | Chọn `4` (`str`) | `Tạm biệt!` rồi kết thúc chương trình | Nhập ngoài `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

---

## 2. Luồng chương trình

1. Khởi tạo `waitlist = make_waitlist()` gồm 7 hành khách mẫu.
2. Lặp vô hạn (`while True`):
   - In menu chính (`show_menu()`).
   - Đọc lựa chọn `choice` từ người dùng (bỏ khoảng trắng hai đầu).
   - Nếu `choice == "1"`:
     - Nếu `waitlist` rỗng: in `Danh sách chờ đang trống.`
     - Ngược lại: gọi `priority_list(waitlist)` và in bằng `show_rows(...)`.
   - Nếu `choice == "2"`:
     - Đọc 5 trường: mã, tên, hạng thẻ, điểm tích lũy, giờ check-in.
     - Gọi `add_passenger(...)` trong khối `try ... except ValueError`:
       - Thành công: in `Đã thêm <mã>`.
       - Có lỗi: in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`:
     - Đọc số ghế trống.
     - Gọi `upgrade(waitlist, seats_text)` trong khối `try ... except ValueError`:
       - Thành công: in `Được nâng hạng:`, in danh sách được cấp bằng `show_rows(...)`, in `Còn <len(waitlist)> hành khách chờ`.
       - Có lỗi: in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`:
     - In `Tạm biệt!` và thoát vòng lặp (`break`).
   - Trường hợp khác:
     - In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

---

## 3. Khóa tuple, chạy tay

### Khóa tuple của `priority_list`

Hàm `priority_list(waitlist)` dùng một lần `sorted`:

```python
sorted(waitlist, key=lambda r: (TIER_RANK[r[2]], -r[3], r[4], r[0]))
```

Python so sánh 2 tuple từ trái sang phải (từng phần tử theo thứ tự):
1. `TIER_RANK[r[2]]` (tăng dần): `Bạch kim` (0) < `Vàng` (1) < `Titan` (2) < `Bạc` (3) < `Thường` (4) → hạng thẻ cao đứng trước.
2. `-r[3]` (tăng dần): đổi dấu điểm tích lũy để điểm cao có giá trị âm nhỏ hơn → điểm cao đứng trước.
3. `r[4]` (tăng dần): chuỗi `"HH:MM"` có 2 chữ số cố định nên so sánh chuỗi tương đương so sánh thời gian → check-in sớm đứng trước.
4. `r[0]` (tăng dần): mã hành khách `"VNxxxx"` → mã nhỏ đứng trước.

### Chạy tay trên 7 hành khách mẫu

| Mã | Tên | Hạng thẻ | Điểm | Giờ | Khóa `(rank, -điểm, giờ, mã)` | Thứ tự sau sắp xếp |
|---|---|---|---|---|---|---|
| `VN1001` | An | Bạc | 52000 | 06:40 | `(3, -52000, "06:40", "VN1001")` | **6** |
| `VN1002` | Bình | Vàng | 88000 | 06:55 | `(1, -88000, "06:55", "VN1002")` | **4** |
| `VN1003` | Chi | Bạch kim | 150000 | 07:20 | `(0, -150000, "07:20", "VN1003")` | **1** |
| `VN1004` | Dũng | Vàng | 88000 | 06:30 | `(1, -88000, "06:30", "VN1004")` | **3** |
| `VN1005` | Giang | Titan | 61000 | 06:10 | `(2, -61000, "06:10", "VN1005")` | **5** |
| `VN1006` | Hà | Thường | 0 | 06:05 | `(4, 0, "06:05", "VN1006")` | **7** |
| `VN1007` | Khánh | Vàng | 120000 | 07:05 | `(1, -120000, "07:05", "VN1007")` | **2** |

Kết quả đúng: `VN1003` (Chi) → `VN1007` (Khánh) → `VN1004` (Dũng) → `VN1002` (Bình) → `VN1005` (Giang) → `VN1001` (An) → `VN1006` (Hà).

---

## 4. Hai cách làm sai và kết quả sai

### Cách sai 1: So tên hạng thẻ như chuỗi (không dùng `TIER_RANK`)
Nếu dùng `key=lambda r: (r[2], -r[3], r[4], r[0])`, Python so sánh chuỗi theo bảng mã Unicode/chữ cái:
- `"Bạch kim"` (chữ `ạ` có mã `U+1EA1` > `'c'` `U+0063`) > `"Bạc"`? Thực tế: `"Bạc"` (`'B'`, `'ạ'`, `'c'`) vs `"Bạch kim"` (`'B'`, `'ạ'`, `'c'`, `'h'`), nên `"Bạc"` đứng trước `"Bạch kim"`.
- `"Thường"` đứng trước `"Titan"` và `"Vàng"` (vì `'T'` < `'V'`, `'h'` < `'i'`).

Kết quả sai trên 7 khách mẫu: `VN1001` (Bạc) đứng đầu trước `VN1003` (Bạch kim); `VN1006` (Thường) đứng trên `VN1005` (Titan) và nhóm `Vàng`.

### Cách sai 2: Dùng khóa `(TIER_RANK[r[2]], r[3], r[4], r[0])` kèm `reverse=True`
Khi bật `reverse=True`, **toàn bộ** các tiêu chí trong tuple đều bị đảo ngược:
- `TIER_RANK` bị đảo: `4` (Thường) đứng đầu, `0` (Bạch kim) xuống cuối!
- Giờ check-in bị đảo: `06:55` (`VN1002`) đứng trước `06:30` (`VN1004`) — người check-in muộn lại được ưu tiên hơn.
- Mã hành khách cũng bị đảo ngược.

Kết quả sai: `VN1006` (Thường) đứng đầu danh sách, `VN1003` (Bạch kim) bị đẩy xuống cuối cùng; trong nhóm Vàng 88000 điểm, `VN1002` (06:55) lại đứng trước `VN1004` (06:30).

---

## 5. Big-O

- **`priority_list(waitlist)`**: $O(n \log n)$ với $n$ là số hành khách trong danh sách chờ. Hàm `sorted()` của Python (Timsort) chạy trong $O(n \log n)$ phép so sánh; mỗi lần tính khóa mất $O(1)$, nên tổng thời gian là $O(n \log n)$ và bộ nhớ phụ là $O(n)$ cho danh sách mới. Với $n = 30.000$, chạy dưới 0.1 giây (đạt yêu cầu < 2 giây).
- **`upgrade(waitlist, seats_text)`**: $O(n \log n)$ do gọi `priority_list(waitlist)` để lấy $k$ người đầu tiên; tạo tập `upgraded_codes` mất $O(k)$ và lọc lại `waitlist` giữ nguyên thứ tự mất $O(n)$. Tổng cộng là $O(n \log n)$.
- **Vì sao tra `TIER_RANK` là $O(1)$**: `TIER_RANK` là một `dict` (bảng băm - hash table). Khi tra `TIER_RANK[r[2]]`, Python tính hàm băm (hash) của chuỗi tên hạng thẻ và truy cập trực tiếp vào ô nhớ tương ứng, không cần duyệt tuần tự qua các phần tử, nên độ phức tạp trung bình là $O(1)$.
