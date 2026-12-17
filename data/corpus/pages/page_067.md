<!-- PAGE 67 | SOURCE page_067.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Numeric Control (phần 4), Programmable Controller (phần 5) và Process Control (phần 6).

Một trong những điểm đặc trưng của MMS là mô hình đối tượng VMD. Trên quan điểm hướng đối tượng, mô hình VMD cho phép các thiết bị đóng vai trò một server, cung cấp các dịch vụ cho các client thông qua các đối tượng ảo. Các đối tượng ảo này đại diện cho những đối tượng khác nhau trong một hệ thống kỹ thuật, trong đó có cả các biến, chương trình, sự kiện, v.v... Mỗi chương trình ứng dụng có thể đồng thời đóng vai trò server và client. Mô hình VMD định nghĩa các đối tượng sau:

*   **VMD:** Bản thân VMD được coi là một đối tượng hợp thành từ các đối tượng khác, đại diện cho toàn bộ mạng thiết bị.
*   **Domain:** Đại diện một phần nhỏ có liên kết trong một VMD, ví dụ phần nhỏ cho một chương trình có thể nạp xuống (download) và nạp lên (upload) được.
*   **Program Invocation:** Một chương trình chạy trong bộ nhớ chính được hợp thành bởi một hoặc nhiều domain.
*   **Variable:** Một biến dữ liệu có kiểu (ví dụ số nguyên, số thực dấu phẩy động, mảng).
*   **Kiểu:** Mô tả cấu trúc và ý nghĩa của dữ liệu chứa trong một biến.
*   **Named Variable List:** Một danh sách nhiều biến có tên.
*   **Semaphore:** Một đối tượng dùng để kiểm soát việc truy nhập cạnh tranh một tài nguyên chung (ví dụ bộ nhớ, CPU, cổng vào/ra).
*   **Operator Station:** Một trạm có màn hình và bàn phím dùng cho thao tác viên vận hành quá trình.
*   **Event Condition:** Một đối tượng đại diện cho trạng thái của một sự kiện.
*   **Event Action:** Một đối tượng đại diện hành động được thực hiện khi trạng thái của một sự kiện thay đổi.
*   **Event Enrollment:** Một đối tượng đại diện cho một chương trình ứng dụng mạng được thông báo khi khi trạng thái của một sự kiện thay đổi.
*   **Journal:** Một đối tượng ghi lại diễn biến của các sự kiện và biến theo thời gian.
*   **File:** Một file trong một trạm server.
*   **Transaction:** Đại diện một yêu cầu dịch vụ MMS riêng biệt.
