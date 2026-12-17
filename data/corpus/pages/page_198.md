<!-- PAGE 198 | SOURCE page_198.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì trong hình ảnh bạn cung cấp là **trang 183** của tài liệu, chứ không phải **trang 198**.

Để tuân thủ nghiêm ngặt quy tắc "KHÔNG tự bịa nội dung" và "GIỮ CHÍNH XÁC", tôi chỉ có thể chuyển đổi nội dung có sẵn trong hình ảnh hiện tại (trang 183) như sau:

```markdown
# 4.4 Modbus

Một trạm chủ có thể gửi thông báo yêu cầu tới riêng một trạm tổ nhất định, hoặc gửi thông báo đồng loạt (broadcast) tới tất cả các trạm tổ. Chỉ trong trường hợp nhận được yêu cầu riêng, các trạm tổ mới gửi thông báo đáp ứng trả lại trạm chủ. Trong một thông báo yêu cầu có chứa địa chỉ trạm nhận, mã hàm dịch vụ bên nhận cần thực hiện, dữ liệu đi kèm và thông tin kiểm lỗi.

## Modbus trên các mạng khác

Với một số mạng như Modbus Plus và MAP sử dụng Modbus là giao thức cho lớp ứng dụng, các thiết bị có thể giao tiếp theo cơ chế riêng của mạng đó. Ví dụ trong giao tiếp tay đôi (Peer-to-Peer), mỗi bộ điều khiển có thể đóng vai trò là chủ hoặc tớ trong các lần giao dịch (một chu kỳ yêu cầu-dáp ứng) khác nhau. Một trạm có thể cùng một lúc có quan hệ logic với nhiều đối tác, vì vậy nó có thể đồng thời đóng vai trò là chủ và tớ trong các giao dịch khác nhau.

Nhìn nhận ở mức giao tiếp thông báo, giao thức Modbus vẫn tuân theo nguyên tắc chủ/tớ mặc dù phương pháp giao tiếp mạng cấp thấp có thể là tay đôi. Khi một bộ điều khiển gửi một yêu cầu thông báo thì nó đóng vai trò là chủ và chờ đợi đáp ứng từ một thiết bị tớ. Ngược lại, một bộ điều khiển sẽ đóng vai trò là tớ nếu nó nhận được thông báo yêu cầu từ một trạm khác và phải gửi trả lại đáp ứng.

### Chu trình yêu cầu-dáp ứng

Giao thức Modbus định nghĩa khuôn dạng của thông báo yêu cầu cũng như của thông báo đáp ứng, như được minh họa trên Hình 4.16.

Một thông báo yêu cầu bao gồm các phần sau:

*   Địa chỉ trạm nhận yêu cầu (0-247), trong đó 0 là địa chỉ gửi đồng loạt.
*   Mã hàm gọi chỉ thị hành động trạm tổ cần thực hiện theo yêu cầu. Ví dụ, mã hàm 03 yêu cầu trạm tổ đọc nội dung các thanh ghi lưu dữ và trả lại kết quả.
*   Dữ liệu chứa các thông tin bổ sung mà trạm tổ cần cho việc thực hiện hàm được gọi. Trong trường hợp đọc thanh ghi, dữ liệu này chỉ rõ thanh ghi đầu tiên và số lượng các thanh ghi cần đọc.
*   Thông tin kiểm lỗi giúp trạm tổ kiểm tra độ vẹn toàn của nội dung thông báo nhận được.
```
