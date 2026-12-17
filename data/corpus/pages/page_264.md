<!-- PAGE 264 | SOURCE page_264.png | ENGINE qwen_vl -->
# 5.3 Một số chuẩn phần mềm tích hợp hệ thống

*   Điều khiển khóa liên động: Một client yêu cầu server thực hiện một phép toán ứng dụng và thông báo kết quả cho client. PLC sử dụng các khối SEND và RCV để thực hiện vai trò client and server.

## Báo động

Một PLC có thể gửi các báo động tới các client khi một sự kiện xảy ra. Client có thể thông báo lại đã xác nhận tới bộ điều khiển. PLC sử dụng các khối chức năng ALARM và NOTIFY trong các chương trình ứng dụng để gửi các thông báo cần xác nhận và không cần xác nhận.

## Quản lý các mối liên kết

Các chương trình ứng dụng trong PLC sử dụng khối CONNECT để quản lý các mối liên kết.

### 5.3.2 OPC (OLE for Process Control)

#### Giới thiệu chung

Tiền bộ của các hệ thống bus trường cùng với sự phổ biến của các thiết bị cận trường thông minh là hai yếu tố quyết định tới sự chuyển hướng sang cấu trúc phân tán trong các giải pháp tự động hóa. Sự phân tán này tạo một mạng lưới nhiều ưu thế so với cấu trúc xử lý thông tin tập trung cố định, như độ tin cậy và tính linh hoạt của hệ thống, nhưng mặt khác cũng tạo ra hàng loạt thách thức mới cho giới sản xuất cũng như cho người sử dụng. Một trong những vấn đề thường gặp phải là việc tích hợp hệ thống. Tích hợp theo chiều ngang đòi hỏi khả năng tương tác giữa các thiết bị tự động hóa của nhiều nhà sản xuất khác nhau. Bên cạnh đó, tích hợp theo chiều dọc đòi hỏi khả năng kết nối giữa các ứng dụng cơ sở như đo lường, điều khiển với các ứng dụng cao cấp hơn như điều khiển giám sát và thu thập dữ liệu (supervisory control and data acquisition, SCADA), giao diện người-máy (human-machine interface, HMI) và hệ thống điều hành sản xuất (manufacturing execution system, MES). Việc sử dụng một chuẩn giao diện vì vậy trở thành một điều kiện tiên quyết. Tiêu biểu cho hướng đi này là chuẩn OPC, được chấp nhận rộng rãi trong các ứng dụng tự động hóa quá trình công nghiệp.

Dựa trên mô hình đối tượng thành phần (D)COM của hãng Microsoft, OPC định nghĩa thêm một số giao diện cho khai thác dữ liệu từ các quá trình kỹ thuật, tạo cơ sở cho việc xây dựng các ứng dụng điều khiển phản
