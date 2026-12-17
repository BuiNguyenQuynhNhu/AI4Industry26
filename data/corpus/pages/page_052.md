<!-- PAGE 52 | SOURCE page_052.png | ENGINE qwen_vl -->
# 2.4 Kiến trúc giao thức

Cấu trúc của ô thông tin điều khiển được qui định như sau:

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| I-Format | 0 | N(S) | | | P/F | N(R) | | |
| S-Format | 1 | 0 | S | | P/F | N(R) | | |
| U-Format | 1 | 1 | M | | P/F | M | | |

*   **N(S):** Số thứ tự khung đã được gửi chia modulo cho 8
*   **N(R):** Số thứ tự khung chờ nhận được chia modulo cho 8
*   **P/F:** Bit chỉ định kết thúc quá trình truyền
*   **S, M:** Các bit có chức năng khác.

Ô thông tin có độ dài biến thiên, cũng có thể để trống nếu như bức điện không dùng vào mục đích vận chuyển dữ liệu. Sau ô thông tin là đến dãy bit kiểm lỗi (**FCS = Frame Check Sequence**), dùng vào mục đích bảo toàn dữ liệu. Tốc độ truyền thông tiêu biểu đối với HDLC từ 9,6 kbit/s đến 2 Mbit/s.

## Giao thức UART

**UART (Universal Asynchronous Receiver/Transmitter)** là một mạch vi điện tử được sử dụng rất rộng rãi cho việc truyền bit nối tiếp cũng như chuyển đổi song song/nối tiếp giữa đường truyền và bus máy tính (xem mục Chế độ truyền tải). UART cho phép lựa chọn giữa chế độ truyền một chiều, hai chiều đồng bộ hoặc hai chiều không đồng bộ. Việc truyền tải được thực hiện theo từng ký tự 7 hoặc 8 bit, được bổ sung 2 bit đánh dấu đầu cuối và một bit kiểm tra lỗi chẵn lẻ (*parity bit*). Ví dụ với ký tự 8 bit được minh họa dưới đây.

| Start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | P | Stop |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| | LSB | | | | | | | MSB | | 1 |

*Bit khởi đầu (Start bit) bao giờ cũng là 0 và bit kết thúc (Stop bit) bao giờ cũng là 1. Các bit trong một ký tự được truyền theo thứ tự từ bit thấp (LSB) tới bit cao (MSB). Giá trị của bit chẵn lẻ P phụ thuộc vào cách chọn:*

*   Nếu chọn parity chẵn, thì P bằng 0 khi tổng số bit 1 là chẵn.
*   Nếu chọn parity lẻ, thì P bằng 0 khi tổng số bit 1 là lẻ.

Như tên của nó đã thể hiện, chế độ truyền không đồng bộ được sử dụng ở đây, tức không có một tín hiệu riêng phục vụ cho việc đồng bộ hóa bên gửi và bên nhận. Dựa vào các bit đầu cuối và tốc độ truyền thông đã được đặt trước cho cả hai bên, bên nhận thông tin phải tự chỉnh nhịp lấy mẫu của mình để đồng bộ với bên gửi.
