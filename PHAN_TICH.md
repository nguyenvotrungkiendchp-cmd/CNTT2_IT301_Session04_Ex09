# phân tích và thiết kế tra cứu giao dịch theo mã
## 1. input và output
| hàm | đầu vào và kiểu dữ liệu | trả về khi hợp lệ | trả về trong các bẫy |
| `find_transaction` | `codes` (`list[str]`) `target` (`str`) `index` (`int` mặc định `0`) | `int` là vị trí đầu tiên đánh số từ `0` tính từ `index` khớp `target` sau chuẩn hóa hoặc `-1` nếu không tìm thấy | bẫy 1 vẫn trả về đúng `int` vị trí sau khi `normalize` cả hai bẫy 2 trả về vị trí đầu tiên là `1` với `MM2402` bẫy 3 với `codes=[]` trả về `-1` bẫy 4 khi `target` trống trả về `-1` bẫy 5 với 600 phần tử ở cuối trả về `599` |
| `count_matches` | `codes` (`list[str]`) `target` (`str`) `index` (`int` mặc định `0`) | `int` là tổng số phần tử từ `index` trở đi khớp `target` sau chuẩn hóa | bẫy 1 vẫn đếm đúng không phân biệt hoa thường và khoảng trắng bẫy 2 trả về tổng số lần xuất hiện ví dụ `2` bẫy 3 với `codes=[]` trả về `0` bẫy 4 khi `target` trống trả về `0` bẫy 5 với 600 phần tử đếm đúng ví dụ `1` mà không tràn stack |
| `search_message` | `codes` (`list[str]`) `target` (`str`) | `str` là thông báo kết quả tra cứu với số dòng đánh số từ `1` theo mẫu `Tìm thấy <MÃ> ở dòng <k>.` hoặc `Không tìm thấy giao dịch <MÃ>.` | bẫy 1 với `"mm2405 "` trả về `"Tìm thấy MM2405 ở dòng 5."` bẫy 2 với `"MM2402"` trả về `"Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng)."` bẫy 3 với `[]` trả về `"Không tìm thấy giao dịch MM2401."` bẫy 4 với `"   "` trả về `"Mã giao dịch trống, vui lòng nhập lại."` bẫy 5 với 600 phần tử trả về `"Tìm thấy MM00599 ở dòng 600."` |
## 2. ba câu hỏi kiểm tra
| câu hỏi | `find_transaction` | `count_matches` |
| cơ sở | nếu `index >= len(codes)` hoặc `not normalize(target)` thì trả về `-1` còn nếu `normalize(codes[index]) == normalize(target)` thì trả về `index` | nếu `index >= len(codes)` hoặc `not normalize(target)` thì trả về `0` |
| phần ghép | kết quả hiện tại chính là kết quả trả về từ lời gọi con `find_transaction(codes, target, index + 1)` | lấy `1` nếu `normalize(codes[index]) == normalize(target)` hoặc `0` nếu không rồi cộng với `count_matches(codes, target, index + 1)` |
| tiến về cơ sở | mỗi lần gọi tăng `index` lên `1` để thu hẹp phần chưa xét cho tới khi bằng `len(codes)` hoặc gặp phần tử khớp | mỗi lần gọi tăng `index` lên `1` để tiến dần tới điều kiện dừng `index == len(codes)` |
## 3. cắt list và truyền vị trí
| cách | số phần tử bị sao chép với $n$ giao dịch |
| `codes[1:]` | mỗi lần cắt tạo ra một list mới có độ dài giảm dần nên tổng số phần tử bị sao chép là $(n-1) + (n-2) + \dots + 1 + 0 = \frac{n(n-1)}{2}$ tương đương độ phức tạp bộ nhớ $O(n^2)$ ví dụ với $n = 600$ sẽ sao chép $\frac{600 \times 599}{2} = 179700$ phần tử |
| `index` | có `0` phần tử bị sao chép tương đương $O(1)$ bộ nhớ dữ liệu do chỉ truyền tham chiếu tới `codes` gốc cùng một số nguyên `index` |
## 4. chạy tay `find_transaction(["A", "B", "C"], "C")`
* ở lời gọi 1 là `find_transaction(["A", "B", "C"], "C", index=0)` điều kiện `0 >= 3` sai và `normalize("A")` khác `"C"` nên hàm gọi tiếp với `index=1`
* ở lời gọi 2 là `find_transaction(["A", "B", "C"], "C", index=1)` điều kiện `1 >= 3` sai và `normalize("B")` khác `"C"` nên hàm gọi tiếp với `index=2`
* ở lời gọi 3 là `find_transaction(["A", "B", "C"], "C", index=2)` điều kiện `2 >= 3` sai nhưng `normalize("C")` bằng `"C"` nên chạm trường hợp cơ sở và trả về `2`
* khi quay lên lời gọi 3 trả về `2` cho lời gọi 2 rồi lời gọi 2 trả về `2` cho lời gọi 1 để ra kết quả cuối cùng là `2`
## 5. call stack khi tìm ở dòng 600 và trường hợp 5000 giao dịch
call stack lúc sâu nhất khi tìm mã ở dòng 600 tức `index = 599`
```text
đỉnh stack tầng 600: find_transaction(codes, target, index=599) -> trả về 599
                     find_transaction(codes, target, index=598) -> chờ
                     ... các frame từ index=597 xuống index=1
                     find_transaction(codes, target, index=0)   -> chờ
đáy stack:           search_message / main
```
với 600 giao dịch độ sâu call stack là 600 frame hoặc 601 frame khi `count_matches` duyệt tới `index=600` mức này vẫn thấp hơn giới hạn đệ quy mặc định của python là `sys.getrecursionlimit() == 1000` nên chạy bình thường không lỗi
nếu khách có 5000 giao dịch thì khi mã nằm ở cuối danh sách hoặc lúc `count_matches` duyệt toàn bộ danh sách số frame đệ quy sẽ vượt ngưỡng `1000` làm chương trình dừng đột ngột với lỗi `RecursionError: maximum recursion depth exceeded`
để xử lý tình huống này ta nên chuyển sang dùng vòng lặp `for` hoặc `enumerate` cho danh sách lớn nhằm giữ thời gian $O(n)$ và bộ nhớ phụ $O(1)$ mà không tốn call stack còn nếu vẫn bắt buộc dùng đệ quy thì có thể áp dụng chia để trị bằng cách chia đôi đoạn `[left, right]` để giảm độ sâu xuống $O(\log_2 n)$ tức chỉ mất khoảng 13 tầng cho 5000 phần tử hoặc tăng giới hạn qua `sys.setrecursionlimit` với dữ liệu vừa phải nhằm tránh tràn stack hệ điều hành
## 6. bộ dữ liệu thử
dữ liệu mẫu dùng `CODES = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]` và `LONG_CODES = ["MM00000", ..., "MM00599"]` gồm 600 phần tử
| stt | bẫy phủ | đầu vào `codes` và `target` | kết quả mong đợi tính tay | kết quả chạy thật |
| 1 | trường hợp thường | `(CODES, "MM2403")` | `Tìm thấy MM2403 ở dòng 3.` | `Tìm thấy MM2403 ở dòng 3.` |
| 2 | bẫy 1 thường và khoảng trắng | `(CODES, "mm2405 ")` | `Tìm thấy MM2405 ở dòng 5.` | `Tìm thấy MM2405 ở dòng 5.` |
| 3 | bẫy 2 mã trùng | `(CODES, "MM2402")` | `Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).` | `Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).` |
| 4 | không tìm thấy | `(CODES, "MM9999")` | `Không tìm thấy giao dịch MM9999.` | `Không tìm thấy giao dịch MM9999.` |
| 5 | bẫy 3 danh sách rỗng | `([], "MM2401")` | `Không tìm thấy giao dịch MM2401.` | `Không tìm thấy giao dịch MM2401.` |
| 6 | bẫy 4 mã cần tìm trống | `(CODES, "   ")` | `Mã giao dịch trống, vui lòng nhập lại.` | `Mã giao dịch trống, vui lòng nhập lại.` |
| 7 | bẫy 5 600 giao dịch | `(LONG_CODES, "MM00599")` | `Tìm thấy MM00599 ở dòng 600.` | `Tìm thấy MM00599 ở dòng 600.` |
## 7. độ phức tạp
| hàm | thời gian | bộ nhớ phụ |
| `find_transaction` | $O(n)$ | $O(n)$ do tối đa $n + 1$ frame trên call stack |
| `count_matches` | $O(n)$ | $O(n)$ do $n + 1$ frame trên call stack |
| `search_message` | $O(n)$ | $O(n)$ vì hai hàm đệ quy chạy nối tiếp nên độ sâu stack cực đại tại một thời điểm vẫn là $O(n)$ |
về tổng số lời gọi đệ quy trong `search_message` nếu `target` trống sau chuẩn hóa sẽ có `0` lời gọi còn nếu không tìm thấy thì `find_transaction` trả về `-1` nên hàm dừng sớm sau $n + 1$ lời gọi từ `index=0` đến `index=n` và trường hợp tìm thấy tại vị trí `pos` thỏa $0 \le \text{pos} < n$ thì `find_transaction` tốn $\text{pos} + 1$ lời gọi rồi `count_matches` tốn thêm $n + 1$ lời gọi tạo thành tổng cộng $n + \text{pos} + 2$ lời gọi hay tối đa $2n + 1$ lời gọi khi mã nằm ở cuối danh sách