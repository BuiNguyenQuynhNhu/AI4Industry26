<!-- PAGE 201 | SOURCE page_201.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.4 Cấu trúc bus Modbus

### 4.4.1 Giới thiệu chung

Bus Modbus là một giao thức truyền thông được phát triển bởi Modicon (nay là Schneider Electric) vào năm 1979. Giao thức này ban đầu được sử dụng trong các nhà máy điện để giám sát và điều khiển các thiết bị điện. Sau đó, nó đã được mở rộng và áp dụng cho nhiều ứng dụng khác nhau trong công nghiệp, bao gồm cả các hệ thống SCADA và các mạng IoT.

Bus Modbus hoạt động dựa trên nguyên lý master-slave. Trong đó, master là thiết bị chủ động, có khả năng khởi tạo các cuộc gọi đến các thiết bị slave. Slave là thiết bị thụ động, chỉ phản hồi lại khi nhận được lệnh từ master.

Một đặc điểm quan trọng của Bus Modbus là tính đơn giản và dễ dàng triển khai. Giao thức này sử dụng các tín hiệu điện áp đơn giản (thường là 24V DC) và không yêu cầu các bộ chuyển đổi phức tạp như các giao thức khác. Điều này giúp giảm chi phí triển khai và bảo trì.

Ngoài ra, Bus Modbus còn có ưu điểm về khả năng tương thích cao với các thiết bị hiện có. Nhiều nhà sản xuất đã tích hợp giao thức Modbus vào các sản phẩm của họ, giúp việc kết nối các thiết bị trở nên dễ dàng hơn.

Tuy nhiên, Bus Modbus cũng có một số hạn chế. Ví dụ, tốc độ truyền thông của Bus Modbus thường thấp so với các giao thức hiện đại. Ngoài ra, Bus Modbus cũng dễ bị nhiễu và mất dữ liệu nếu không được triển khai đúng cách.

Để khắc phục những hạn chế này, các phiên bản nâng cấp của Bus Modbus đã được phát triển, chẳng hạn như Modbus TCP/IP và Modbus RTU. Các phiên bản này cải thiện đáng kể tốc độ truyền thông và khả năng chống nhiễu của Bus Modbus.

### 4.4.2 Các chế độ truyền thông

Bus Modbus hỗ trợ hai chế độ truyền thông chính: ASCII và RTU.

#### Chế độ ASCII

Chế độ ASCII sử dụng các ký tự ASCII để truyền tải dữ liệu. Mỗi byte dữ liệu được mã hóa thành hai ký tự ASCII. Ví dụ, giá trị thập phân 0x01 sẽ được mã hóa thành ký tự 'SOH' (Start of Header) và 'STX' (Start of Text).

Chế độ ASCII có ưu điểm là dễ đọc và dễ hiểu cho con người. Tuy nhiên, chế độ này cũng có nhược điểm là tốc độ truyền thông chậm do phải mã hóa và giải mã dữ liệu.

#### Chế độ RTU

Chế độ RTU (Remote Terminal Unit) sử dụng các tín hiệu điện áp để truyền tải dữ liệu. Mỗi byte dữ liệu được mã hóa thành một chuỗi tín hiệu điện áp. Ví dụ, giá trị thập phân 0x01 sẽ được mã hóa thành chuỗi tín hiệu điện áp tương ứng.

Chế độ RTU có ưu điểm là tốc độ truyền thông nhanh và ít bị nhiễu. Tuy nhiên, chế độ này cũng có nhược điểm là khó đọc và khó hiểu cho con người.

### 4.4.3 Cấu trúc khung dữ liệu

Khung dữ liệu của Bus Modbus bao gồm các phần sau:

*   **Địa chỉ:** Phần này chứa địa chỉ của thiết bị slave mà master muốn gửi dữ liệu.
*   **Mã chức năng:** Phần này chứa mã chức năng của lệnh mà master muốn thực hiện.
*   **Dữ liệu:** Phần này chứa dữ liệu mà master muốn gửi đến thiết bị slave.
*   **Kiểm tra lỗi:** Phần này chứa thông tin kiểm tra lỗi để đảm bảo dữ liệu được truyền tải chính xác.

Cấu trúc khung dữ liệu của Bus Modbus được minh họa trong Hình 4.1.

**Hình 4.1: Cấu trúc khung dữ liệu của Bus Modbus**

```mermaid
graph TD
    A[Khung dữ liệu] --> B[Địa chỉ]
    A --> C[Mã chức năng]
    A --> D[Dữ liệu]
    A --> E[Kiểm tra lỗi]
```

### 4.4.4 Các lệnh phổ biến

Bus Modbus hỗ trợ nhiều lệnh khác nhau để thực hiện các tác vụ khác nhau. Một số lệnh phổ biến bao gồm:

*   **Lệnh đọc giữ:** Lệnh này được sử dụng để đọc các giá trị giữ của thiết bị slave.
*   **Lệnh viết giữ:** Lệnh này được sử dụng để ghi các giá trị giữ của thiết bị slave.
*   **Lệnh đọc cuộn:** Lệnh này được sử dụng để đọc các giá trị cuộn của thiết bị slave.
*   **Lệnh viết cuộn:** Lệnh này được sử
