<!-- PAGE 45 | SOURCE page_045.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

ngăn cách mạch vòng ra làm hai phần, và tín hiệu chỉ được truyền theo một chiều, nên biện pháp tránh xung đột tín hiệu thực hiện đơn giản hơn.

## Hình 2.9: Cấu trúc mạch vòng

Trên Hình 2.9 có hai kiểu mạch vòng được minh họa:

*   Với kiểu mạch vòng không có điều khiển trung tâm, các trạm đều bình đẳng như nhau trong quyền nhận và phát tín hiệu. Như vậy việc kiểm soát đường dẫn sẽ do các trạm tự phân chia.
*   Với kiểu có điều khiển trung tâm, một trạm chủ sẽ đảm nhiệm vai trò kiểm soát việc truy nhập đường dẫn.

Cấu trúc mạch vòng thực chất dựa trên cơ sở liên kết điểm-điểm, vì vậy thích hợp cho việc sử dụng các phương tiện truyền tín hiệu hiện đại như cáp quang, tia hồng ngoại, v.v. Việc gắn địa chỉ cho các thành viên trong mạng cũng có thể do một trạm chủ thực hiện một cách hoàn toàn tự động, căn cứ vào thứ tự sắp xếp vật lý của các trạm trong mạch vòng.

Một ưu điểm tiếp theo của cấu trúc mạch vòng là khả năng xác định vị trí xảy ra sự cố, ví dụ đứt dây hay một trạm ngừng làm việc. Tuy nhiên, sự hoạt động bình thường của mạng còn trong trường hợp này chỉ có thể tiếp tục với một đường dây dự phòng như ở FDDI. Hình 2.10 mô tả cách giải quyết trong trường hợp sự cố do đường dây (a) và sự cố tại một trạm (b).

Trong trường hợp thứ nhất, các trạm lân cận với điểm xảy ra sự cố sẽ tự phát hiện lỗi đường dây và tự động chuyển mạch sang đường dây phụ, đi vòng qua vị trí bị lỗi (by-pass). Đường cong in nét đậm biểu diễn mạch kín sau khi dùng biện pháp by-pass. Trong trường hợp thứ hai, khi một trạm bị hỏng, hai trạm lân cận sẽ tự đầu tắt, chuyển sang cấu hình giống như daisy-chain.

[FIGURE:p29_f1 | img:page_045.png]
**Hình 2.9:** Cấu trúc mạch vòng. a) Không có điều khiển trung tâm. b) Có điều khiển trung tâm.

[FIGURE:p29_f2 | img:page_045.png]
**Hình 2.10:** Giải quyết sự cố trong mạch vòng. a) Sự cố do đường dây. b) Sự cố tại một trạm.
