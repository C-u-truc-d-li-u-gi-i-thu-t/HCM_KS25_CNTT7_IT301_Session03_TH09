# Phân tích và thiết kế: tra cứu giao dịch theo mã

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi thường | Các bẫy được xử lý |
|---|---|---|---|
| `find_transaction(codes, target, index=0)` | `codes`: list[str]; `target`: str; `index`: int, vị trí bắt đầu (mặc định 0) | `int`: chỉ số từ 0 của lần khớp đầu tiên tính từ `index`; `-1` nếu không có | Chuẩn hóa mã trong list và mã tìm kiếm; list rỗng hoặc hết list trả `-1`; mã trùng trả vị trí đầu tiên; không sửa hoặc cắt list. |
| `count_matches(codes, target, index=0)` | `codes`: list[str]; `target`: str; `index`: int, vị trí bắt đầu | `int`: số lần khớp từ `index` đến cuối | Chuẩn hóa cả hai phía; list rỗng hoặc hết list trả `0`; đếm mọi lần trùng; không sửa hoặc cắt list. |
| `search_message(codes, target)` | `codes`: list[str]; `target`: str | `str`: thông báo tiếng Việt, mã chuẩn hóa và dòng đánh số từ 1; báo số lần khi trùng | Mã chỉ có khoảng trắng yêu cầu nhập lại; mã không tìm thấy (kể cả list rỗng) có thông báo riêng. |

`normalize` bỏ khoảng trắng ở hai đầu và đổi mã thành chữ hoa. Đầu vào được giả định đúng các kiểu dữ liệu trong bảng.

## 2. Ba câu hỏi kiểm tra đệ quy

| Câu hỏi | `find_transaction` | `count_matches` |
|---|---|---|
| Trường hợp cơ sở | `index >= len(codes)`: hết list, trả `-1`. | `index >= len(codes)`: hết list, trả `0`. |
| Phần ghép kết quả nhỏ hơn ra sao? | Nếu mã hiện tại khớp thì trả `index`; nếu không, trả kết quả tìm ở phần còn lại. | Cộng `1` nếu mã hiện tại khớp (không thì `0`) với số lần khớp ở phần còn lại. |
| Mỗi lần gọi tiến về cơ sở thế nào? | Gọi lại với `index + 1`, giảm khoảng cách tới cuối list một phần tử. | Gọi lại với `index + 1`, giảm khoảng cách tới cuối list một phần tử. |

Mỗi bước xét `codes[index]`, không thay đổi list. Vì index tăng đều tới `len(codes)`, lời gọi đệ quy sẽ tới trường hợp cơ sở.

## 3. Cắt list và truyền vị trí

| Cách | Số phần tử bị sao chép với n giao dịch |
|---|---:|
| Đệ quy bằng `codes[1:]` | `(n-1) + (n-2) + ... + 1 = n(n-1)/2`, tổng cộng O(n²) phần tử được sao chép. |
| Truyền `index` | `0`; mỗi lời gọi dùng lại list cũ và truyền một số nguyên vị trí. |

Do đó truyền index không tạo list con ở từng bước.

## 4. Chạy tay `find_transaction(["A", "B", "C"], "C")`

1. `find_transaction(codes, "C", index=0)`: `A` không khớp, gọi index 1.
2. `find_transaction(codes, "C", index=1)`: `B` không khớp, gọi index 2.
3. `find_transaction(codes, "C", index=2)`: `C` khớp, trả `2`.
4. Lời gọi index 1 nhận `2` và trả `2`; lời gọi index 0 nhận `2` và trả `2`.

Kết quả là `2` (dòng thứ ba nếu đánh số từ 1).

## 5. Call stack ở dòng 600; trường hợp 5.000 giao dịch

Nếu mã ở dòng 600 (index 599), `find_transaction` tạo 600 lời gọi xét phần tử và dừng ngay tại phần tử khớp; stack sâu nhất có 600 khung gọi. Nếu mã không tồn tại trong 600 phần tử, có thêm lời gọi cơ sở ở index 600, tổng cộng 601 lời gọi.

Với 5.000 giao dịch, cần tối đa 5.001 lời gọi, vượt giới hạn đệ quy mặc định phổ biến của Python và có thể gây `RecursionError`. Trong ứng dụng thực tế nên dùng vòng lặp cho dữ liệu dài hoặc thiết kế tìm kiếm khác phù hợp. Bài này yêu cầu đệ quy, nên giữ cách làm theo index; bộ kiểm tra 600 phần tử vẫn nằm trong giới hạn mặc định.

## 6. Độ phức tạp

Gọi n là số phần tử cần xét (tối đa là chiều dài list).

| Hàm | Thời gian | Bộ nhớ phụ, gồm call stack |
|---|---|---|
| `find_transaction` | O(n) xấu nhất; có thể dừng sớm khi tìm thấy | O(n) xấu nhất do đệ quy |
| `count_matches` | O(n) | O(n) do đệ quy |
| `search_message` | Không tìm thấy: O(n); tìm thấy ở index k: O(n+k), vì tìm kiếm dừng ở k rồi đếm toàn list | O(n); hai lần đệ quy chạy tuần tự nên stack cực đại là O(n) |

Nếu `find_transaction` tìm thấy ở index k, nó gọi đệ quy k+1 lần; `count_matches` luôn gọi n+1 lần tính cả trường hợp cơ sở. Vậy `search_message` khi tìm thấy gọi tổng cộng `n+k+2` lần; nếu không tìm thấy gọi `n+1` lần. Tìm thấy ở cuối list tạo `2n+1` lời gọi đệ quy tổng cộng. Các stack không cộng dồn vì lần tìm kết thúc trước khi lần đếm bắt đầu.

## 7. Bộ dữ liệu thử

Kết quả mong đợi được tính tay theo yêu cầu. Kết quả thực tế sau khi chạy các lệnh được ghi ở cột cuối.

| # | Đầu vào / lời gọi | Bẫy phủ | Kết quả mong đợi | Kết quả thực tế |
|---:|---|---|---|---|
| 1 | `find_transaction(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "MM2403")` | Chuẩn hóa mã trong list | `2` | `2` |
| 2 | `find_transaction(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "MM2402")` | Mã trùng, lấy vị trí đầu | `1` | `1` |
| 3 | `count_matches(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "MM2402")` | Đếm mã trùng | `2` | `2` |
| 4 | `find_transaction([], "MM2401")`; `count_matches([], "MM2401")` | List rỗng | `-1`; `0` | `-1`; `0` |
| 5 | `search_message(codes, "   ")` | Mã tìm kiếm rỗng | `Mã giao dịch trống, vui lòng nhập lại.` | `Mã giao dịch trống, vui lòng nhập lại.` |
| 6 | `search_message(codes, "mm2405 ")` | Mã thường và khoảng trắng | `Tìm thấy MM2405 ở dòng 5.` | `Tìm thấy MM2405 ở dòng 5.` |
| 7 | Tìm `MM00599` trong list 600 mã từ `MM00000` đến `MM00599` | List dài, mã ở cuối | `599` | `599` |
| 8 | `find_transaction(["A", "B", "C"], "C", index=2)` | Bắt đầu tại index chỉ định | `2` | `2` |

## 8. Kết quả chạy chương trình

`python tim_giao_dich.py` in đúng sáu dòng theo kịch bản README:

```text
Tìm thấy MM2403 ở dòng 3.
Tìm thấy MM2405 ở dòng 5.
Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).
Không tìm thấy giao dịch MM9999.
Không tìm thấy giao dịch MM2401.
Mã giao dịch trống, vui lòng nhập lại.
```

`python kiem_tra.py` đạt `5/5` mục.
