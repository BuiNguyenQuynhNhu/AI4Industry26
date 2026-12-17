<!-- PAGE 76 | SOURCE page_076.png | ENGINE qwen_vl -->
# Chương 2.5 Truy nhập bus

## Mục 2.5.1 Token Passing

### Tiểu mục 2.5.1.1 Nguyên lý hoạt động của Token Passing

Một trạm đang giữ token không những được quyền gửi thông tin đi, mà còn có thể có vai trò kiểm soát sự hoạt động một số trạm khác, ví dụ kiểm tra xem có trạm nào xảy ra sự cố hay không. Các trạm không có token cũng có khả năng tham gia kiểm soát, ví dụ như sau một thời gian nhất định mà token không được đưa tiếp, có thể do trạm đang giữ token có vấn đề. Trong trường hợp đó, một trạm sẽ có chức năng tạo một token mới. Chính vì vậy, Token Passing được xếp vào phương pháp kiểm soát phân tán. Trình tự cũng như thời gian được quyền giữ token, thời gian phản ứng và chu kỳ bus tối đa có thể tính toán trước, do vậy phương pháp truy nhập này cũng được coi là có tính tiền định.

Trong thời gian xác lập cấu hình, các trạm có thể dự tính về thời gian dùng token của mình, từ đó đi tới thỏa thuận một chu kỳ bus thích hợp để tất cả các trạm đều có quyền tham gia gửi thông tin và kiểm soát hoạt động truyền thông của mạng. Việc kiểm soát bao gồm các công việc sau:

*   **Giám sát token:** Nếu do một lỗi nào đó mà token bị mất hoặc giả bị, cần phải thông báo xóa các token cũ và tạo một token mới.
*   **Khởi tạo token:** Sau khi khởi động một trạm được chỉ định có trách nhiệm tạo một token mới.
*   **Tách trạm ra khỏi mạch vòng logic:** Một trạm có sự cố phải được phát hiện và tách ra khỏi trình tự được nhận token.
*   **Bổ sung trạm mới:** Một trạm mới được kết nối mạng, một trạm cũ được thay thế hoặc đưa trở lại sử dụng phải được bổ sung vào mạch vòng logic để có quyền nhận token.

Token Passing cũng có thể sử dụng kết hợp với phương pháp chủ/tớ, trong đó mỗi trạm có quyền giữ token là một trạm chủ, hay còn được gọi là trạm tích cực. Phương pháp kết hợp này còn được gọi là nhiều chủ (Multi-Master), tiêu biểu trong hệ PROFIBUS. Các trạm chủ này có thể là các bộ điều khiển hoặc các máy tính lập trình, còn các trạm tớ (trạm không tích cực) là các thiết bị vào/ra phân tán, các thiết bị trường thông minh. Mỗi trạm chủ quản lý quyền truy nhập của một số trạm tớ trực thuộc, trong khi giữa các trạm chủ thì quyền truy nhập bus được phân chia theo cách chuyển token. Tuy nhiên, một trạm đóng vai trò là chủ ở đây không bắt buộc phải có các trạm tớ trực thuộc.
