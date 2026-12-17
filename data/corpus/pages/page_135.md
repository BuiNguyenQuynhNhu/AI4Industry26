<!-- PAGE 135 | SOURCE page_135.png | ENGINE qwen_vl -->
```markdown
# Chương 3: Các thành phần hệ thống mạng

## 3.2.4 Ghép nối vào/ra phân tán

Được lắp đặt gần kề với quá trình kỹ thuật, các thiết bị vào/ra phân tán cho phép tiết kiệm một cách triệt để cáp truyền tín hiệu từ các cảm biến và cơ cấu chấp hành tới bộ điều khiển. Bên cạnh đó, cấu trúc vào/ra phân tán còn cho phép sử dụng các module vào/ra khác nhau, không nhất thiết phải đồng bộ với máy tính điều khiển (PLC, PC, DCS).

Thực ra, một thiết bị vào/ra phân tán chỉ khác với một PLC ở chỗ nó không có bộ xử lý trung tâm (CPU). Thay vào đó, nó được tích hợp các vi mạch giao diện mạng cũng như phần mềm xử lý giao thức. Tùy theo cấu trúc của thiết bị vào/ra phân tán là dạng module hay dạng gọn mà phần giao diện mạng được thực hiện bằng một module riêng biệt hay không. Hình 3.18 minh họa cách nối mạng PROFIBUS-DP cho một thiết bị vào/ra phân tán có cấu trúc module. Về nguyên tắc, phương pháp này không khác so với cách ghép nối các bộ PLC như đã trình bày trên đây.

### Hình 3.17: Ghép nối PC với bus trường qua cổng RS-232

![Hình 3.17](page_135.png)

**Giải thích:**
*   **PC**: Máy tính cá nhân.
*   **RS-232**: Cổng kết nối chuẩn RS-232 trên máy tính.
*   **Adapter**: Bộ chuyển đổi (có thể là card PCI hoặc USB).
*   **bus trường**: Bus trường (Fieldbus), ví dụ như CAN, Profibus, AS-i.
*   **Thiết bị**: Các thiết bị ngoại vi được kết nối vào bus trường.

---

### Card PCMCIA

Đối với các loại máy tính xách tay không có khả năng mở rộng qua các khe cắm, bên cạnh phương pháp sử dụng bộ thích ứng mạng, ta có thể ghép nối qua khe PCMCIA với kích cỡ của card bằng một thẻ điện thoại. Phương pháp này đặc biệt tiện lợi cho các máy lập trình, đặt cấu hình, tham số hóa và chẩn đoán hệ thống cho các bộ điều khiển và thiết bị trường.

---

### Hình 3.18: Cấu trúc module của thiết bị vào/ra phân tán

![Hình 3.18](page_135.png)

**Mô tả sơ đồ:**
*   **BUS TRƯỜNG**: Bus trường (ví dụ: PROFIBUS-DP).
*   **Thiết bị vào/ra phân tán**: Thiết bị chính bao gồm:
    *   **Module giao diện mạng**: Module xử lý giao tiếp vật lý và logic với bus trường.
    *   **Bộ xử lý (CPU)**: Xử lý dữ liệu và điều khiển.
    *   **Các module vào/ra**: Các module chuyên dụng để đọc/thập tín hiệu từ cảm biến hoặc điều khiển động cơ/cơ cấu chấp hành.
*   **Cảm biến/Cơ cấu chấp hành**: Các thiết bị đầu cuối được kết nối thông qua các module vào/ra.
*   **Mạch nguồn**: Cung cấp điện cho toàn bộ hệ thống.
*   **Mạch điều khiển**: Điều khiển hoạt động của các module.
*   **Mạch giao tiếp**: Giao tiếp giữa các module và CPU.
*   **Mạch bảo vệ**: Bảo vệ mạch khỏi nhiễu điện từ và quá áp.
*   **Mạch điều chỉnh**: Điều chỉnh các thông số hoạt động.
*   **Mạch đo lường**: Đo lường các thông số cần thiết.
*   **Mạch ghi nhớ**: Lưu trữ dữ liệu tạm thời.
*   **Mạch hiển thị**: Hiển thị trạng thái hoạt động.
*   **Mạch điều khiển**: Điều khiển hoạt động của các module.
*   **Mạch giao tiếp**: Giao tiếp giữa các module và CPU.
*   **Mạch bảo vệ**: Bảo vệ mạch khỏi nhiễu điện từ và quá áp.
*   **Mạch điều chỉnh**: Điều chỉnh các thông số hoạt động.
*   **Mạch đo lường**: Đo lường các thông số cần thiết.
*   **Mạch ghi nhớ**: Lưu trữ dữ liệu tạm thời.
*   **Mạch hiển thị**: Hiển thị trạng thái hoạt động.
*   **Mạch điều khiển**: Điều khiển hoạt động của các module.
*   **Mạch giao tiếp**: Giao tiếp giữa các module và CPU.
*   **Mạch bảo vệ**: Bảo vệ mạch khỏi nhiễu điện từ và quá áp.
*   **Mạch điều chỉnh**: Điều chỉnh các thông số hoạt động.
*   **Mạch đo lường**:
