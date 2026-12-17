<!-- PAGE 271 | SOURCE page_271.png | ENGINE qwen_vl -->
# Chương 5: Một số vấn đề trong tích hợp hệ thống

## Mục 5.1: Tổng quan về các giao thức truyền thông công nghiệp

### Tiểu mục 5.1.1: Các giao thức truyền dẫn tín hiệu

| Tên gọi | Mô tả ngắn gọn | Số trang |
| :--- | :--- | :--- |
| **Manchester** | Phương pháp mã hóa tín hiệu nhị phân, mỗi bit được biểu diễn bởi hai mức điện áp trái dấu. | 79 |
| **NRZ (Non-Return To Zero)** | Tín hiệu không quay về mức 0 giữa các bit; mức cao hoặc thấp duy trì trong toàn bộ chu kỳ bit. | 79 |
| **RZ (Return to Zero)** | Tín hiệu quay về mức 0 giữa các bit để tạo khoảng cách thời gian cho đồng hồ. | 79 |
| **Tín hiệu đồng bộ** | Tín hiệu có xung nhịp chung giữa máy phát và máy thu. | 22 |
| **Tín hiệu không đồng bộ** | Tín hiệu không có xung nhịp chung, sử dụng tín hiệu tham chiếu (start/stop) để đồng bộ hóa. | 22 |
| **Truyền một chiều (simplex)** | Dữ liệu chỉ đi từ nguồn đến đích theo một hướng cố định. | 23 |
| **Truyền bán đôi (half-duplex)** | Dữ liệu có thể đi cả hai chiều nhưng không đồng thời. | 23 |
| **Truyền đôi (full-duplex)** | Dữ liệu có thể đi cả hai chiều đồng thời. | 24 |
| **Truyền dẫn chèn lệch đôi xứng** | Kỹ thuật điều chế dùng sóng mang tần số cao để truyền tín hiệu âm thanh. | 83 |
| **Truyền dẫn không đổi xứng** | Kỹ thuật điều chế dùng sóng mang tần số cao để truyền tín hiệu âm thanh. | 82 |
| **Truyền tải dài cơ sở** | Truyền tín hiệu qua khoảng cách xa, thường dùng sóng vô tuyến hoặc cáp quang. | 20, 24 |
| **Truyền tải dài rộng** | Truyền tín hiệu qua khoảng cách rất xa, thường dùng vệ tinh hoặc sóng vô tuyến. | 25 |
| **Vô tuyến** | Truyền tín hiệu qua không khí hoặc chân không mà không cần dây dẫn vật lý. | 111 |
| **Xử lý giao thức** | Quy trình xử lý dữ liệu đầu vào và đầu ra của giao thức mạng. | 35, 38 |

### Tiểu mục 5.1.2: Các giao thức quản lý và điều khiển mạng

| Tên gọi | Mô tả ngắn gọn | Số trang |
| :--- | :--- | :--- |
| **MAC (Medium Access Control)** | Lớp điều khiển truy cập môi trường vật lý, quyết định thiết bị nào được phép truyền dữ liệu. | 45 |
| **Modbus** | Giao thức truyền thông công nghiệp phổ biến, hỗ trợ cả RS-232, RS-485 và TCP/IP. | 182 |
| **Modbus Plus** | Phiên bản mở rộng của Modbus, hỗ trợ tốc độ cao hơn và nhiều thiết bị hơn. | 190 |
| **MMS (Manufacturing Message Specification)** | Giao thức trao đổi thông tin trong nhà máy tự động hóa, hỗ trợ nhiều loại thiết bị. | 36, 50, 125, 144 |
| **MTBF (Mean Time Between Failures)** | Thời gian trung bình giữa các lần hỏng hóc của thiết bị. | 68 |
| **OPC (OLE for Process Control)** | Giao thức trao đổi thông tin trong nhà máy tự động hóa, hỗ trợ nhiều loại thiết bị. | 133, 249, 254 |
| **OSI (Open System Interconnection)** | Mô hình kiến trúc mạng gồm 7 lớp, từ vật lý đến ứng dụng. | 39 |
| **Parity bit** | Bit kiểm tra lỗi, dùng để phát hiện lỗi trong truyền dữ liệu. | 67, 70 |
| **PMS (Peripheral Message Specification)** | Giao thức trao đổi thông tin trong nhà máy tự động hóa, hỗ trợ nhiều loại thiết bị. | 51, 193, 201 |
| **Polling (hỏi tuần tự)** | Cơ chế truyền dữ liệu, nơi máy chủ hỏi từng thiết bị con để chúng gửi dữ liệu. | 57, 141, 153, 172, 207, 250 |
| **Process Field Bus (PROFIBUS)** | Giao thức truyền thông công nghiệp của Siemens, hỗ trợ cả RS-485 và Ethernet. | 134 |
| **PROFIBUS-DP** | Giao thức truyền thông công nghiệp của Siemens, tập trung vào điều khiển và giám sát. | 150 |
| **PROFIBUS-FMS** | Giao thức truyền thông công nghiệp của Siemens, hỗ trợ trao đổi thông tin phức tạp. | 144 |
| **PROFIBUS-PA** | Giao thức truyền thông công nghiệp của Siemens, dành cho cảm biến và chấp hành. | 157 |
| **RAC (Remote Access Control)** | Giao thức điều khiển từ xa, thường dùng trong hệ thống an ninh. | 51 |
| **Router** | Thiết bị định tuyến dữ liệu giữa các mạng khác nhau. | 129 |
| **SNMP (Simple Network Management Protocol)** | Giao thức quản lý mạng, dùng để giám sát và điều khiển thiết bị mạng. | 48 |
| **STP (Shielded Twisted Pair)** | Cáp xoắn đôi được bọc vỏ kim loại để chống nhiễu điện từ. | 104, 105 |
| **TCP/IP (Transmission Control Protocol/Internet Protocol)** | Bộ giao thức truyền thông internet, bao gồm cả giao thức truyền dữ liệu và định tuyến. | 48 |
| **TDMA (Time Division Multiple Access)** | Kỹ thuật chia sẻ kênh truyền bằng cách chia thời gian thành các khung nhỏ. | 59, 196 |
| **Token Bus** | Giao thức truyền thông công nghiệp, sử dụng token để điều khiển truy cập kênh. | 60 |
| **Token Passing** | Cơ chế truyền dữ liệu, nơi token được chuyển từ thiết bị này sang thiết bị khác. | 60 |
| **Token Ring** | Giao thức truyền thông công nghiệp, sử dụng token để điều khiển truy cập kênh. | 60 |
| **Topology** | Cấu trúc kết nối của mạng, bao gồm bus, star, ring, mesh. | 26 |
| **Thông tin đồng bộ nhịp** | Thông tin được truyền với xung nhịp chung giữa máy phát và máy thu. | 77 |
| **Thời gian đáp ứng tối đa** | Thời gian tối đa để hệ thống phản hồi sau khi nhận được yêu
