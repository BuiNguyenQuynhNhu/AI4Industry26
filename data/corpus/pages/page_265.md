<!-- PAGE 265 | SOURCE page_265.png | ENGINE qwen_vl -->
# Chương 5: Một số vấn đề trong tích hợp hệ thống

tán mà không bị phụ thuộc vào mạng công nghiệp cụ thể. Trong thời điểm hiện nay, OPC cũng như COM tuy mới được thực hiện trên nền Windows, song đã có nhiều cố gắng để phổ biến sang các hệ điều hành thông dụng khác.

Chính vì OPC được xây dựng trên cơ sở mô hình thành phần COM, nên có thể sử dụng qua nhiều phương pháp khác nhau, bằng nhiều ngôn ngữ lập trình khác nhau. Để khai thác một cách thật hiệu quả các dịch vụ OPC, người lập trình phải hiểu khá rõ về công nghệ hướng đối tượng và phần mềm thành phần nói chung và COM nói riêng.

Với mục đích ban đầu là thay thế cho các dạng phần mềm kết nối như trình điều khiển vào/ra (I/O-Divers) và DDE, OPC qui định một số giao diện chuẩn cho các chức năng như:

*   Khai thác, truy nhập dữ liệu quá trình (Data Access) từ nhiều nguồn khác nhau (PLC, các thiết bị trường, bus trường, cơ sở dữ liệu,...).
*   Xử lý sự kiện và sự cố (Event and Alarm).
*   Truy nhập dữ liệu quá khứ (Historical Access).
*   Trao đổi dữ liệu giữa các hệ thống công cụ phần mềm (Data Exchange).

Trong tương lai OPC sẽ hỗ trợ các chức năng khác như an toàn hệ thống (Security) và điều khiển mẻ (Batch). OPC sử dụng cơ chế COM/COM để cung cấp các dịch vụ truyền thông cho tất cả các ứng dụng hỗ trợ COM. Có thể kể ra hàng loạt các ưu điểm của việc sử dụng OPC như:

*   Cho phép các ứng dụng khai thác, truy nhập dữ liệu theo một cách đơn giản, thống nhất.
*   Hỗ trợ truy nhập dữ liệu theo cơ chế hỏi tuần tự (polling) hoặc theo sự kiện (event-driven).
*   Được tối ưu cho việc sử dụng trong mạng công nghiệp.
*   Kiến trúc không phụ thuộc vào nhà cung cấp thiết bị
*   Linh hoạt và hiệu suất cao
*   Sử dụng được từ hầu hết các công cụ phần mềm SCADA thông dụng, hoặc bằng một ngôn ngữ bậc cao (C++, Visual Basic, Delphi,...).
