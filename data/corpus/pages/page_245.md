<!-- PAGE 245 | SOURCE page_245.png | ENGINE qwen_vl -->
Chương 4: Các hệ thống bus truyền dẫn

gửi lại. Nếu hai trạm nguồn nhiên cùng chọn một khoảng thời gian, hoặc có sự xung đột mỗi với một trạm thứ ba, thì số khe thời gian lựa chọn chờ sẽ là 0, 1, 2 hoặc 3. Sau lần xung đột thứ i, số khe thời gian chọn ngang nhiên nằm trong khoảng từ 0 tới $2^i - 1$. Tuy nhiên, sau mỗi lần xung đột, số khe thời gian chờ tối đa sẽ được giảm ở con số 1023. Sau 16 lần xung đột tiếp, các trạm sẽ coi là lỗi hệ thống và báo trở lại lớp giao thức phía trên. Thuật toán nổi tiếng này được gọi là Binary Exponential Backoff (BEB).

### 4.8.6 Hiệu suất đường truyền và tính năng thời gian thực

Với giả thiết tài tương đối lớn và không thay đổi, hiệu suất đường truyền tới ưu trong mạng Ethernet được xác định theo công thức (11)

$$H_{eff} = \frac{1}{1 + 2evl/cn},$$

với e là giá trị tới ưu cho số khe thời gian tranh chấp trên một khung, v là tốc độ truyền, l là chiều dài dây dẫn, c là tốc độ lan truyền tín hiệu và n là chiều dài trung bình của một khung tính bằng bit. Hiệu suất tới ưu là một giá trị lý tưởng, chỉ đạt được khi đường truyền được sử dụng liên tục và hầu như không có xung đột trên đường truyền. Khi số lượng trạm tăng lên, nếu không có sự điều khiển ở lớp giao thức phía trên thì hiệu suất sẽ giảm đi đáng kể. Trên Hình 4.44 là đồ thị mô tả quan hệ giữa hiệu suất đường truyền và số lượng trung bình các trạm đồng thời chờ gửi thông tin.

Lưu ý, số trạm ghi trên trục hoành không phải là số trạm trong mạng. Hiệu suất thực tế rất khó có thể xác định một cách chính xác cho một cầu hình mang.

Như vậy, việc tăng tốc độ hoặc khoảng cách truyền đều dẫn tới giảm giá trị hiệu suất tới ưu. Nhưng điều đó không có nghĩa là tăng tốc độ truyền sẽ ảnh hưởng xấu tới tính năng thời gian thực của hệ thống. Lưu ý sự khác nhau giữa hiệu suất sử dụng đường truyền (tới ưu) và tính năng thời gian thực của hệ thống. Mắc dù phương pháp truy nhập bus là ngầu nhiên, tính năng thời gian thực có thể cải thiện rất nhiều nếu cơ chế giao tiếp của các lớp trên được thiết kế hợp lý. Cụ thể, thông qua cơ chế giao tiếp phía trên các ta có thể bổ sung biện pháp kiểm soát truy nhập và tránh được xung đột. Ví dụ, trong một mạng cấp thấp có thể thực hiện cơ chế giao tiếp chú/tổ và hồi tuần tự. Nếu chỉ có một trạm chủ thì việc xảy ra xung đột sẽ không xảy ra, trừ trường hợp có các thông báo đột xuất. Nếu số lượng trạm
