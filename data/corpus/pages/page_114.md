<!-- PAGE 114 | SOURCE page_114.png | ENGINE qwen_vl -->
# 2.9 Kỹ thuật truyền dẫn

## 2.9.1 Giới thiệu

Kỹ thuật truyền dẫn trong hệ thống điều khiển công nghiệp thường sử dụng các phương thức truyền dẫn khác nhau tùy thuộc vào yêu cầu về khoảng cách, tốc độ dữ liệu, độ tin cậy và môi trường làm việc. Các phương thức phổ biến bao gồm truyền dẫn qua dây điện, sóng vô tuyến và quang học.

### Truyền dẫn qua dây điện

Truyền dẫn qua dây điện là phương thức được sử dụng rộng rãi nhất do chi phí thấp và dễ dàng triển khai. Tuy nhiên, nó gặp nhiều hạn chế như nhiễu điện từ, giới hạn khoảng cách và khả năng chống chọi với các điều kiện môi trường khắc nghiệt.

#### Các loại cáp thường dùng

| Loại cáp | Đặc điểm | Ứng dụng |
|----------|----------|----------|
| Cáp đồng trục | Có lớp vỏ bảo vệ tốt, chống nhiễu cao | Truyền dẫn khoảng cách xa, tần số cao |
| Cáp xoắn đôi | Giá rẻ, dễ lắp đặt nhưng dễ bị nhiễu | Truyền dẫn ngắn, tốc độ thấp |
| Cáp quang | Không bị nhiễu điện từ, tốc độ cao, khoảng cách xa | Truyền dẫn trong môi trường nhiễu mạnh, tốc độ cao |

### Truyền dẫn sóng vô tuyến

Truyền dẫn sóng vô tuyến cho phép truyền dữ liệu mà không cần dây dẫn, phù hợp cho các ứng dụng di động hoặc nơi không thể kéo dây. Tuy nhiên, nó phụ thuộc vào điều kiện thời tiết và có thể bị ảnh hưởng bởi các vật cản.

### Truyền dẫn quang học

Truyền dẫn quang học sử dụng ánh sáng để truyền dữ liệu qua sợi quang. Phương thức này có ưu điểm vượt trội về tốc độ, khoảng cách và khả năng chống nhiễu so với các phương thức khác.

## 2.9.2 Các thông số kỹ thuật quan trọng

Khi lựa chọn phương thức truyền dẫn, cần xem xét các thông số kỹ thuật sau:

- **Tốc độ truyền dẫn**: Số lượng bit truyền đi trong một đơn vị thời gian.
- **Khoảng cách truyền dẫn**: Khoảng cách tối đa mà tín hiệu vẫn duy trì chất lượng.
- **Độ trễ**: Thời gian từ khi gửi đến khi nhận được tín hiệu.
- **Độ tin cậy**: Khả năng duy trì hoạt động ổn định trong điều kiện vận hành.

Các thông số này sẽ quyết định việc lựa chọn phương thức truyền dẫn phù hợp cho từng ứng dụng cụ thể.
