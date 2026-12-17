<!-- PAGE 180 | SOURCE page_180.png | ENGINE qwen_vl -->
# 4.2 CAN

## INTERFRAME SPACE

Trong trường hợp quá tải, khoảng cách này sẽ lớn hơn bình thường.

### Khung dữ liệu / yêu cầu dữ liệu

Mỗi khung dữ liệu có thể mang từ 0 tới 8 Byte dữ liệu sử dụng. Chuẩn CAN không qui định giao thức và các dịch vụ trên lớp 2, do đó việc diễn giải vùng dữ liệu này như thế nào thuộc toàn quyền người sử dụng. Các bức điện nhỏ có thể không thích hợp với một số lĩnh vực ứng dụng nhất định, nhưng tạo lợi thế về tính năng thời gian thực. Cụ thể, tình trạng một thành viên chiếm giữ bus trong một thời gian dài nhờ vậy sẽ không xảy ra.

<!-- (Image of Figure 4.11) -->
**Hình 4.11:** Cấu trúc khung dữ liệu ở CAN

Cấu trúc khung dữ liệu ở CAN được mô tả trên Hình 4.11. Khung yêu cầu dữ liệu cũng có cấu trúc tương tự như khung dữ liệu, nhưng không mang dữ liệu và khác với khung dữ liệu ở bit cuối của ô phần xử lý.

*   Khởi đầu khung là một bit trội và đánh dấu khởi đầu của một khung dữ liệu hoặc khung yêu cầu dữ liệu. Tất cả các trạm sẽ phải đồng bộ hóa vào sự khởi đầu này.
*   Ô phần xử lý được sử dụng là mức ưu tiên của bức điện, quyết định quyền truy nhập bus khi có nhiều thông báo được gửi đi đồng thời. Ở phần xử lý có chiều dài 12 bit đối với dạng khung chuẩn và 32 bit đối với dạng khung mở rộng, trong đó mã cần cước dài 11. hoặc 29 bit. Bit cuối cùng của ô phần xử lý được gọi là bit RTR (Remote

Khoảng cách giữa 2 khung hoặc khung quá tải
(Interframe Space / Overload Frame)

| Số bit | 1 | 12 hoặc 32 | 6 | 0...64 | 15 | 1 | 1 | 1 | 7 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Tên** | Khởi đầu khung<br>(Start of Frame) | Phân xử<br>(Arbitration Field) | Điều khiển<br>(Control Field) | Dữ liệu<br>(Data Field) | Kiểm soát lỗi CRC<br>(15 bit CRC sequence,<br>1 bit CRC delimiter) | Xác nhận ACK<br>(1 bit ACK slot,<br>1 bit ACK delimiter) | Kết thúc khung<br>(End of Frame) |

<!-- (Image of Figure 4.11) -->
**Hình 4.11:** Cấu trúc khung dữ liệu ở CAN
