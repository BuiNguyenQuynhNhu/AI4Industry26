<!-- PAGE 69 | SOURCE page_069.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.5 Truy nhập bus

### 2.5.1 Đặt vấn đề

Trong các hệ thống mạng truyền thông công nghiệp thì các hệ thống có cấu trúc dạng bus, hay các **hệ thống bus** đóng vai trò quan trọng nhất vì những lý do sau:

*   Chi phí ít cho dây dẫn
*   Dễ thực hiện lắp đặt
*   Linh hoạt
*   Thích hợp cho việc truyền dẫn trong phạm vi khoảng cách vừa và nhỏ.

Trong một mạng có cấu trúc bus, các thành viên phải chia nhau thời gian sử dụng đường dẫn. Để tránh sự xung đột về tín hiệu gây ra sai lệnh về thông tin, ở mỗi thời điểm trên một đường dẫn chỉ duy nhất một điện tín được phép truyền đi. Chính vì vậy mạng phải được điều khiển sao cho tại một thời điểm nhất định thì chỉ một thành viên trong mạng được gửi thông tin đi. Còn số lượng thành viên trong mạng muốn nhận thông tin thì không hạn chế. Một trong những vấn đề quan trọng hàng đầu ảnh hưởng tới chất lượng của mỗi hệ thống bus là phương pháp phân chia thời gian gửi thông tin trên đường dẫn hay phương pháp truy nhập bus.

Lưu ý rằng, ở một số cấu trúc khác không phải dạng bus, vấn đề xung đột tín hiệu cũng có thể xảy ra, tuy không hiển nhiên như ở cấu trúc bus. Ví dụ đối với cấu trúc mạch vòng, mỗi trạm không phải bao giờ cũng có khả năng không chế hoàn toàn tín hiệu đi qua nó. Hay ở cấu trúc hình sao, có thể trạm trung tâm không có vai trò chủ động, mà chỉ là bộ chia tín hiệu nên khả năng gây xung đột không thể tránh khỏi. Trong các cấu trúc này ta vẫn cần một biện pháp phân chia quyền truy nhập, tuy có thể đơn giản hơn so với ở cấu trúc bus. Chính vì thế, khái niệm truy nhập môi trường cũng được dùng thay cho truy nhập bus. Tuy nhiên, giống như cách dùng khái niệm chung "bus trường" không chỉ dừng lại ở các hệ thống có cấu trúc bus, "truy nhập bus" cũng thường được dùng như một khái niệm chung.

Phương pháp truy nhập bus là một trong những vấn đề cơ bản đối với các hệ thống bus, bởi mỗi phương pháp có những ảnh hưởng khác nhau tới các tính năng kỹ thuật của hệ thống. Cụ thể, ta phải quan tâm tới it
