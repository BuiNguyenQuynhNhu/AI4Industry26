<!-- PAGE 93 | SOURCE page_093.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.7.2 NRZ, RZ

**Hình 2.27:** Mã hóa bit NRZ và RZ

| Tiêu chí | NRZ (Non-Return To Zero) | RZ (Return to Zero) |
| :--- | :--- | :--- |
| **Định nghĩa** | Là một trong những phương pháp được sử dụng phổ biến nhất trong các hệ thống bus trường. | Là phương pháp điều chế biên độ xung. |
| **Cơ chế mã hóa** | Bit 0 và 1 được mã hóa với hai mức biên độ tín hiệu khác nhau, mức tín hiệu này không thay đổi trong suốt chu kỳ bit T (một nhịp bus). | Bit 0 và 1 được mã hóa với hai mức biên độ tín hiệu khác nhau, mức tín hiệu này thay đổi ngay giữa chu kỳ bit T. |
| **Tên gọi** | Được sử dụng bởi mức tín hiệu không quay trở về không sau mỗi nhịp. | Quay trở về mức 0 giữa mỗi chu kỳ bit. |
| **Các khả năng thể hiện hai mức** | - Điện áp dương<br>- Điện áp âm và đất<br>- Điện áp âm và điện áp dương cùng giá trị (tín hiệu lưỡng cực) | - Điện áp dương<br>- Điện áp âm và đất<br>- Điện áp âm và điện áp dương cùng giá trị (tín hiệu lưỡng cực) |
| **Ưu điểm** | Tín hiệu có tần số thường thấp hơn nhiều so với tần số nhịp bus. Phương pháp này không thích hợp cho việc đồng bộ hóa, bởi một dãy bit 0 hoặc 1 liên tục không làm thay đổi mức tín hiệu. Tín hiệu không được triệt tiêu dòng một chiều, ngay cả khi sử dụng tín hiệu lưỡng cực, nên không có khả năng đồng tài nguồn. | - Có thể đồng bộ hóa.<br>- Giảm nhiễu do dòng một chiều.<br>- Dễ dàng lọc nhiễu. |
| **Nhược điểm** | Không thích hợp cho việc đồng bộ hóa.<br>Không có khả năng đồng tài nguồn. | - Khó thực hiện.<br>- Cần mạch phức tạp để tạo ra xung RZ. |
| **Ứng dụng** | Được sử dụng rộng rãi trong các hệ thống truyền thông số. | Được sử dụng trong các hệ thống truyền thông số yêu cầu đồng bộ hóa cao. |
| **Biểu diễn** | ![NRZ Waveform](img/page_093.png) | ![RZ Waveform](img/page_093.png) |
