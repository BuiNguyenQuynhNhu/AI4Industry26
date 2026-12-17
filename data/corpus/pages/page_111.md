<!-- PAGE 111 | SOURCE page_111.png | ENGINE qwen_vl -->
```markdown
# Chương 2: Cơ sở kỹ thuật

## 2.1. Các loại mạng bus

### 2.1.1. Mạng RS-485

Mạng RS-485 sử dụng cáp đôi twisted pair để truyền tín hiệu. Cáp này được chia làm hai cặp: một cặp dùng cho kênh truyền (TX) và một cặp dùng cho kênh nhận (RX). Mỗi đầu nối của mạng bao gồm một bộ chuyển đổi balun (transceiver) có khả năng chuyển đổi giữa chế độ phát và thu.

Trong sơ đồ cấu hình mạng RS-485 sử dụng 4 dây (Hình 2.44), ta thấy rằng mỗi trạm (Master hoặc Slave) đều có các điện trở $R_T$ mắc song song ở đầu cuối của từng cặp dây. Điều này giúp giảm thiểu hiện tượng phản xạ tín hiệu khi tín hiệu truyền đi xa. Tuy nhiên, việc sử dụng nhiều điện trở đầu cuối cũng sẽ gây ra sự suy hao tín hiệu, đặc biệt là trong trường hợp tốc độ truyền dẫn thấp.

Để khắc phục vấn đề này, người ta có thể sử dụng các phương pháp khác như chặn sóng song song (chỉ dùng một điện trở thuần nối giữa hai dây A và B tại mỗi đầu) hoặc sử dụng các thiết bị chuyên dụng để xử lý tín hiệu.

**Hình 2.44:** Cấu hình mạng RS-485 sử dụng 4 dây

---

### 2.1.2. Mạng PROFIBUS-DP

Mạng PROFIBUS-DP (Decentralized Peripherals) là một phần của hệ thống PROFIBUS, được thiết kế để kết nối các thiết bị ngoại vi (DP slaves) với một máy chủ (DP master). Mạng này sử dụng giao thức truyền thông dựa trên các gói tin (message-based communication) và hỗ trợ cả hai chiều truyền dữ liệu.

#### 2.1.2.1. Cấu trúc mạng

Mạng PROFIBUS-DP có thể được tổ chức dưới dạng một cây (tree structure) hoặc một vòng (ring topology). Trong đó, DP master đóng vai trò là trung tâm điều khiển và quản lý toàn bộ mạng, còn các DP slaves thì thực hiện các nhiệm vụ cụ thể được chỉ định bởi master.

Các thành phần chính của mạng PROFIBUS-DP bao gồm:

*   **DP Master:** Là thiết bị điều khiển, chịu trách nhiệm khởi tạo các giao dịch, đọc và ghi dữ liệu từ các slave.
*   **DP Slaves:** Là các thiết bị ngoại vi, thực hiện các nhiệm vụ cụ thể và trả về kết quả cho master.
*   **Cáp truyền dẫn:** Thường sử dụng cáp twisted pair hoặc coaxial cable.

#### 2.1.2.2. Giao thức truyền thông

Giao thức truyền thông của PROFIBUS-DP được chia thành ba lớp:

1.  **Lớp vật lý (Physical Layer):** Định nghĩa các đặc tính của cáp, tín hiệu điện và các thiết bị chuyển đổi.
2.  **Lớp liên kết dữ liệu (Data Link Layer):** Quản lý việc truyền tải dữ liệu, kiểm tra lỗi và đảm bảo tính nhất quán của dữ liệu.
3.  **Lớp ứng dụng (Application Layer):** Cung cấp các giao diện cho các ứng dụng cụ thể, như đọc giá trị biến, ghi lệnh điều khiển, v.v.

#### 2.1.2.3. Các loại DP slaves

DP slaves được chia thành hai loại chính:

*   **DP slaves đơn giản (Simple DP slaves):** Chỉ có khả năng đọc và ghi dữ liệu. Chúng thường được sử dụng cho các thiết bị đo lường và hiển thị.
*   **DP slaves phức tạp (Complex DP slaves):** Có khả năng đọc và ghi dữ liệu, đồng thời còn có thể thực hiện các nhiệm vụ phức tạp hơn như điều khiển, giám sát, v.v.

#### 2.1.2.4. Các tham số cấu hình

Các tham số quan trọng cần được cấu hình cho mạng PROFIBUS-DP bao gồm:

*   **Địa chỉ station (Station Address):** Mỗi DP slave phải có một địa chỉ duy nhất trong phạm vi mạng.
*   **Tốc độ truyền dẫn (Transmission Rate):** Tốc độ truyền dẫn có thể thay đổi tùy thuộc vào khoảng cách và số lượng thiết bị trong mạng.
*   **Thời gian chu kỳ (Cycle Time):** Thời gian giữa hai lần giao dịch liên tiếp.

| Tham số | Mô tả | Đơn vị |
| :--- | :--- | :--- |
| Station Address | Địa chỉ của DP slave | 0 - 127 |
| Transmission Rate | Tốc độ truyền dẫn | kbps |
| Cycle Time | Thời gian chu kỳ | ms |

#### 2.1.2.5. Ưu điểm và hạn chế

**Ưu điểm:**

*   Hỗ
