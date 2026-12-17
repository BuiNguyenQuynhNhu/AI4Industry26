<!-- PAGE 179 | SOURCE page_179.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì trong hình ảnh bạn cung cấp là **trang 164** của tài liệu, chứ không phải trang 179 như bạn đã yêu cầu.

Hơn nữa, dựa trên nội dung hiển thị trong hình ảnh (trang 164), đây là một đoạn văn bản thuần túy về lý thuyết mạng CAN (không chứa bảng biểu, công thức toán học phức tạp, hình vẽ sơ đồ hay khung dữ liệu cần chuyển đổi đặc biệt). Do đó, kết quả xử lý sẽ chỉ là văn bản Markdown được định dạng lại để dễ đọc hơn.

Dưới đây là nội dung đã được số hóa từ hình ảnh bạn cung cấp:

```markdown
# Chương 4: Các hệ thống bus tiêu biểu

trạm CAN không cần biết thông tin cấu hình hệ thống (ví dụ địa chỉ trạm), nên việc bổ sung hay bỏ đi một trạm trong mạng không đòi hỏi bất cứ một sự thay đổi nào về phần cứng hay phần mềm ở các trạm khác. Trong một mạng CAN, có thể chắc chắn rằng một thông báo hoặc được tắt cả các trạm quan tâm tiếp nhận đồng thời, hoặc không được trạm nào tiếp nhận. Tính nhất quán dữ liệu được đảm bảo qua các phương pháp gửi đồng loạt và xử lý lỗi.

## 4.2.4 Cấu trúc bức điện

Hầu hết các hệ thống bus đều sử dụng phương pháp định địa chỉ theo trạm. Để có thể thực hiện giao tiếp, mỗi thành viên tham gia mạng nhận được một địa chỉ riêng biệt, đặt trực tiếp qua phần cứng hoặc bằng công cụ phần mềm. Khác biệt với phương pháp thông dụng này, CAN sử dụng phương pháp định địa chỉ cho theo đối tượng. Các đối tượng được hiểu ở đây là đại diện cho các thông báo mang dữ liệu quan tâm như giá trị đo, giá trị điều khiển và thông tin trạng thái.

Mỗi đối tượng thông báo có một tên riêng biệt, hay nói cách khác là một căn cước (IDENTIFIER), được sử dụng để truy cập trên bus. Mỗi bức điện sẽ có một ô chứa căn cước của đối tượng với chiều dài 11 bit (dạng khung chuẩn theo CAN2.0A, Standard Frames) hoặc 29 bit (dạng khung mở rộng theo CAN2.0B, Extended Frames).

CAN định nghĩa 4 kiểu bức điện sau:

*   Khung dữ liệu (DATA FRAME) mang dữ liệu từ một trạm truyền tới các trạm nhận.
*   Khung yêu cầu dữ liệu (REMOTE FRAME) được gửi từ một trạm yêu cầu truyền khung dữ liệu với cùng mã căn cước.
*   Khung lỗi (ERROR FRAME) được gửi từ bất kỳ trạm nào phát hiện lỗi bus.
*   Khung quá tải (OVERLOAD FRAME) được sử dụng nhằm tạo một khoảng cách thời gian bổ sung giữa hai khung dữ liệu hoặc yêu cầu dữ liệu trong trường hợp một trạm bị quá tải.

Các khung dữ liệu và yêu cầu dữ liệu có thể sử dụng ở cả dạng khung chuẩn và dạng khung mở rộng. Giữa hai khung dữ liệu hoặc yêu cầu dữ liệu cần một khoảng cách ít nhất là 3 bit lặn để phân biệt, được gọi là
```
