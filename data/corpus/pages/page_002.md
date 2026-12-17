<!-- PAGE 2 | SOURCE page_002.png | ENGINE qwen_vl -->
# CHƯƠNG I: MẠNG TRUYỀN THÔNG CÔNG NGHIỆP

## § 1.1. Khái niệm về mạng truyền thông công nghiệp

Mạng truyền thông công nghiệp (Industrial Communication Network) là hệ thống các thiết bị điện tử được kết nối với nhau để trao đổi thông tin trong môi trường sản xuất công nghiệp. Mạng này đảm nhiệm vai trò trung gian giữa các thiết bị điều khiển, cảm biến, máy móc và hệ thống quản lý nhằm tối ưu hóa hiệu quả hoạt động của nhà máy.

Các đặc điểm cơ bản của mạng truyền thông công nghiệp bao gồm:
*   **Tính thời thực (Real-time):** Đảm bảo độ trễ thấp và ổn định trong việc truyền tải tín hiệu điều khiển.
*   **Độ tin cậy cao:** Khả năng chịu lỗi và phục hồi nhanh khi xảy ra sự cố.
*   **Khả năng mở rộng:** Dễ dàng bổ sung thêm thiết bị mới vào hệ thống mà không làm gián đoạn hoạt động.
*   **Tương thích đa dạng:** Hỗ trợ nhiều loại cảm biến, actuator và thiết bị điều khiển khác nhau từ các hãng sản xuất khác nhau.

### Bảng 1.1: So sánh các tiêu chí kỹ thuật giữa mạng truyền thông công nghiệp và mạng viễn thông dân dụng

| Tiêu chí | Mạng Truyền Thông Công Nghiệp | Mạng Viễn Thông Dân Dụng |
| :--- | :--- | :--- |
| **Mục đích sử dụng** | Điều khiển, giám sát, quản lý quy trình sản xuất | Giao tiếp xã hội, giải trí, kinh doanh |
| **Yêu cầu về độ trễ** | Rất thấp (< 10ms), ổn định tuyệt đối | Cao hơn, chấp nhận được một mức độ trễ nhất định |
| **Cơ chế bảo mật** | Bảo vệ dữ liệu vận hành, chống can thiệp vật lý | Bảo vệ danh tính người dùng, tài khoản |
| **Môi trường lắp đặt** | Nhà xưởng, dây chuyền sản xuất, điều kiện khắc nghiệt | Văn phòng, gia đình, đường phố |
| **Đơn vị đo tốc độ** | Thường dùng kbps, Mbps | Thường dùng Mbps, Gbps |
| **Tiêu chuẩn phổ biến** | PROFIBUS-DP, PROFINET, AS-i, RS-485 | TCP/IP, Ethernet, Wi-Fi, Bluetooth |

[TABLE:p001_t1 | img:page_002.png]

## § 1.2. Các loại mạng truyền thông công nghiệp phổ biến

Hiện nay, thị trường đang tồn tại nhiều loại mạng truyền thông công nghiệp với các đặc điểm riêng biệt phù hợp cho từng ứng dụng cụ thể. Dưới đây là phân loại các mạng tiêu biểu:

### 1.2.1. Mạng dựa trên bus (Bus-based Networks)

Loại mạng này sử dụng một đường truyền duy nhất (bus) để kết nối tất cả các nút mạng. Khi một nút cần gửi dữ liệu, nó sẽ phát tín hiệu lên toàn bộ bus và các nút khác sẽ đọc thông tin nếu cần thiết.

**Ưu điểm:**
*   Cấu trúc đơn giản, chi phí thấp.
*   Dễ dàng mở rộng số lượng nút mạng.
*   Không phụ thuộc vào vị trí địa lý của các nút.

**Nhược điểm:**
*   Hiệu suất giảm khi số lượng nút tăng lên do va chạm tín hiệu.
*   Khó khăn trong việc định tuyến và quản lý lưu lượng.

Một ví dụ điển hình là **RS-485**, thường được sử dụng trong các hệ thống SCADA và điều khiển công nghiệp cũ.

### 1.2.2. Mạng dựa trên điểm (Point-to-Point Networks)

Trong loại mạng này, mỗi thiết bị đều được kết nối trực tiếp với một thiết bị khác qua một đường truyền riêng biệt.

**Ưu điểm:**
*   Độ tin cậy rất cao vì không có vấn đề va chạm tín hiệu.
*   Tốc độ truyền dẫn ổn định và không bị ảnh hưởng bởi nhiễu.

**Nhược điểm:**
*   Chi phí cao do cần nhiều đường truyền vật lý.
*   Khó mở rộng khi số lượng thiết bị tăng lên.

Loại mạng này thường được áp dụng trong các hệ thống yêu cầu độ tin cậy cực cao như robot công nghiệp hoặc hệ thống điều khiển tàu thủy.

### 1.2.3. Mạng dựa trên star (Star-based Networks)

Cấu trúc của mạng dựa trên star bao gồm một trung tâm (hub hoặc switch) và các nút mạng được kết nối trực tiếp đến trung tâm đó.

**Ưu điểm:**
*   Quản lý lưu lượng dễ dàng nhờ khả năng định tuyến linh hoạt của hub/switch.
*   Nếu một nút bị hỏng, các nút khác vẫn hoạt động bình thường.
*   Phù hợp cho các hệ thống có số lượng thiết bị vừa phải.

**Nhược điểm:**
*   Phụ thuộc hoàn toàn vào trung tâm, nếu trung tâm bị lỗi thì toàn bộ mạng ngừng hoạt động.
*   Cần nhiều cáp kết nối.

Loại mạng này thường thấy trong các hệ thống PLC hiện đại và mạng PROFINET.

### 1.2.4. Mạng cảm biến không dây (Wireless Sensor Networks - WSN)

WSN là mạng truyền thông công nghiệp sử dụng sóng vô tuyến để kết nối các cảm biến di chuyển hoặc cố định. Loại mạng này đặc biệt hữu ích trong các môi trường khó khăn như nhà máy hóa chất, hầm mỏ hoặc nông nghiệp.

**Ưu điểm:**
*   Linh hoạt, không cần dây dẫn phức tạp.
*   Giảm chi phí lắp đặt và bảo trì.

**Nhược điểm:**
*   Chịu ảnh hưởng lớn bởi nhiễu điện từ và khoảng cách truyền dẫn.
*   Yêu cầu công nghệ mã hóa và chống nhiễu mạnh mẽ.

Các chuẩn phổ biến cho WSN trong công nghiệp bao gồm **Zigbee**, **LoRaWAN** và **Bluetooth Low Energy (BLE)**.

### Bảng 1.2: Đặc điểm kỹ thuật so sánh các loại mạng truyền thông công nghiệp

| Loại mạng | Cơ sở kết nối | Độ tin cậy | Chi phí | Ứng dụng điển hình |
| :--- | :--- | :--- | :--- | :--- |
| **Bus-based** | Một đường truyền chung | Trung bình | Thấp | SCADA, Hệ thống đo lường |
| **Point-to-Point** | Đường truyền riêng biệt | Rất cao | Cao | Robot, Tàu thủy |
| **Star-based** | Kết nối qua Hub/Switch | Cao | Trung bình | PLC, PROFINET |
| **Wireless (WSN)** | Sóng vô tuyến | Phụ thuộc môi trường | Thấp | Hầm mỏ, Nông nghiệp |

[TABLE:p002_t2 | img:page_002.png]

## § 1.3. Các giao thức truyền thông công nghiệp

Giao thức truyền thông đóng vai trò quan trọng trong việc xác định cách thức các thiết bị trao đổi dữ liệu với nhau. Các giao thức này thường tuân theo các tiêu chuẩn quốc tế để đảm bảo tính tương thích.

### 1.3.1. PROFIBUS-DP

**PROFIBUS-DP** (Decentralized Peripherals) là giao thức truyền thông công nghiệp được phát triển
