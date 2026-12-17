<!-- PAGE 35 | SOURCE page_035.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

nhanh, mà quan trọng hơn là phải có phản ứng kịp thời đối với các yêu cầu, tác động bên ngoài. Như vậy, một hệ thống truyền thông có tính năng thời gian thực phải có khả năng truyền tải thông tin một cách tin cậy và kịp thời với yêu cầu của các đối tác truyền thông. Tính năng thời gian thực của một hệ thống điều khiển phân tán phụ thuộc rất nhiều vào hệ thống bus thường được dùng.

Để đảm bảo tính năng thời gian thực, một hệ thống bus phải có những đặc điểm sau đây:

*   **Độ nhanh nhạy:** Tốc độ truyền thông hữu ích phải đủ nhanh để đáp ứng nhu cầu trao đổi dữ liệu trong một giải pháp cụ thể.
*   **Tính tiên định:** Dự đoán trước được về thời gian phản ứng tiêu biểu và thời gian phản ứng chậm nhất với yêu cầu của từng trạm.
*   **Độ tin cậy, kịp thời:** Đảm bảo tổng thời gian cần cho việc vận chuyển dữ liệu một cách tin cậy giữa các trạm nằm trong một khoảng xác định.
*   **Tính bền vững:** Có khả năng xử lý sự cố một cách thích hợp để không gây hại thêm cho toàn bộ hệ thống.

Rõ ràng, khả năng thỏa mãn yêu cầu về thời gian thực phụ thuộc vào bài toán ứng dụng cụ thể. Một mạng công nghiệp có tính năng thời gian thực không có nghĩa là sẽ thích ứng với mọi ứng dụng đòi hỏi về thời gian thực. Nhiệm vụ của người thiết kế hệ thống là phải lựa chọn và thiết kế một giải pháp thích hợp để thỏa mãn yêu cầu này trên cơ sở phân tích các tính năng kỹ thuật liên quan, dưới điều kiện ràng buộc là giá thành chi phí.

## 2.2 Chế độ truyền tải

Chế độ truyền tải được hiểu là phương thức các bit dữ liệu được chuyển giữa các đối tác truyền thông. Nhìn nhận từ các góc độ khác nhau ta có thể phân biệt các chế độ truyền tải như sau:

*   Truyền bit song song hoặc truyền bit nối tiếp
*   Truyền đồng bộ hoặc không đồng bộ
*   Truyền một chiều hay đơn công (simplex), hai chiều toàn phần, hai chiều đồng thời hay song công (duplex, full-duplex) hoặc hai chiều gián đoạn hay bán song công (half-duplex)
*   Truyền tải dài cơ sở, truyền tải dài mang và truyền tải dài rộng.

[FIGURE:p22_f1 | img:page_035.png]
**Hình 2.1:** Các chế độ truyền tải.
*Cấu trúc:* Sơ đồ so sánh ba phương thức truyền tải cơ bản: Song song, Nối tiếp và Đồng bộ/Không đồng bộ.
*Nhãn chữ:* "Song song", "Nối tiếp", "Đồng bộ", "Không đồng bộ".
*Thứ tự:* Liệt kê theo thứ tự ưu tiên trong sách.
