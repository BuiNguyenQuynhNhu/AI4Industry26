<!-- PAGE 3 | SOURCE page_003.png | ENGINE qwen_vl -->
# Chương 1: MẠNG TRUYỀN THÔNG DỮ LIỆU

## Mục 1.1: Khái niệm mạng truyền thông dữ liệu

Mạng truyền thông dữ liệu là một hệ thống bao gồm các máy tính, thiết bị ngoại vi và các phương tiện truyền thông được kết nối với nhau để trao đổi thông tin.

### Tiểu mục 1.1.1: Các thành phần cơ bản của mạng

Một mạng truyền thông dữ liệu thường bao gồm các thành phần sau:

1.  **Máy chủ (Server):** Là máy tính có chức năng cung cấp dịch vụ cho các máy khách.
2.  **Máy khách (Client):** Là máy tính yêu cầu và nhận dịch vụ từ máy chủ.
3.  **Thiết bị ngoại vi:** Bao gồm các thiết bị như in ấn, quét, camera, v.v.
4.  **Phương tiện truyền thông:** Bao gồm cáp đồng trục, cáp xoắn đôi, sóng vô tuyến, vệ tinh, v.v.

### Tiểu mục 1.1.2: Phân loại mạng theo phạm vi phủ sóng

Mạng truyền thông dữ liệu được phân loại dựa trên phạm vi phủ sóng như sau:

| Loại mạng | Phạm vi phủ sóng | Ứng dụng điển hình |
| :--- | :--- | :--- |
| LAN (Local Area Network) | Trong phạm vi một tòa nhà hoặc một khu vực nhỏ | Mạng văn phòng, mạng trường học |
| MAN (Metropolitan Area Network) | Trong phạm vi một thành phố hoặc một vùng lớn | Mạng kết nối các tòa nhà trong một thành phố |
| WAN (Wide Area Network) | Trên toàn quốc hoặc toàn cầu | Internet, mạng doanh nghiệp liên tỉnh |

### Tiểu mục 1.1.3: Các giao thức truyền thông phổ biến

Các giao thức truyền thông phổ biến hiện nay bao gồm:

*   **TCP/IP:** Giao thức truyền thông phổ biến nhất trên Internet.
*   **HTTP:** Giao thức truyền tải web.
*   **FTP:** Giao thức truyền tải file.
*   **SMTP:** Giao thức gửi email.
*   **DNS:** Hệ thống tên miền.

[FIGURE:p003_f1 | img:page_003.png]
*Mô tả sơ đồ cấu trúc mạng truyền thông dữ liệu:*
*   **Phần tử đầu vào:** Máy chủ, máy khách, thiết bị ngoại vi.
*   **Phần tử truyền dẫn:** Cáp đồng trục, cáp xoắn đôi, sóng vô tuyến.
*   **Phần tử xử lý:** Router, switch, modem.
*   **Phần tử ứng dụng:** Web server, mail server, database server.

## Mục 1.2: Cấu trúc mạng truyền thông

### Tiểu mục 1.2.1: Mô hình OSI

Mô hình OSI (Open Systems Interconnection) là mô hình chuẩn hóa giao tiếp giữa các hệ thống máy tính. Mô hình này chia quá trình truyền thông thành 7 lớp:

1.  **Lớp vật lý (Physical Layer):** Định nghĩa các tín hiệu điện từ, ánh sáng, âm thanh.
2.  **Lớp liên kết dữ liệu (Data Link Layer):** Quản lý việc truyền dữ liệu trên một đường truyền vật lý.
3.  **Lớp mạng (Network Layer):** Định tuyến dữ liệu từ nguồn đến đích.
4.  **Lớp vận chuyển (Transport Layer):** Đảm bảo sự tin cậy và toàn vẹn của dữ liệu.
5.  **Lớp phiên, cổng, hội thoại (Session Layer):** Quản lý các phiên giao tiếp.
6.  **Lớp hiển thị (Presentation Layer):** Dịch chuyển dữ liệu từ định dạng gốc sang định dạng cần thiết.
7.  **Lớp ứng dụng (Application Layer):** Cung cấp các dịch vụ cho người dùng.

### Tiểu mục 1.2.2: Mô hình TCP/IP

Mô hình TCP/IP là mô hình thực tế được sử dụng rộng rãi hơn mô hình OSI. Mô hình này chia quá trình truyền thông thành 4 lớp:

1.  **Lớp mạng (Network Layer):** Tương ứng với lớp mạng của OSI.
2.  **Lớp vận chuyển (Transport Layer):** Tương ứng với lớp vận chuyển của OSI.
3.  **Lớp mạng truy nhập (Internet Layer):** Tương ứng với lớp liên kết dữ liệu của OSI.
4.  **Lớp ứng dụng (Application Layer):** Tương ứng với các lớp phiên, cổng, hội thoại, hiển thị và ứng dụng của OSI.

[FIGURE:p003_f2 | img:page_003.png]
*Sơ đồ so sánh mô hình OSI và TCP/IP:*
*   **OSI:** 7 lớp (Vật lý, Liên kết dữ liệu, Mạng, Vận chuyển, Phiên, Hiển thị, Ứng dụng).
*   **TCP/IP:** 4 lớp (Mạng, Vận chuyển, Mạng truy nhập, Ứng dụng).
*   **Tương ứng:** Lớp Mạng (OSI) = Lớp Mạng (TCP/IP); Lớp Vận chuyển (OSI) = Lớp Vận chuyển (TCP/IP); Lớp Liên kết dữ liệu (OSI) + Lớp Phiên/Hiển thị (OSI) ≈ Lớp Mạng truy nhập (TCP/IP); Lớp Ứng dụng (OSI) = Lớp Ứng dụng (TCP/IP).

## Mục 1.3: Thiết bị mạng

### Tiểu mục 1.3.1: Hub

Hub là thiết bị mạng đơn giản, hoạt động ở lớp vật lý của mô hình OSI. Hub nhận tín hiệu từ một máy tính và phát tán tín hiệu đó đến tất cả các máy tính khác trong mạng.

### Tiểu mục 1.3.2: Switch

Switch là thiết bị mạng tiên tiến hơn, hoạt động ở lớp liên kết dữ liệu của mô hình OSI. Switch tạo ra các kết nối riêng biệt giữa các máy tính, giúp tăng tốc độ truyền thông và giảm xung đột.

### Tiểu mục 1.3.3: Router

Router là thiết bị mạng hoạt động ở lớp mạng của mô hình OSI. Router định tuyến dữ liệu từ nguồn đến đích, giúp kết nối các mạng khác nhau.

[FIGURE:p003_f3 | img:page_003.png]
*Khu vực hoạt động của các thiết bị mạng:*
*   **Hub:** Hoạt động ở lớp vật lý, không phân biệt địa chỉ MAC.
*   **Switch:** Hoạt động ở lớp liên kết dữ liệu, phân biệt địa chỉ MAC.
*   **Router:** Hoạt động ở lớp mạng, định tuyến dựa trên địa chỉ IP.

## Mục 1.4: Truyền thông không dây

### Tiểu mục 1.4.1: Wi-Fi

Wi-Fi là công nghệ truyền thông không dây sử dụng sóng vô tuyến để kết nối các thiết bị với mạng internet. Wi-Fi hoạt động ở các tần số 2.4 GHz và 5 GHz.

### Tiểu mục 1.4.2: Bluetooth

Bluetooth là công nghệ truyền thông không dây sử dụng sóng vô tuyến để kết nối các thiết bị gần nhau. Bluetooth hoạt động ở tần số 2.4 GHz và có khoảng cách truyền thông khoảng 10 mét.

### Tiểu mục 1.4.3: Zigbee

Zigbee là công nghệ truyền thông không dây sử dụng
