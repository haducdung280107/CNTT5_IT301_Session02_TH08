# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | `k`: `str` | In tối đa `k` lượt gần nhất (mới nhất trước): `<i>. <HH:MM> | <mã thẻ>` (`k > n` in tất cả) | `k <= 0` hoặc không phải số nguyên: `Lỗi: Số lượt phải là số nguyên dương` |
| 2 | `card`: `str`, `time_text`: `str` | Ghi vào cuối nhật ký, in `Đã ghi lượt <MÃ> lúc <HH:MM>. Tổng <n> lượt.` (giờ bằng lượt trước vẫn hợp lệ) | Mã sai: `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`. Giờ sai dạng/ngoài `00:00-23:59`: `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`. Giờ lùi: `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)`. Nhật ký giữ nguyên |
| 3 (2 tra cứu) | `sub_choice`: `str` (`1`, `2`); `card`: `str` (nếu chọn `1`) | Chọn `1`: `Thẻ <MÃ> quẹt <số> lượt.` (không phân biệt hoa thường). Chọn `2`: `Giờ đông nhất: <HH>:00-<HH>:59 với <số> lượt.` (bằng nhau lấy giờ sớm hơn) | Menu phụ sai: `Lựa chọn không hợp lệ.`. Nhật ký rỗng ở mục `2`: `Nhật ký hiện đang trống.` (`busiest_hour` trả `(None, 0)`) |
| 4 | Không cần nhập thêm | Bảng đo thời gian `count_card` và `busiest_hour` với `n = 20000, 40000, 80000` kèm tỉ lệ tăng | Không có |
| Menu chính, menu phụ | `choice`: `str` (`1..5`); `sub_choice`: `str` | Chọn `5`: `Đã lưu nhật ký. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `logs = make_logs()` gồm 8 lượt quẹt mẫu theo thứ tự thời gian.
2. Lặp vô hạn in `show_menu()` và đọc `choice`:
   - `1` -> `latest_menu(logs)`: kiểm tra `k` nguyên dương, in `latest(logs, k)` (mới nhất trước).
   - `2` -> `add_menu(logs)`: đọc mã thẻ và giờ quẹt, gọi `add_swipe(logs, card, time_text)`; nếu `ValueError` in `Lỗi: ...` và giữ nguyên `logs`.
   - `3` -> `search_menu(logs)`: đọc `sub_choice`; `1` đọc mã thẻ rồi in `count_card`; `2` gọi `busiest_hour` rồi in khung giờ đông nhất; khác thì in `Lựa chọn không hợp lệ.`.
   - `4` -> `benchmark_menu()`: gọi `benchmark((20000, 40000, 80000))` rồi in bảng thời gian và tỉ lệ.
   - `5` -> in `Đã lưu nhật ký. Tạm biệt!` và `break`.
   - Khác `1..5` -> in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem `k` lượt gần nhất (`latest`) | `O(k)` (tối đa `O(n)` nếu `k >= n`) | `O(k)` | Cắt `k` phần tử cuối `logs[-k:]` rồi đảo ngược, không sửa `logs`. |
| Ghi lượt mới (`add_swipe`) | `O(1)` | `O(1)` | Chỉ kiểm tra định dạng, so với `logs[-1][1]` và `append` vào cuối list. |
| Đếm theo thẻ (`count_card`) | `O(n)` | `O(1)` | Duyệt qua toàn bộ `n` lượt và tăng biến đếm. |
| Giờ đông nhất (`busiest_hour`) | `O(n)` | `O(1)` | Duyệt `n` lượt cộng vào mảng cố định 24 phần tử `hour_counts`, sau đó tìm max trên 24 phần tử (`O(1)`). |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14.5, Intel64 (chạy từ chức năng 4 trong `main.py`, `number=10`).

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | 0.79 | 0.74 |
| 40.000 | 1.56 (x2.0) | 1.63 (x2.2) |
| 80.000 | 3.44 (x2.2) | 3.75 (x2.3) |

**Nhận xét:**
- Khi `n` tăng gấp đôi (20.000 -> 40.000 -> 80.000), thời gian cả hai thao tác đều tăng khoảng `2.0–2.3` lần, khớp với độ phức tạp tuyến tính `O(n)`.
- **Vì sao không kết luận từ một lần chạy:** Một lần chạy riêng lẻ dễ bị nhiễu bởi tiến trình nền của hệ điều hành, bộ nhớ đệm CPU hoặc dọn rác (GC) của Python; vì vậy cần đo lặp nhiều lần (`number=10`) và quan sát xu hướng tăng khi `n` gấp đôi qua nhiều kích thước.
