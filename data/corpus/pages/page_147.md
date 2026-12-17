<!-- PAGE 147 | SOURCE page_147.png | ENGINE qwen_vl -->
# Chương 3: Các thành phần hệ thống mạng

Thông thường, các bộ nối chỉ có chức năng thích ứng giao diện cơ học. Đối với một mạng cáp quang, các bộ nối thường phức tạp hơn rất nhiều. Bên cạnh việc thực hiện việc chuyển đổi qua lại giữa các tín hiệu điện và quang, một số bộ nối quang còn có chức năng cách ly và by-pass để có thể tách một trạm ra khỏi mạng trong trường hợp có sự cố trên trạm.

## Bộ chia (hub)

Trong một mạng hoặc một phần mạng có cấu trúc hình sao, một trạm trung tâm đóng vai trò trung chuyển thông tin một cách thụ động được gọi là bộ chia (hub, tap, ports,...). Giống như một ổ chia điện, bộ chia chỉ có chức năng đơn thuần là phân chia và chuyển tiếp thông tin từ một cổng sang tất cả các cổng còn lại. Nguyên tắc làm việc của bộ chia được minh họa trên **Hình 3.28**. Ví dụ, thông tin từ trạm 2 gửi cho một trạm bất kỳ cũng sẽ được chuyển tới tất cả các trạm khác. Vì vậy, tuy cấu trúc về mặt vật lý ở đây là hình sao, nhưng cấu trúc về mặt logic lại là dạng bus.

Lưu ý rằng trong một số mạng đơn giản, ví dụ DeviceNet hoặc AS-Interface, một module vào/ra cũng có thể kết hợp đóng vai trò một bộ chia.

[FIGURE:p38_f1 | img:page_147.png]

**Hình 3.28:** Nguyên tắc làm việc của bộ chia và bộ chuyển mạch

## Bộ chuyển mạch (switch)

Một bộ chuyển mạch được sử dụng để ghép nối nhiều thiết bị vào mạng, tương tự như một bộ chia. Khác với một bộ chia, một bộ chuyển mạch đóng vai trò chủ động, kiểm soát toàn bộ các hoạt động giao tiếp trong mạng. Thông tin từ một trạm gửi tới một trạm khác không được chuyển tới các cổng khác ngoài cổng tương ứng với trạm đích. **Hình 3.28** bên phải minh họa nguyên tắc hoạt động của một bộ chuyển mạch. Một bức điện từ trạm 2 gửi cho trạm 4 chỉ được chuyển tới cổng tương ứng với trạm 4. Cơ chế này giúp cho hạn chế xung đột trên đường truyền, đặc biệt với các phương pháp truy nhập bus ngẫu nhiên.
