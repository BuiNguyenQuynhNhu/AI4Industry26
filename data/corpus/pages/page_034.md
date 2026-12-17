<!-- PAGE 34 | SOURCE page_034.png | ENGINE qwen_vl -->
# 2.1 Các khái niệm cơ bản

## Thời gian lan truyền tín hiệu

Thời gian lan truyền tín hiệu là thời gian cần để một tín hiệu phát ra từ một đầu dây lan truyền tới đầu dây khác, phụ thuộc vào chiều dài và cấu tạo dây dẫn. Tốc độ lan truyền tín hiệu chính là tốc độ truyền sóng điện từ. Tuy nhiên, trong môi trường kim loại hoặc sợi quang học, giá trị này sẽ nhỏ hơn tốc độ truyền sóng điện từ hay tốc độ ánh sáng trong môi trường chân không. Ta có:

$$T_s = l/(k*c), \text{với}$$

*   $T_s$: là thời gian lan truyền tín hiệu,
*   $l$: là chiều dài dây dẫn,
*   $c$: là tốc độ ánh sáng trong chân không ($300.000.000m/s$) và
*   $k$: biểu thị hệ số giảm tốc độ truyền, được tính theo công thức:

$$k = \frac{1}{\sqrt{\varepsilon}}, \text{với } \varepsilon \text{ là hằng số điện môi của lớp cách ly}$$

Đối với các loại cáp có lớp bọc cách ly là Polyethylen với hằng số điện môi $\varepsilon = 2.3$, ta có hệ số $k \approx 0.67$. Hệ số này cũng đúng với môi trường truyền là cáp quang và thường được dùng một cách tổng quát để tính toán giá trị tương đối của thời gian lan truyền tín hiệu trong nhiều phép đánh giá. Như vậy $T_s$ sẽ chỉ còn phụ thuộc vào chiều dài dây dẫn:

$$T_s (\text{giây}) = l (\text{mét})/200.000.000$$

Lưu ý rằng, thời gian lan truyền tín hiệu không có quan hệ trực tiếp với tốc độ truyền thông. Tuy nhiên, tính năng thời gian của một hệ thống truyền thông phụ thuộc cả vào hai thông số này, trong khi một số phương pháp truyền thông đòi hỏi sự trao đổi ràng buộc giữa chúng. Ví dụ, ta không thể đồng thời tăng chiều dài dây dẫn và tốc độ truyền thông một cách tùy ý.

### 2.1.3 Tính năng thời gian thực

Tính năng thời gian thực là một trong những đặc trưng quan trọng nhất đối với các hệ thống tự động hóa nói chung và các hệ thống bus trường nói riêng. Sự hoạt động bình thường của một hệ thống kỹ thuật làm việc trong thời gian thực không chỉ phụ thuộc vào độ chính xác, đúng đắn của các kết quả đầu ra, mà còn phụ thuộc vào thời điểm đưa ra kết quả. Một hệ thống có tính năng thời gian thực không nhất thiết phải có phản ứng thật
