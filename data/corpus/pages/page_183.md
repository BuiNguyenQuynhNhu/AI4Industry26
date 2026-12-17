<!-- PAGE 183 | SOURCE page_183.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.2.5 Truy nhập bus

CAN sử dụng phương pháp truy nhập môi trường CSMA/CA, tức điều khiển phân kênh theo từng bit. Phương pháp phân mức ưu tiên truy nhập bus dựa theo tính cấp thiết của nội dung thông báo. Mức ưu tiên này phải được đặt cố định, trước khi hệ thống đi vào vận hành. Thực tế, mã căn cước không những mang ý nghĩa của dữ liệu trong thông báo, mà còn đồng thời được sử dụng là mức ưu tiên.

Bất cứ một trạm nào trong mạng cũng có thể bắt đầu gửi thông báo, mỗi khi đường truyền rỗi. Mỗi bức điện đều bắt đầu bằng một bit khởi điểm và mã căn cước, vì thế nếu hai hoặc nhiều trạm cùng đồng thời bắt đầu gửi thông báo, việc xung đột trên đường truyền sẽ được phân xử dựa theo từng bit của mã căn cước. Mỗi bộ thu phát đều phải so sánh mức tín hiệu của mỗi bit gửi đi với mức tín hiệu quan sát được trên bus. Nếu hai mức tín hiệu có trạng thái logic giống nhau thì trạm có quyền phát bit tiếp theo, trường hợp ngược lại sẽ phải dừng ngay lập tức.

Trong trường hợp thực hiện bit giá trị 0 ứng với mức trội và bit giá trị 1 ứng với mức lặn, bit 0 sẽ lấn át. Vì vậy, một thông báo có mã căn cước nhỏ nhất sẽ được tiếp tục phát. Hay nói một cách khác, thông báo nào có mã căn cước càng bé thì mức ưu tiên càng cao. Trong trường hợp xảy ra va chạm giữa một thông báo mang dữ liệu (DATA FRAME) và một thông báo yêu cầu gửi dữ liệu (REMOTE FRAME) với cùng mã căn cước, thông báo mang dữ liệu sẽ được ưu tiên. Phương thức phân xử này không những đảm bảo cho việc truy nhập bus diễn ra nhanh chóng mà còn giúp giảm thiểu sự xung đột trên đường truyền.

### Hình 4.13: Cấu trúc khung quá tải ở CAN

```mermaid
graph LR
    subgraph "Khung quá tải"
        direction TB
        OF[Overload Flag<br/>Cờ quá tải] --> DS[Delimiter<br/>Phân cách quá tải]
        DS --> IS[Interframe Space<br/>Khoảng trống giữa 2 khung<br/>hoặc khung quá tải]
    end
    
    style OF fill:#f9f,stroke:#333
    style DS fill:#ff9,stroke:#333
    style IS fill:#9f9,stroke:#333
```

**Hình 4.13:** Cấu trúc khung quá tải ở CAN

| Thành phần | Mô tả chi tiết |
| :--- | :--- |
| **Cờ quá tải (Overload Flag)** | Bit đầu tiên của khung, dùng để báo hiệu lỗi quá tải. |
| **Dữ liệu (Data Field)** | Chứa các bit dữ liệu thực tế (0...6). |
| **Phân cách quá tải (Overload delimiter)** | Bit cuối cùng của khung dữ liệu, đánh dấu kết thúc dữ liệu. |
| **Khoảng trống (Interframe Space)** | Khoảng thời gian chờ sau khi nhận được khung quá tải. |

### Bảng 4.1: So sánh các loại bus công nghiệp

| Tiêu chí | RS-485 | PROFIBUS-DP | AS-i | µs (Universal Serial Bus) |
| :--- | :--- | :--- | :--- | :--- |
| **Mức điện áp** | ±12V | ±12V | ±12V | ±5V |
| **Tốc độ tối đa** | 10 Mbps | 12 Mbps | 1 Mbps | 12 Mbps |
| **Khoảng cách** | 1200m | 1200m | 100m | 15m |
| **Số nút** | Không giới hạn | 127 nút | 256 nút | 127 nút |
| **Giao diện** | Hai dây | Hai dây | Một dây | Hai dây |
| **Chuẩn** | EIA/TIA-485 | ISO 11800 | IEC 61158 | USB 2.0 |

### Hình 4.14: Sơ đồ khối hệ thống bus CAN

```mermaid
flowchart TD
    A[Trạm Gửi] -->|Gửi Thông Báo| B{Bus}
    C[Trạm Thu] -->|Quan Sát Tín Hiệu| B
    B -->|Tín Hiệu Trội| D[Trạm Thu]
    B -->|Tín Hiệu Lặn| E[Trạm Thu]
    
    style A fill:#e1f5fe,
