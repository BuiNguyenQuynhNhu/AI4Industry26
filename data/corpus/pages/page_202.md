<!-- PAGE 202 | SOURCE page_202.png | ENGINE qwen_vl -->
# 4.4 Modbus

gian tối đa cho phép giữa hai ký tự trong một thông báo là một giây. Nếu vượt quá giá trị này, bên nhận sẽ coi là lỗi.

Khung ASCII sử dụng phương pháp LRC (Longitudinal Redundancy Check) để cho việc kiểm lỗi. Chi tiết về phương pháp này sẽ được mô tả trong chương mục tiếp theo (Bảo toàn dữ liệu).

## Khung RTU

Trong chế độ RTU, một thông báo bắt đầu với một khoảng trống yên lặng tối thiểu là 3.5 thời gian ký tự. Thực tế, người ta chọn thời gian đó bằng một số nguyên lần thời gian ký tự, như được biểu thị bằng dãy (- - - -) trên Hình 4.18. Ở đầu tiên được truyền sẽ là 8 bit địa chỉ, sau đó đến 8 bit mã hàm, một số byte tùy ý dữ liệu và cuối cùng là thông tin kiểm lỗi CRC. Sau khi truyền ký tự cuối của mã CRC, khung thông báo cũng phải được kết thúc bằng một khoảng trống yên lặng tối thiểu là 3.5 thời gian ký tự, trước khi bắt đầu một thông báo mới. Thực chất, khoảng trống kết thúc của một thông báo cũng có thể chính là phần khởi đầu bất buộc của thông báo tiếp theo.

| Khởi đầu | Địa chỉ | Mã hàm | Dữ liệu | Mã CRC | Kết thúc |
| :--- | :--- | :--- | :--- | :--- | :--- |
| (- - - -) | 8 bit | 8 bit | n x 8 bit | 16 bit | (- - - -) |

Hình 4.18: Khung thông báo Modbus chế độ RTU

Khác với chế độ ASCII, toàn bộ khung thông báo RTU phải được truyền thành một dòng liên tục. Nếu một khoảng trống yên lặng lớn hơn 1.5 thời gian ký tự xuất hiện trước khi truyền xong toàn bộ khung, thiết bị nhận sẽ hủy bỏ thông báo chưa đầy đủ đó và cho rằng byte tiếp theo sẽ là địa chỉ của một thông báo mới.

### Địa chỉ

Phần địa chỉ trong một khung thông bao gồm hai ký tự (ASCII) hoặc tám bit (RTU). Các giá trị địa chỉ hợp lệ nằm trong khoảng 0-247, trong đó địa chỉ 0 dành riêng cho các thông báo gửi đồng loạt tới tất cả các trạm tổ. Nếu Modbus được sử dụng trên một mạng khác, có thể phương thức gửi đồng loạt không được hỗ trợ, hoặc được thay thế bằng một phương pháp khác. Ví dụ, Modbus Plus sử dụng một cơ sở dữ liệu toàn cục, được cập nhật trong mỗi chu kỳ quay vòng token.
