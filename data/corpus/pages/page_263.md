<!-- PAGE 263 | SOURCE page_263.png | ENGINE qwen_vl -->
# Chương 5: Một số vấn đề trong tích hợp hệ thống

## Mục 5.2: Các khối chức năng giao tiếp (CFB)

| STT | Chức năng | Tên khối chức năng hoặc hàm |
| :--- | :--- | :--- |
| 1 | Định địa chỉ các biến từ xa | REMOTE_VAR |
| 2 | Kiểm tra thiết bị | STATUS, USTATUS |
| 4 | Thu thập dữ liệu kiểu hỏi tuần tự | READ, |
| 5 | Thu thập dữ liệu kiểu lập trình | USEND, URCV |
| 6 | Điều khiển tham số | WRITE, |
| 7 | Điều khiển liên động | SEND, RCV |
| 8 | Báo động được lập trình | NOTIFY, ALARM |
| 9 | Quản lý nối | CONNECT |

*Lưu ý: Các khối chức năng UXXX thể hiện các dịch vụ không cần yêu cầu (unsolicited services).*

### Kiểm tra thiết bị

Các khối chức năng **STATUS** và **USTATUS** hỗ trợ việc PLC kiểm tra trạng thái của các thiết bị tự động hóa khác.

### Thu thập dữ liệu

Dữ liệu trong các thiết bị khác có thể được biểu diễn qua các biến. Có hai phương pháp để PLC truy nhập các dữ liệu này sử dụng các CFB:

*   **Hỏi tuần tự (polled):** PLC sử dụng khối chức năng **READ** để đọc giá trị của một hoặc nhiều biến tại thời điểm được chương trình ứng dụng trong PLC xác định. Việc truy nhập các biến này có thể do các thiết bị bị kiểm soát.
*   **Lập trình:** Thời điểm dữ liệu cung cấp cho PLC được quyết định bởi các thiết bị khác. Các khối **URCV/USEND** được sử dụng trong các chương trình ứng dụng PLC để nhận dữ liệu từ và gửi dữ liệu đến các thiết bị khác.

### Điều khiển

Hai phương pháp điều khiển cần được PLC hỗ trợ: điều khiển tham số (**parametric**) và điều khiển khóa liên động (**interlocked**):

*   **Điều khiển tham số:** Hoạt động của các thiết bị được điều khiển bằng cách thay đổi các tham số của chúng. PLC sử dụng khối **WRITE** để thực hiện hoạt động này từ một chương trình ứng dụng.
