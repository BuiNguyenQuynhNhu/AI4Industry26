<!-- PAGE 154 | SOURCE page_154.png | ENGINE qwen_vl -->
# 4.1 PROFIBUS

hạn chế, vì thế số lượng thiết bị trường có thể ghép nối tối đa thông thường là 8-10. Số lượng bộ lập tối đa là 4, tức 5 đoạn mạng. Với chiều dài tối đa một đoạn mạng là 1900m, tổng chiều dài của mạng sử dụng kỹ thuật MBP có thể lên tới 9500m.

## 4.1.3 Truy nhập bus

PROFIBUS phân biệt hai loại thiết bị chính là trạm chủ (master) và trạm tớ (slave). Các trạm chủ có khả năng kiểm soát truyền thông trên bus. Một trạm chủ có thể gửi thông tin khi nó giữ quyền truy nhập bus. Một trạm chủ được gọi là trạm tích cực. Các trạm tớ chỉ được truy nhập bus khi có yêu cầu của trạm chủ. Một trạm tớ phải thực hiện ít dịch vụ hơn, tức xử lý giao thức đơn giản hơn so với các trạm chủ, vì vậy giá thành thường thấp hơn nhiều. Một trạm tớ còn được gọi là trạm thụ động.

Hai phương pháp truy nhập bus có thể được áp dụng độc lập hoặc kết hợp là Token-Passing và Master/Slave. Nếu áp dụng độc lập, Token-Passing thích hợp với các mạng FMS dùng ghép nối các thiết bị điều khiển và máy tính giám sát đẳng quyền, trong khi Master/Slave thích hợp với việc trao đổi dữ liệu giữa một thiết bị điều khiển với các thiết bị trường cấp dưới sử dụng mạng DP hoặc PA. Khi sử dụng kết hợp (Hình 4.2), nhiều trạm tích cực có thể tham gia giả giữ Token. Một trạm tích cực nhận được Token sẽ đóng vai trò là chủ để kiểm soát việc giao tiếp với các trạm tớ nó quản lý, hoặc có thể tự do giao tiếp với các trạm tích cực khác trong mạng.

![Hình 4.2: Cấu hình Multi-Master trong PROFIBUS](img/page_154.png)

**Hình 4.2:** Cấu hình Multi-Master trong PROFIBUS
