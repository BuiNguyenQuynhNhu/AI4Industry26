<!-- PAGE 141 | SOURCE page_141.png | ENGINE qwen_vl -->
# Chương 3: Các thành phần hệ thống mạng

## 3.4 Thiết bị liên kết mạng

Để cho dòng dữ liệu giữa hai phần mạng có thể truyền qua lại cho nhau được người ta sử dụng các thiết bị liên kết đặc biệt. Thông thường thì mỗi phần mạng được thiết lập các giao thức truyền thông riêng, các giao thức này có thể giống nhau hoặc khác so với các phần mạng còn lại. Vấn đề là làm thế nào có thể liên kết hai mạng lại, mà người sử dụng hoàn toàn không phải thiết lập lại giao thức truyền thông. Tùy theo những đặc điểm giống và khác nhau giữa hai phần mạng cần liên kết, có thể thực hiện được bằng cách chọn các loại thiết bị liên kết cho phù hợp trong số các loại kết nối như bộ lặp (repeater), cầu nối (bridge), router và gateway. Những thiết bị liên kết này được chọn theo nhiệm vụ của chúng theo mô hình ISO/OSI.

### 3.4.1 Bộ lặp

Tín hiệu từ một trạm phát ra trên đường truyền khi tới các trạm khác bao giờ cũng bị suy giảm và biến dạng, ít hay nhiều tùy theo đặc tính của cáp truyền và đặc tính tần số của tín hiệu. Chính vì vậy mà sự suy giảm tín hiệu giữa tốc độ truyền (quyết định tần số tối đa) với chiều dài tối đa của dây dẫn. Mặt khác, các chuẩn truyền dẫn như RS-485 cũng qui định chặt chẽ đặc tính điện học của các thiết bị ghép nối (được coi như tải), dẫn đến sự hạn chế về số trạm tham gia. Để mở rộng khoảng cách
