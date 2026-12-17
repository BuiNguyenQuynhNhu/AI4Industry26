<!-- PAGE 14 | SOURCE page_014.png | ENGINE qwen_vl -->
# Chương 3: Các giao thức truyền thông trong hệ thống mạng

## Mục 3.1: Giới thiệu về các giao thức truyền thông

Các giao thức truyền thông đóng vai trò quan trọng trong việc kết nối các thiết bị và hệ thống khác nhau. Chúng định nghĩa cách dữ liệu được truyền đi giữa các nút mạng, bao gồm cả định dạng, trình tự và phương thức kiểm soát lỗi. Trong bối cảnh công nghiệp, việc lựa chọn giao thức phù hợp là yếu tố then chốt để đảm bảo hiệu suất và độ tin cậy của hệ thống.

### Tiểu mục 3.1.1: Phân loại giao thức truyền thông

Giao thức truyền thông thường được phân loại dựa trên phạm vi ứng dụng và đặc điểm kỹ thuật:

| Loại giao thức | Phạm vi ứng dụng | Đặc điểm nổi bật | Ví dụ tiêu biểu |
| :--- | :--- | :--- | :--- |
| **Giao thức công nghiệp** | Hệ thống SCADA, PLC, Robot | Tốc độ cao, độ tin cậy cao, hỗ trợ thời gian thực | PROFIBUS, PROFINET, EtherCAT |
| **Giao thức công nghệ thông tin** | Mạng LAN/WAN, Internet | Tốc độ rất cao, chi phí thấp, dễ triển khai | TCP/IP, HTTP, MQTT |
| **Giao thức cảm biến** | Cảm biến, Thiết bị IoT | Tiêu thụ năng lượng thấp, hoạt động ở tốc độ thấp | Zigbee, LoRaWAN, NB-IoT |
| **Giao thức điều khiển** | Điều khiển công nghiệp, Tự động hóa | Hỗ trợ nhiều điểm, cấu hình linh hoạt | Modbus, CANopen, EtherNet/IP |

#### Hình 3.1: Sơ đồ phân loại các giao thức truyền thông trong hệ thống công nghiệp

```mermaid
graph TD
    A[Hệ Thống Công Nghiệp] --> B{Loại Giao Thức}
    B --> C[Giao Thức Công Nghiệp]
    B --> D[Giao Thức Công Nghệ Thông Tin]
    B --> E[Giao Thức Cảm Biến]
    B --> F[Giao Thức Điều Khiển]
    
    C --> C1[PROFIBUS]
    C --> C2[PROFINET]
    C --> C3[EtherCAT]
    
    D --> D1[TCP/IP]
    D --> D2[HTTP]
    D --> D3[MQTT]
    
    E --> E1[Zigbee]
    E --> E2[LoRaWAN]
    
    F --> F1[Modbus]
    F --> F2[CANopen]
    F --> F3[EtherNet/IP]
```

### Tiểu mục 3.1.2: Yêu cầu cơ bản khi lựa chọn giao thức

Khi triển khai một hệ thống truyền thông trong môi trường công nghiệp, cần cân nhắc các yếu tố sau:

*   **Độ tin cậy:** Khả năng duy trì kết nối ổn định trong điều kiện nhiễu điện từ và rung động cơ học.
*   **Tốc độ truyền dẫn:** Đáp ứng yêu cầu thời gian thực (real-time) của quá trình điều khiển.
*   **Khả năng mở rộng:** Dễ dàng thêm thiết bị mới vào hệ thống mà không làm giảm hiệu năng tổng thể.
*   **Chi phí triển khai:** Bao gồm chi phí phần cứng, phần mềm và nhân sự vận hành.
*   **Tính tương thích:** Khả năng hoạt động đồng bộ với các thiết bị từ các nhà sản xuất khác nhau.

#### Hình 3.2: So sánh các yêu cầu cơ bản khi lựa chọn giao thức truyền thông

| Yếu tố | Giao thức công nghiệp | Giao thức công nghệ thông tin | Giao thức cảm biến |
| :--- | :--- | :--- | :--- |
| Độ tin cậy | Rất cao | Trung bình | Thấp đến trung bình |
| Tốc độ truyền dẫn | Cao | Rất cao | Thấp |
| Chi phí triển khai | Cao | Thấp | Rất thấp |
| Khả năng mở rộng | Tốt | Tốt | Hạn chế |
| Tính tương thích | Khá tốt | Rất tốt | Khá tốt |

### Tiểu mục 3.1.3: Xu hướng phát triển giao thức truyền thông

Trong những năm gần đây, xu hướng phát triển của các giao thức truyền thông đang chuyển dịch mạnh mẽ theo hướng:

*   **Tiêu chuẩn hóa toàn cầu:** Giảm thiểu rào cản thương mại và tăng tính tương thích giữa các hệ thống.
*   **Hỗ trợ thời gian thực:** Nâng cao khả năng đáp ứng nhanh chóng cho các ứng dụng điều khiển.
*   **Tích hợp IoT:** Kết nối chặt chẽ hơn giữa thế giới vật lý và thế giới số.
*   **An ninh mạng:** Tăng cường các biện pháp bảo mật để chống lại các mối đe dọa ngày càng phức tạp.

#### Hình 3.3: Xu hướng phát triển của các giao thức truyền thông trong công nghiệp

```mermaid
timeline
    title Xu hướng phát triển của các giao thức truyền thông
    section Hiện tại
        Tiêu chuẩn hóa : Giảm rào cản thương mại
        Thời gian thực : Nâng cao khả năng đáp ứng
        Tích hợp IoT : Kết nối thế giới vật lý và số
        An ninh mạng : Bảo vệ khỏi mối đe dọa
    section Tương lai
        AI & ML : Tối ưu hóa tự động
        Edge Computing : Xử lý dữ liệu tại biên
        Blockchain : Quản lý chuỗi cung ứng an toàn
        Digital Twin : Mô phỏng ảo hoàn chỉnh
```

## Mục 3.2: Các giao thức truyền thông phổ biến trong công nghiệp

### Tiểu mục 3.2.1: Giao thức PROFIBUS

PROFIBUS là một trong những giao thức truyền thông phổ biến nhất trong công nghiệp, được phát triển bởi hiệp hội PROFI. Giao thức này hỗ trợ cả hai phương thức truyền dẫn: dây cặp xoắn đôi (twisted pair) và bus trường qua cổng RS-232.

#### Hình 3.4: Cấu trúc khung dữ liệu PROFIBUS

```text
+------------------+
|   Header (1 byte)|  <- Địa chỉ nguồn, đích, kiểu dữ liệu
+------------------+
|   Data (n bytes)|  <- Nội dung dữ liệu
+------------------+
|   CRC (2 bytes) |  <- Kiểm tra lỗi
+------------------+
|   LRC (1 byte)  |  <- Kiểm tra lỗi bổ sung
+------------------+
|   Checksum (1B) |  <- Mã hóa dữ liệu
+------------------+
|   Length (1B)   |  <- Chiều dài gói dữ liệu
+------------------+
|   Timestamp     |  <- Thời gian gửi
+------------------+
```

### Tiểu mục 3.2.2: Giao thức PROFINET

PROFINET là giao thức truyền thông công nghiệp được phát triển bởi hiệp hội PROFI, sử dụng kiến trúc OSI lớp 7 (TCP/IP). Giao thức này hỗ trợ cả hai phương thức truyền dẫn: Ethernet và bus trường qua cổng RS-232.

#### Hình 3.5: Kiến trúc giao thức PROFINET

```mermaid
graph TD
    A[
