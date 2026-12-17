<!-- PAGE 123 | SOURCE page_123.png | ENGINE qwen_vl -->
# Chương 3: Các thành phần hệ thống mạng

cáp quang có thể đạt tới tốc độ truyền 20Gbit/s. Các hệ thống được lắp đặt thông thường có tốc độ truyền khoảng vài Gbit/s. Sự suy giảm tín hiệu ở đây rất nhỏ, vậy chiều dài cáp dẫn có thể tới hàng chục, thậm chí hàng trăm kilomet mà không cần một bộ lặp hay một bộ khuếch đại tín hiệu.

Một ưu điểm lớn của cáp quang là tính năng kháng nhiễu cũng như tính tương thích điện-từ. Cáp quang không chịu tác động của nhiều ngoại cảnh như trường điện từ, sóng vô tuyến. Ngược lại, bản thân cáp quang cũng hầu như không bức xạ nhiễu ra môi trường xung quanh, vì thế không ảnh hưởng tới hoạt động của các thiết bị khác. Bên cạnh đó, sử dụng cáp quang cũng nâng cao độ bảo mật của thông tin được truyền. Thực tế rất khó có thể gắn bí mật các thiết bị nghe trộm đường truyền mà không gây ra sự giảm tín hiệu một cách đột ngột. Với các thiết bị kỹ thuật đặc biệt người ta có thể dễ dàng xác định được vị trí bị can thiệp.

Nguyên tắc làm việc của cáp quang dựa trên hiện tượng phản xạ toàn phần của ánh sáng tại bề mặt tiếp xúc giữa hai vật liệu có hệ số khúc xạ $n_1$ và $n_2$ khác nhau thỏa mãn điều kiện:

$$\alpha \geq \arctan \left( \frac{n_1}{n_2} \right)$$

với $\alpha$ là góc lệch của tia ánh sáng tới so với đường trục giao, như Hình 3.7 minh họa. Thông thường $n_1$ được chọn lớn hơn $n_2$ khoảng 1%.

![Hình 3.7: Nguyên tắc phản xạ toàn phần ($n_1 > n_2$)](page_123.png)

Một sợi cáp quang bao gồm một sợi lõi, một lớp bọc và một lớp vỏ bảo vệ. Sợi lõi cũng như lớp bọc có thể được làm bằng thủy tinh hoặc chất dẻo trong suốt. Một tia ánh sáng với góc lệch $\varphi$ so với chiều dọc cáp dẫn - tính theo công thức sau - sẽ được nắn đi theo một đường rích rạc đều đặn:

$$\sin \varphi = \sqrt{n_1^2 - n_2^2}$$

Nguyên tắc làm việc của cáp quang được minh họa trên Hình 3.8.
