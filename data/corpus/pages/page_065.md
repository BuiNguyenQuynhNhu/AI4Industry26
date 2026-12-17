<!-- PAGE 65 | SOURCE page_065.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.4.5 Giao thức IP

Dùng ở chính lớp này, như cái tên của nó hàm ý. Giao thức IP được thực hiện không những ở các thiết bị đầu cuối, mà còn ở các bộ router. Một router chính là một thiết bị xử lý giao thức dùng để liên kết hai mạng, có chức năng chuyển giao dữ liệu từ một mạng này sang một mạng khác, trong đó có cả nhiệm vụ tìm đường đi tối ưu.

### Lớp truy nhập mạng

Lớp truy nhập mạng liên quan tới việc trao đổi dữ liệu giữa hai trạm thiết bị trong cùng một mạng. Các chức năng bao gồm việc kiểm soát truy nhập môi trường truyền dẫn, kiểm lỗi và lưu thông dữ liệu, giống như lớp liên kết dữ liệu trong mô hình OSI.

### Lớp vật lý

Giống như trong mô hình OSI, lớp vật lý đề cập tới giao diện vật lý giữa một thiết bị truyền dữ liệu (ví dụ máy tính PC, PLC) với môi trường truyền dẫn hay mạng, trong đó có đặc tính tín hiệu, chế độ truyền, tốc độ truyền và cấu trúc cơ học các phích cắm/giắc cắm.

So sánh giữa TCP/IP và OSI là một ví dụ làm sáng tỏ bản chất và ý nghĩa thật sự của mô hình qui chiếu OSI. Trong thực tế không có một giao thức nào được gọi là giao thức OSI, cũng không có dịch vụ nào được gọi là dịch vụ OSI. Ta chỉ có thể sắp xếp giao thức nào, dịch vụ nào thuộc lớp nào hay tương đương với lớp nào trong mô hình qui chiếu này.

## 2.4.6 Chuẩn MMS

Để làm rõ hơn về các dịch vụ truyền thông, mục này giới thiệu về MMS (Manufacting Message Specification), một chuẩn quốc tế cho việc xây dựng lớp ứng dụng theo mô hình qui chiếu OSI. Chuẩn này có ý nghĩa đặc biệt trong các hệ thống truyền thông công nghiệp. Về cơ bản, MMS qui định một tập hợp các dịch vụ chuẩn cho việc trao đổi dữ liệu thời gian thực cũng như thông tin điều khiển giám sát. Các dịch vụ này cũng như các giao thức tương ứng được chuẩn hóa trong ISO/IEC 9506.

MMS có xuất xứ từ MAP (Manufacting Automation Protocol), một giao thức do hãng General Motors khởi xướng phát triển vào đầu những năm 80. Mặc dù MAP không trở thành giao thức truyền thông thống nhất cho công nghiệp tự động hóa, nó đã tác động có tính chất định hướng tới các phát triển sau này. Trên cơ sở của MAP, các dịch vụ truyền thông đã được định nghĩa trong MMS tạo cơ sở quan trọng trong việc xây dựng lớp
