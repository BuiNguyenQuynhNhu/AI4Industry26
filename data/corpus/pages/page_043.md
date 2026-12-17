<!-- PAGE 43 | SOURCE page_043.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

line) để đến đường trục (trunk-line). Còn mạch vòng không tích cực thực chất chỉ khác với trunk-line/drop-line ở chỗ đường truyền được kép kín.

Bên cạnh việc tiết kiệm dây dẫn thì tính đơn giản, dễ thực hiện là những ưu điểm chính của cấu trúc bus, nhờ vậy mà cấu trúc này phổ biến nhất trong các hệ thống mạng truyền thông công nghiệp. Trường hợp một trạm không làm việc (do hỏng hóc, do cắt nguồn,...) không ảnh hưởng tới phần mạng còn lại. Một số hệ thống còn cho việc tách một trạm ra khỏi mạng hoặc thay thế một trạm trong khi cả hệ thống vẫn hoạt động bình thường.

Tuy nhiên việc dùng chung một đường dẫn đòi hỏi một phương pháp phân chia thời gian sử dụng thích hợp để tránh xung đột tín hiệu - gọi là phương pháp truy nhập môi trường hay truy nhập bus. Nguyên tắc truyền thông được thực hiện như sau: tại một thời điểm nhất định chỉ có một thành viên trong mạng được gửi tín hiệu, còn các thành viên khác chỉ có quyền nhận.

[FIGURE:p28_f1 | img:page_28.png]

Hình 2.8: Các cấu trúc dạng bus
