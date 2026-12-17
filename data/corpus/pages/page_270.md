<!-- PAGE 270 | SOURCE page_270.png | ENGINE qwen_vl -->
# Chương 10: Mạng và Truyền thông

## Mục 10.1: Tổng quan về mạng máy tính

Mạng máy tính là một hệ thống các máy tính kết nối với nhau để chia sẻ tài nguyên và thông tin. Các thành phần cơ bản của một mạng bao gồm:

*   **Máy chủ (Server):** Là máy tính cung cấp dịch vụ cho các máy khách.
*   **Máy khách (Client):** Là máy tính yêu cầu và sử dụng dịch vụ từ máy chủ.
*   **Bộ định tuyến (Router):** Thiết bị chuyển hướng lưu lượng dữ liệu giữa các mạng khác nhau.
*   **Cáp mạng:** Bao gồm cáp đồng trục, cáp xoắn đôi và cáp quang.

### Bảng 10.1: So sánh các loại cáp mạng

| Loại cáp | Đặc điểm | Tốc độ tối đa | Khoảng cách tối đa | Ứng dụng chính |
| :--- | :--- | :--- | :--- | :--- |
| Cáp đồng trục | Có lớp vỏ bảo vệ, dễ bị nhiễu | 10 Mbps - 1 Gbps | 500 m | Mạng cục bộ cũ |
| Cáp xoắn đôi | Nhẹ, rẻ tiền, phổ biến | 10 Mbps - 10 Gbps | 100 m | LAN hiện đại |
| Cáp quang | Tốc độ cao, ít suy hao | 10 Gbps - 100 Gbps | Hàng km | Backbone, FTTH |

[TABLE:10.1_t1 | img:page_270.png]

## Mục 10.2: Các giao thức truyền thông

Giao thức truyền thông là tập hợp các quy tắc và quy ước dùng để trao đổi thông tin giữa các thiết bị trong mạng. Một số giao thức phổ biến bao gồm:

*   **TCP/IP:** Giao thức truyền dẫn internet, đảm bảo độ tin cậy và khả năng tương thích.
*   **HTTP:** Giao thức truyền tải siêu văn bản, dùng để truy cập web.
*   **FTP:** Giao thức truyền tải file, dùng để gửi nhận file.
*   **SMTP:** Giao thức truyền thư điện tử.

### Công thức 10.1: Mô hình OSI

Mô hình OSI (Open Systems Interconnection) là mô hình kiến trúc mạng gồm 7 tầng, từ thấp đến cao:

$$ \text{Tầng vật lý} \rightarrow \text{Tầng liên kết dữ liệu} \rightarrow \text{Tầng mạng} \rightarrow \text{Tầng vận hành} \rightarrow \text{Tầng biểu diễn} \rightarrow \text{Tầng ứng dụng} $$

## Mục 10.3: An ninh mạng

An ninh mạng là việc bảo vệ hệ thống mạng khỏi các mối đe dọa như virus, worm, hacker và các cuộc tấn công mạng. Các biện pháp an ninh bao gồm:

*   Sử dụng tường lửa (Firewall).
*   Cập nhật thường xuyên phần mềm và hệ điều hành.
*   Cài đặt phần mềm diệt virus.
*   Giáo dục người dùng về an ninh mạng.

### Hình 10.1: Sơ đồ cấu trúc mạng doanh nghiệp

```mermaid
graph TD
    A[Internet] --> B[Tường lửa]
    B --> C{Gateway}
    C --> D[Mạng nội bộ]
    D --> E[Server]
    D --> F[Client]
```

[FIGURE:10.1_f1 | img:page_270.png]

## Mục 10.4: Xu hướng phát triển mạng

Công nghệ mạng đang phát triển rất nhanh với các xu hướng chính:

*   **Tốc độ cao:** Chuyển từ Ethernet 10/100 Mbps sang Gigabit và 10 Gigabit Ethernet.
*   **Không dây:** Sự bùng nổ của Wi-Fi 6 và 5G.
*   **Mạng ảo:** Virtualization giúp tối ưu hóa tài nguyên và giảm chi phí.
*   **Cloud Computing:** Dịch vụ đám mây thay thế phần lớn hạ tầng vật lý.

### Bảng 10.2: So sánh các công nghệ không dây

| Công nghệ | Băng tần | Tốc độ lý thuyết | Khoảng cách | Độ ổn định |
| :--- | :--- | :--- | :--- | :--- |
| Wi-Fi 5 (802.11ac) | 2.4 GHz, 5 GHz | 1.3 Gbps | ~100m | Tốt |
| Wi-Fi 6 (802.11ax) | 2.4 GHz, 5 GHz, 6 GHz | 9.6 Gbps | ~100m | Rất tốt |
| Bluetooth 5 | 2.4 GHz | 2 Mbps | ~10m | Tốt |
| Zigbee | Sub-1 GHz | 25 kbps | ~100m | Rất tốt |

[TABLE:10.2_t2 | img:page_270.png]

## Mục 10.5: Bảo trì và quản lý mạng

Việc bảo trì và quản lý mạng là yếu tố then chốt để đảm bảo hoạt động ổn định. Các hoạt động bao gồm:

*   Giám sát trạng thái thiết bị và lưu lượng mạng.
*   Xử lý sự cố và lỗi.
*   Cập nhật firmware và phần mềm.
*   Backup dữ liệu và cấu hình.

### Công thức 10.2: Mô hình SLA (Service Level Agreement)

SLA là thỏa thuận mức dịch vụ, quy định các chỉ số hiệu suất (KPI) mà nhà cung cấp cam kết đạt được:

$$ \text{SLA} = \{ \text{Tính sẵn sàng}, \text{Tốc độ phản hồi}, \text{Độ chính xác}, \text{Bảo mật} \} $$

## Mục 10.6: Các vấn đề pháp lý và đạo đức

Khi triển khai mạng, cần tuân thủ các quy định pháp luật và đạo đức nghề nghiệp:

*   Bảo vệ quyền sở hữu trí tuệ.
*   Tuân thủ các quy định về an ninh quốc gia.
*   Tôn trọng quyền riêng tư của cá nhân.
*   Không thực hiện các hành vi xâm nhập trái phép vào mạng của người khác.

### Hình 10.2: Quy trình xử lý sự cố mạng

```mermaid
flowchart LR
    A[Báo cáo sự cố] --> B{Xác định nguyên nhân}
    B -->|Lỗi phần cứng| C[Thay thế linh kiện]
    B -->|Lỗi phần mềm| D[Cập nhật/Chỉnh sửa]
    B -->|Virus/Hacker| E[Sử dụng phần mềm diệt virus/Tường lửa]
    C --> F[Kiểm tra lại]
    D --> F
    E --> F
    F --> G[Hết sự cố]
```

[FIGURE:10.2_f2 | img:page_270.png]

## Mục 10.7: Tài nguyên tham khảo

Để tìm hiểu sâu hơn về mạng máy tính, bạn có thể tham khảo các tài liệu
