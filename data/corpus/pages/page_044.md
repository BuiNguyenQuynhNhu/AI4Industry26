<!-- PAGE 44 | SOURCE page_044.png | ENGINE qwen_vl -->
# 2.3 Cấu trúc mạng

Ngoài việc cần phải kiểm soát truy nhập môi trường, cấu trúc bus có những nhược điểm sau:

*   Một tín hiệu gửi đi có thể tới tất cả các trạm và theo một trình tự không kiểm soát được, vì vậy phải thực hiện phương pháp gán địa chỉ (logic) theo kiểu thủ công cho từng trạm. Trong thực tế, công việc gán địa chỉ này gây ra không ít khó khăn.
*   Tất cả các trạm đều có khả năng phát và phải luôn luôn “nghe” đường dẫn để phát hiện ra một thông tin có phải gửi cho mình hay không, nên phải được thiết kế sao cho đủ tải với số trạm tối đa. Đây chính là lý do để phải chế số trạm trong một đoạn mạng. Khi cần mở rộng mạng, phải dùng thêm bộ lặp.
*   Chiều dài dây dẫn thường tương đối dài, vì vậy đối với cấu trúc đường thẳng xảy ra hiện tượng phản xạ tại mỗi đầu dây làm giảm chất lượng của tín hiệu. Để khắc phục vấn đề này người ta chặn hai đầu dây bằng hai trở đầu cuối. Việc sử dụng các trở đầu cuối cũng làm tăng tải của hệ thống.
*   Trường hợp đường dẫn bị đứt, hoặc do ngắn mạch trong phần kết nối bus của một trạm bị hỏng đều dẫn đến ngừng hoạt động của cả hệ thống. Việc định vị lỗi ở đây cũng gặp rất nhiều khó khăn.
*   Cấu trúc đường thẳng, liên kết đa điểm gây khó khăn trong việc áp dụng các công nghệ truyền tín hiệu mới như sử dụng cáp quang.

Một số ví dụ mạng công nghiệp tiêu biểu có cấu trúc bus là PROFIBUS, CAN, WorldFIP, Foundation Fieldbus, LonWorks, AS-i và Ethernet.

## 2.3.2 Cấu trúc mạch vòng (tích cực)

Cấu trúc mạch vòng được thiết kế sao cho các thành viên trong mạng được nối từ điểm này đến điểm kia một cách tuần tự trong một mạch vòng khép kín. Mỗi thành viên đều tham gia tích cực vào việc kiểm soát dòng tín hiệu. Khác với cấu trúc đường thẳng, ở đây tín hiệu được truyền đi theo một chiều qui định. Mỗi trạm nhận được dữ liệu từ trạm đứng trước và chuyển tiếp sang trạm lân cận đứng sau. Quá trình này được lặp lại tới khi dữ liệu quay trở về trạm đã gửi, nó sẽ được hủy bỏ.

Ưu điểm cơ bản của mạng cấu trúc theo kiểu này là mỗi một nút đồng thời có thể là một bộ khuếch đại, do vậy khi thiết kế mạng theo kiểu cấu trúc vòng có thể thực hiện với khoảng cách và số trạm rất lớn. Mỗi trạm có khả năng vừa nhận vừa phát tín hiệu cùng một lúc. Bởi mỗi thành viên
