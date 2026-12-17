<!-- PAGE 1 | SOURCE page_001.png | ENGINE qwen_vl -->
# CHƯƠNG 1: MẠNG TRUYỀN THÔNG CÔNG NGHIỆP

## 1.1. Khái niệm cơ bản về mạng truyền thông công nghiệp

Mạng truyền thông công nghiệp (Industrial Communication Network) là hệ thống liên kết các thiết bị điều khiển, cảm biến, máy tính lập trình được (PLC, PC), và các thiết bị ngoại vi khác trong một nhà xưởng hoặc khu vực sản xuất để thực hiện việc thu thập, xử lý, lưu trữ và truyền tải dữ liệu giữa các thành phần.

Các đặc điểm nổi bật của mạng truyền thông công nghiệp bao gồm:
*   **Độ tin cậy cao:** Phải hoạt động ổn định trong môi trường khắc nghiệt, chịu được nhiễu điện từ, rung động và va đập cơ học.
*   **Thời gian thực (Real-time):** Khả năng đáp ứng yêu cầu thời gian xử lý và truyền dẫn dữ liệu với độ trễ cực thấp và ổn định.
*   **Tính tương thích:** Hỗ trợ giao thức đa dạng, dễ dàng tích hợp vào hệ thống SCADA, MES, ERP.
*   **Chi phí hợp lý:** Phù hợp với ngân sách đầu tư cho các dự án công nghiệp.

### Bảng 1.1: So sánh các loại mạng truyền thông công nghiệp phổ biến

| Tiêu chí | RS-485 | PROFIBUS-DP | AS-i | EtherNet/IP |
| :--- | :--- | :--- | :--- | :--- |
| **Giao diện vật lý** | RS-422/RS-485 | CAN Bus (CANopen) | AS-i (ISO 11977) | Ethernet (TCP/IP) |
| **Tốc độ tối đa** | ~10 Mbps | 125 kbps - 12 Mbps | 1 Mbps | 100 Mbps - 1 Gbps |
| **Khoảng cách** | 1200 m | 1 km | 100 m | 100 m |
| **Định dạng dữ liệu** | ASCII, Hex | Cyclic, Non-cyclic | Binary (Byte-oriented) | TCP/IP, UDP |
| **Ứng dụng chủ yếu** | Cảm biến, Actuator | Điều khiển động cơ, PLC | Cảm biến, Actuator | Điều khiển tổng thể, SCADA |
| **Tính tương thích** | Cao | Trung bình | Rất cao | Rất cao |
| **Chi phí** | Thấp | Trung bình | Cao | Trung bình |

```markdown
[TABLE:p001_t1 | img:page_001.png]
```

## 1.2. Các giao thức truyền thông phổ biến

Hiện nay, thị trường mạng truyền thông công nghiệp đang tồn tại song song nhiều giao thức khác nhau, mỗi loại phục vụ cho một nhu cầu cụ thể. Dưới đây là phân tích chi tiết về các giao thức tiêu biểu:

### 1.2.1. Giao thức RS-485

Giao thức RS-485 là tiêu chuẩn vật lý phổ biến nhất cho các hệ thống truyền thông công nghiệp, thường được sử dụng kết hợp với giao thức truyền dữ liệu như Modbus RTU.

*   **Nguyên lý hoạt động:** Sử dụng cặp dây đôi (differential signaling) để truyền tín hiệu, giúp chống nhiễu tốt hơn so với tín hiệu đơn chiều.
*   **Địa chỉ:** Sử dụng địa chỉ vật lý (Addressing) dựa trên điện áp logic (Logic Level) hoặc dòng điện (Current Loop).
*   **Ưu điểm:** Đơn giản, rẻ tiền, khả năng mở rộng lớn, phù hợp cho các ứng dụng cảm biến và actuator.
*   **Nhược điểm:** Tốc độ truyền chậm, khó tích hợp với các hệ thống hiện đại như SCADA, MES.

### 1.2.2. Giao thức PROFIBUS-DP

PROFIBUS-DP (Decentralized Peripherals) là giao thức truyền thông công nghiệp được phát triển bởi tổ chức PROFI, chuyên dùng cho các hệ thống điều khiển công nghiệp.

*   **Đặc điểm:** Có hai chế độ truyền: Cyclic (chu kỳ cố định) và Non-cyclic (không chu kỳ). Chế độ Cyclic đảm bảo độ trễ thấp, phù hợp cho điều khiển động cơ.
*   **Địa chỉ:** Sử dụng địa chỉ logic (Logical Addressing) từ 0 đến 127.
*   **Ưu điểm:** Độ tin cậy cao, hỗ trợ nhiều loại thiết bị, tích hợp tốt với hệ thống SCADA, MES.
*   **Nhược điểm:** Chi phí cao, phức tạp khi triển khai.

### 1.2.3. Giao thức AS-i

AS-i (Actuator Sensor Interface) là giao thức truyền thông công nghiệp được phát triển bởi tổ chức ISO/IEC JTC 1/SC 37W/G10, chuyên dùng cho các hệ thống điều khiển công nghiệp.

*   **Đặc điểm:** Sử dụng giao diện vật lý AS-i (ISO 11977), hỗ trợ cả chế độ Cyclic và Non-cyclic.
*   **Địa chỉ:** Sử dụng địa chỉ logic (Logical Addressing) từ 0 đến 127.
*   **Ưu điểm:** Độ tin cậy cao, hỗ trợ nhiều loại thiết bị, tích hợp tốt với hệ thống SCADA, MES.
*   **Nhược điểm:** Chi phí cao, phức tạp khi triển khai.

### 1.2.4. Giao thức EtherNet/IP

EtherNet/IP là giao thức truyền thông công nghiệp được phát triển bởi tổ chức ODVA, chuyên dùng cho các hệ thống điều khiển công nghiệp.

*   **Đặc điểm:** Sử dụng giao diện vật lý Ethernet (IEEE 802.3), hỗ trợ cả chế độ Cyclic và Non-cyclic.
*   **Địa chỉ:** Sử dụng địa chỉ IP (IP Addressing).
*   **Ưu điểm:** Độ tin cậy cao, hỗ trợ nhiều loại thiết bị, tích hợp tốt với hệ thống SCADA, MES.
*   **Nhược điểm:** Chi phí cao, phức tạp khi triển khai.

## 1.3. Yêu cầu kỹ thuật đối với mạng truyền thông công nghiệp

Để đảm bảo sự vận hành ổn định và hiệu quả của hệ thống truyền thông công nghiệp, cần phải tuân thủ các yêu cầu kỹ thuật sau:

*   **Độ tin cậy:** Hệ thống phải hoạt động ổn định trong môi trường khắc nghiệt, chịu được nhiễu điện từ, rung động và va đập cơ học.
*   **Thời gian thực:** Khả năng đáp ứng yêu cầu thời gian xử lý và truyền dẫn dữ liệu với độ trễ cực thấp và ổn định.
*   **Tính tương thích:** Hỗ trợ giao thức đa dạng, dễ dàng tích hợp vào hệ thống SCADA, MES, ERP.
*   **Chi phí hợp lý:** Phù hợp với ngân sách đầu tư cho các dự án công nghiệp.

### Bảng 1.2: Yêu cầu kỹ thuật đối với mạng truyền thông công nghiệp

| Tiêu chí | Yêu cầu | Ghi chú |
| :--- | :--- | :--- |
| **Độ tin cậy** | Hoạt động ổn định |
