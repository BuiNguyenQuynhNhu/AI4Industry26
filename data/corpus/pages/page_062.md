<!-- PAGE 62 | SOURCE page_062.png | ENGINE qwen_vl -->
# Chương 2: Mạng máy tính và Internet

## Mục 2.1: Khái niệm mạng máy tính

### Tiểu mục 2.1.1: Định nghĩa và vai trò của mạng máy tính

Mạng máy tính là một hệ thống các máy tính kết nối với nhau thông qua các thiết bị truyền dẫn để chia sẻ tài nguyên, thông tin và dịch vụ. Vai trò của mạng máy tính rất quan trọng trong đời sống hiện đại, bao gồm việc tăng tốc độ truy cập thông tin, giảm chi phí vận hành, nâng cao hiệu quả làm việc và tạo điều kiện cho sự phát triển của các ứng dụng mới như thương mại điện tử, học tập từ xa, hội nghị video...

### Tiểu mục 2.1.2: Các loại mạng máy tính

Có nhiều loại mạng máy tính khác nhau tùy thuộc vào phạm vi phủ sóng, số lượng nút mạng và mục đích sử dụng. Các loại mạng phổ biến nhất bao gồm:

*   **Mạng LAN (Local Area Network):** Là mạng cục bộ, thường được xây dựng trong một khu vực nhỏ như văn phòng, nhà máy, trường học. Tốc độ truyền dẫn cao, chi phí thấp.
*   **Mạng MAN (Metropolitan Area Network):** Là mạng đô thị, kết nối các mạng LAN trong một khu vực địa lý rộng hơn, ví dụ như một thành phố.
*   **Mạng WAN (Wide Area Network):** Là mạng diện rộng, kết nối các mạng LAN và MAN ở khoảng cách xa, ví dụ như Internet, mạng nội bộ của các doanh nghiệp lớn.
*   **Mạng MANET (Mobile Ad-hoc Network):** Là mạng di động không cần cơ sở hạ tầng cố định, các nút mạng di chuyển tự do và tự tổ chức lại liên kết khi thay đổi vị trí.

### Tiểu mục 2.1.3: Các thành phần chính của mạng máy tính

Một mạng máy tính hoàn chỉnh bao gồm ba thành phần chính:

1.  **Các nút mạng (Network Nodes):** Là các thiết bị tham gia vào mạng, bao gồm máy chủ (server), máy khách (client), router, switch, modem...
2.  **Thiết bị truyền dẫn (Transmission Media):** Là phương tiện kết nối các nút mạng, có thể là dây cáp đồng trục, cáp quang, sóng vô tuyến hoặc vệ tinh.
3.  **Phần mềm mạng (Networking Software):** Là các chương trình điều khiển hoạt động của mạng, bao gồm hệ điều hành mạng, giao thức mạng, phần mềm quản lý mạng...

### Tiểu mục 2.1.4: Mô hình OSI và TCP/IP

Để chuẩn hóa và đơn giản hóa việc thiết kế và vận hành mạng, hai mô hình kiến trúc mạng nổi bật là OSI và TCP/IP đã được phát triển.

**Mô hình OSI (Open Systems Interconnection):** Là mô hình 7 lớp, chia quá trình truyền dữ liệu thành các bước độc lập, mỗi lớp tương tác với lớp trên và lớp dưới của nó. Các lớp từ trên xuống dưới lần lượt là: Lớp Ứng dụng, Lớp Giao tiếp, Lớp Vận chuyển, Lớp Mạng, Lớp Kết nối vật lý, Lớp Phân phối và Lớp Quản lý.

**Mô hình TCP/IP:** Là mô hình thực tế được sử dụng rộng rãi nhất hiện nay, bao gồm 4 lớp: Lớp Ứng dụng, Lớp Giao tiếp, Lớp Vận chuyển và Lớp Kết nối vật lý. Mô hình này linh hoạt hơn và dễ triển khai hơn so với OSI.

### Tiểu mục 2.1.5: Các giao thức mạng phổ biến

Giao thức mạng là tập hợp các quy ước và tiêu chuẩn để các thiết bị trong mạng có thể trao đổi thông tin với nhau. Một số giao thức phổ biến bao gồm:

*   **HTTP (HyperText Transfer Protocol):** Giao thức dùng để truyền tải web.
*   **FTP (File Transfer Protocol):** Giao thức dùng để truyền tải file.
*   **SMTP (Simple Mail Transfer Protocol):** Giao thức dùng để gửi email.
*   **DNS (Domain Name System):** Hệ thống phân giải tên miền thành địa chỉ IP.
*   **DHCP (Dynamic Host Configuration Protocol):** Giao thức dùng để gán địa chỉ IP tự động cho các thiết bị kết nối mạng.
*   **TCP (Transmission Control Protocol) và UDP (User Datagram Protocol):** Hai giao thức vận chuyển chính, TCP đảm bảo độ tin cậy còn UDP ưu tiên tốc độ.

### Tiểu mục 2.1.6: Các khái niệm cơ bản về mạng

Một số khái niệm cơ bản cần nắm vững khi làm việc với mạng máy tính bao gồm:

*   **IP Address (Địa chỉ IP):** Là địa chỉ duy nhất của một thiết bị trên mạng, có dạng số thập phân (ví dụ: 192.168.1.1).
*   **MAC Address (Địa chỉ MAC):** Là địa chỉ vật lý của card mạng, được in sẵn trên chip, có dạng hexa (ví dụ: AA:BB:CC:DD:EE:FF).
*   **Gateway (Cổng):** Là thiết bị trung gian kết nối các mạng khác nhau, thường là router.
*   **Subnet Mask (Mặt nạ mạng con):** Dùng để xác định phần nào của địa chỉ IP là mạng và phần nào là host.
*   **DNS Server (Máy chủ DNS):** Là máy chủ cung cấp dịch vụ phân giải tên miền thành địa chỉ IP.
*   **DHCP Server (Máy chủ DHCP):** Là máy chủ cung cấp dịch vụ gán địa chỉ IP tự động cho các thiết bị kết nối mạng.
*   **Router (Bộ định tuyến):** Là thiết bị dùng để định tuyến lưu lượng giữa các mạng khác nhau.
*   **Switch (Bộ chuyển mạch):** Là thiết bị dùng để chuyển hướng khung dữ liệu giữa các nút mạng trong cùng một mạng.
*   **Hub (Bộ lặp):** Là thiết bị dùng để mở rộng số lượng cổng kết nối, nhưng không lọc khung dữ liệu nên dễ gây xung đột.
*   **Bridge (Cầu):** Là thiết bị dùng để chia nhỏ mạng LAN, giảm xung đột và cải thiện hiệu suất.
*   **Repeater (Bộ lặp):** Là thiết bị dùng để mở rộng phạm vi phủ sóng của tín hiệu truyền dẫn.
*   **Modem (Bộ chuyển đổi):** Là thiết bị dùng để chuyển đổi tín hiệu số sang tín hiệu analog và ngược lại để truyền dữ liệu qua đường dây thoại.
*   **Wireless Access Point (WAP):** Là thiết bị dùng để cung cấp kết nối không dây cho các thiết bị di động.
*   **Bluetooth:** Là công nghệ truyền dữ liệu không dây cự ly gần.
*   **Wi-Fi:** Là công nghệ truyền dữ liệu không dây cự ly vừa, sử dụng chuẩn IEEE 802.11.
*   **Zigbee:** Là công nghệ truyền dữ liệu không dây cự ly gần, tiêu thụ ít năng lượng, thường dùng cho các thiết bị IoT.
*   **LoRaWAN:** Là công nghệ truyền dữ liệu không dây cự ly xa, tiêu thụ ít năng lượng, thường dùng cho các thiết bị IoT nông nghiệp, giám sát môi trường...
*   **NB-IoT (Narrowband IoT):** Là công nghệ truyền dữ liệu không dây cự ly xa, tiêu thụ ít năng lượng, chuyên
