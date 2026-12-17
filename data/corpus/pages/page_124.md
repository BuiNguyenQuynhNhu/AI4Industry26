<!-- PAGE 124 | SOURCE page_124.png | ENGINE qwen_vl -->
# 3.1 Phương tiện truyền dẫn

## 3.1.1 Cáp quang sợi thủy tinh

### Nguyên lý hoạt động của cáp quang

![Hình 3.8: Nguyên tác làm việc của cáp quang](page_124.png)

**Hình 3.8:** Nguyên tác làm việc của cáp quang

Tỉ lệ của các hệ số khúc xạ cũng như đường kính của sợi lõi và lớp bọc ảnh hưởng tới đặc tính đường đi của tia ánh sáng. Người ta phân loại cáp quang sợi thủy tinh thành hai nhóm chính sau:

*   **Sợi đa chế độ (Multimode Fiber, MMF):** Sợi quang nhiều kiểu sóng, tín hiệu truyền đi là các tia laser có tần số không thuần nhất. Các LED được sử dụng trong các bộ phát. Hiện tượng tán xạ gây khó khăn trong việc nâng cao tốc độ truyền và chiều dài cáp dẫn. Khả năng truyền hạn chế trong phạm vi Gbit/s * km.
*   **Sợi đơn chế độ (Single-Mode Fiber, SMF):** Sợi quang một kiểu sóng, tín hiệu truyền đi là các tia laser có tần số thuần nhất. Các diot laze được sử dụng trong các bộ phát. Tốc độ truyền có thể đạt tới hàng trăm Gbit/s ở khoảng cách 1km.

Nhóm thứ nhất cũng được chia tiếp thành hai loại: Sợi có hệ số bước (Step Index Fiber) và sợi có hệ số dốc (Gradient Index Fiber). Bảng 3.2 tóm tắt một số đặc tính và thông số tiêu biểu của ba loại cáp quang này.

Bên cạnh sợi thủy tinh, một số loại sợi chất dẻo cũng được sử dụng tương đối rộng rãi. Sợi chất dẻo cho phép truyền với tốc độ thấp (khoảng vài chục tới vài trăm Mbit/s) và khoảng cách truyền ngắn (tối đa 80m), nhưng giá thành thấp và lắp đặt dễ dàng hơn nhiều.

Trên Hình 3.9 là hình ảnh một ví dụ sản phẩm cáp sợi thủy tinh công nghiệp loại duplex. Thông thường, mỗi kênh thu hoặc phát sử dụng một sợi riêng biệt, vì thế để có thể truyền tín hiệu theo hai chiều mới cáp cần có hai lõi sợi bên trong. Lưu ý rằng, cáp quang chỉ hỗ trợ phương pháp liên kết điểm-điểm, vì thế các cấu trúc mạng được sử dụng phổ biến là hình sao hoặc cấu trúc vòng (tích cực).

### Bảng 3.2: Đặc tính và thông số tiêu biểu của ba loại cáp quang

| Đặc tính | Sợi đa chế độ (MMF) | Sợi đơn chế độ (SMF) | Sợi chất dẻo (Plastic Optical Fiber - POF) |
| :--- | :--- | :--- | :--- |
| **Lõi (Core)** | Đa chế độ | Đơn chế độ | Đa chế độ |
| **Vật liệu** | Silica (SiO₂) | Silica (SiO₂) | Polymethyl methacrylate (PMMA) |
| **Chiều dày lõi** | 50 µm hoặc 62.5 µm | 8.3 µm | 0.9 mm |
| **Chiều dày lớp bọc** | 125 µm | 125 µm | 0.9 mm |
| **Tần số tối đa** | ~10 GHz | > 100 GHz | < 1 GHz |
| **Khoảng cách tối đa** | ~2 km | > 100 km | < 100 m |
| **Tốc độ truyền** | ~100 Mbps | > 1 Gbps | ~100 Mbps |
| **Ứng dụng** | Mạng LAN, Data Center | Mạng WAN, Backbone | Hệ thống gia đình, Audio/Video |

### Hình 3.9: Ví dụ sản phẩm cáp sợi thủy tinh công nghiệp loại duplex

![Hình 3.9: Ví dụ sản phẩm cáp sợi thủy tinh công nghiệp loại duplex](page_124.png)

**Hình 3.9:** Ví dụ sản phẩm cáp sợi thủy tinh công nghiệp loại duplex

Cấu trúc của cáp bao gồm:
*   **Hai lõi sợi bên trong:** Mỗi lõi phục vụ cho một kênh thu hoặc phát riêng biệt.
*   **Các lớp bảo vệ:** Bao gồm lớp nhúng, lớp chống nước, lớp chống cháy và lớp vỏ ngoài.
*   **Các phụ kiện:** Dây buộc, dây kéo, và các thiết bị cố định.
