<!-- PAGE 221 | SOURCE page_221.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

Chiều dài tổng cộng của cáp truyền cho phép tối đa là 100 mét. Với các khoảng cách lớn hơn, cần sử dụng các bộ lặp (repeater) hoặc bộ mở rộng (extender). Số trạm tối đa trong một mạng là 31, tương ứng với tối đa 124 thiết bị (mỗi trạm tổ ghép nối được tối đa 4 thiết bị). Có nghĩa là, thực hiện truyền hai chiều sẽ cho phép một trạm chủ quản lý tối đa 124 kênh vào và 124 kênh ra. Tốc độ truyền được qui định là 167 kbit/s, tương đương với thời gian bit là 6 µs.

Trên Hình 4.28 là sơ đồ một cấu hình mạng AS-i tiêu biểu, sử dụng các sản phẩm của hãng Siemens. Một bộ điều khiển khá trình S7-300 với module CP 342-2 đóng vai trò là trạm chủ. Mỗi module tích cực chứa các vi mạch Slave-ASIC có thể ghép nối với 4 cảm biến/cơ cấu chấp hành thông thường. Ngược lại, một module thụ động chỉ có vai trò là một bộ chia kênh cho các thiết bị có tích hợp vi mạch giao diện mạng,

## Hình 4.28: Ví dụ cấu hình mạng AS-i

![Hình 4.28: Ví dụ cấu hình mạng AS-i](img/page_221.png)

Về cáp truyền, AS-i qui định hai loại là cáp dẫn điện thông thường (cáp tròn) và cáp AS-i đặc biệt (cáp dẹt). Trong khi cáp tròn thông thường để kiếm và giá thành thấp, thì loại cáp dẹt có ưu điểm là dễ lắp đặt. Đường
