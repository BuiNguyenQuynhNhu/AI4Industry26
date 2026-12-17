<!-- PAGE 103 | SOURCE page_103.png | ENGINE qwen_vl -->
```markdown
# Chương 2: Cơ sở kỹ thuật

## 2.1. Các loại cáp mạng

### 2.1.1. Cáp đồng trục

Cáp đồng trục là loại cáp được sử dụng phổ biến trong các hệ thống truyền dẫn dữ liệu tốc độ cao. Cấu tạo của cáp bao gồm một dây dẫn trung tâm (core) được bọc bởi lớp cách điện, sau đó là lớp lưới kim loại (shielding) để chống nhiễu điện từ, và cuối cùng là lớp vỏ ngoài (jacket).

**Hình 2.1.** Cấu tạo cáp đồng trục.

| Thành phần | Mô tả | Chức năng |
| :--- | :--- | :--- |
| **Core** | Dây dẫn đồng hoặc nhôm | Truyền tải tín hiệu điện. |
| **Insulation** | Lớp cách điện (thường là PE) | Cách ly giữa lõi và lưới chắn. |
| **Shielding** | Lưới kim loại (bện hoặc dệt) | Chắn nhiễu điện từ (EMI), bảo vệ tín hiệu. |
| **Jacket** | Vỏ nhựa ngoài cùng | Bảo vệ cơ học, chống ẩm, chống ăn mòn. |

Cáp đồng trục thường được chia làm hai loại chính dựa trên đường kính và tần số hoạt động:

*   **Cáp đồng trục dày (Thicknet):** Có đường kính lớn hơn, thường dùng cho mạng LAN cục bộ với băng thông cao (ví dụ: 10 Mbps đến 100 Mbps).
*   **Cáp đồng trục mỏng (Thinnet):** Có đường kính nhỏ hơn, dễ dàng kéo dài qua tường và cửa sổ, phù hợp cho các ứng dụng yêu cầu linh hoạt về bố trí.

Một đặc điểm quan trọng của cáp đồng trục là khả năng chống nhiễu tốt nhờ vào lớp chắn kim loại. Tuy nhiên, việc lắp đặt đòi hỏi kỹ thuật chuyên môn cao hơn so với cáp xoắn đôi, đặc biệt là ở các đầu nối.

### 2.1.2. Cáp xoắn đôi

Cáp xoắn đôi (Twisted Pair - TP) là loại cáp phổ biến nhất hiện nay, được sử dụng rộng rãi trong cả mạng LAN và WAN. Cấu tạo của cáp bao gồm nhiều cặp dây dẫn đồng được xoắn với nhau theo một tỷ lệ nhất định. Việc xoắn giúp giảm thiểu sự cảm ứng chéo (crosstalk) giữa các cặp dây.

Cáp xoắn đôi được phân loại chủ yếu theo số lượng cặp dây và mức độ chống nhiễu:

*   **Cáp xoắn đôi không chắn (Unshielded Twisted Pair - UTP):** Không có lớp chắn kim loại bên ngoài, chỉ có lớp vỏ nhựa bảo vệ. Loại này rẻ tiền, dễ lắp đặt nhưng nhạy cảm với nhiễu điện từ mạnh.
*   **Cáp xoắn đôi có chắn (Shielded Twisted Pair - STP):** Có lớp lưới kim loại bao quanh các cặp dây hoặc toàn bộ bó dây để tăng cường khả năng chống nhiễu.

Các loại cáp xoắn đôi phổ biến nhất được chuẩn hóa bởi TIA/EIA là:

*   **Cat 3:** Hỗ trợ tốc độ tối đa 16 Mbps, thường dùng cho thoại và mạng cũ.
*   **Cat 5:** Hỗ trợ tốc độ lên đến 100 Mbps (Fast Ethernet), trở thành tiêu chuẩn vàng cho các mạng văn phòng trong nhiều năm.
*   **Cat 5e:** Phiên bản cải tiến của Cat 5, hỗ trợ tốt hơn cho nhiễu và đạt tốc độ 1 Gbps (Gigabit Ethernet).
*   **Cat 6:** Hỗ trợ tốc độ 10 Gbps trên khoảng cách ngắn, được thiết kế để chống nhiễu tốt hơn.

**Hình 2.2.** Cấu tạo cáp xoắn đôi.

| Loại cáp | Số cặp dây | Đặc điểm nổi bật | Ứng dụng chính |
| :--- | :--- | :--- | :--- |
| **UTP** | Nhiều cặp | Rẻ, dễ lắp đặt, ít nhiễu | Mạng LAN văn phòng, Internet gia đình. |
| **STP** | Nhiều cặp | Chống nhiễu tốt, đắt hơn | Khu vực công nghiệp, môi trường nhiễu cao. |
| **Cat 5e** | 4 cặp | Đạt chuẩn Gigabit Ethernet | Mạng doanh nghiệp, trung tâm dữ liệu. |
| **Cat 6** | 4 cặp | Tốc độ cao, chống nhiễu vượt trội | Mạng tốc độ cao, hạ tầng mới. |

Trong thực tế, cáp UTP Cat 5e và Cat 6 đang dần thay thế hoàn toàn các loại cáp cũ hơn do chi phí thấp và hiệu suất vượt trội.

### 2.1.3. Cáp quang

Cáp quang (Optical Fiber) là loại cáp sử dụng ánh sáng để truyền dẫn thông tin, thay vì dòng điện như các loại cáp đồng. Cấu tạo của sợi quang
