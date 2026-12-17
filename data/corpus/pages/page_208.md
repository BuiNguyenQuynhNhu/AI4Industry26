<!-- PAGE 208 | SOURCE page_208.png | ENGINE qwen_vl -->
```markdown
# 4.5 INTERBUS

INTERBUS là một phát triển riêng của hãng Phoenix Contact, nhưng đã nhanh chóng thành công trên cả phương diện ứng dụng và chuẩn hóa. Ưu thế đặc biệt của INTERBUS là khả năng kết nối nhiều chủng loại thiết bị khác nhau và giá thành vừa phải, trong khi các đặc tính thời gian không thua kém các hệ thống khác. INTERBUS có thể dùng xuyên suốt cho một hệ thống tự động hóa phân tán phức tạp, không phụ thuộc vào mô hình phân cấp. Tuy nhiên, trọng tâm ứng dụng của INTERBUS nằm ở cấp chấp hành trong các hệ thống tự động hóa xí nghiệp, vì vậy được xếp vào phạm trù bus cảm biến/chấp hành. Đặc biệt, kết hợp với xu hướng điều khiển dùng máy tính cá nhân, INTERBUS là một giải pháp rất đáng quan tâm.

## 4.5.1 Kiến trúc giao thức

Tập giao thức INTERBUS được cấu trúc thành ba lớp tương ứng với mô hình ISO/OSI: lớp vật lý, lớp liên kết dữ liệu và lớp ứng dụng.

Lớp vật lý qui định phương pháp mã hóa bit, kỹ thuật truyền dẫn tín hiệu và giao diện về mặt điện học cũng như cơ học giữa một thiết bị mạng với môi trường truyền thông. Bên cạnh đó, lớp vật lý cũng đưa ra qui định về các yếu tố thời gian như tốc độ truyền, độ rung (jitter), v.v...

Lớp liên kết dữ liệu có vai trò đảm bảo việc truyền dữ liệu tin cậy, chính xác. Lớp liên kết dữ liệu của INTERBUS hỗ trợ cả hai loại dữ liệu phổ biến ở cấp cảm biến/chấp hành là các dữ liệu quá trình mang tính chất tuần hoàn và các dữ liệu tham số mang tính chất không định kỳ.

Phần chính của lớp ứng dụng của INTERBUS có tên là PMS (Peripheral Message Specification). Giống như FMS ở PROFIBUS, PMS thực chất cũng là một tập con của MMS. Chính vì vậy, các dịch vụ thuộc lớp 7 của INTERBUS về cơ bản tương thích với các dịch vụ của PROFIBUS-FMS.

Kiến trúc giao thức của INTERBUS được xây dựng nhằm hỗ trợ tối đa việc trao đổi dữ liệu giữa một bộ điều khiển trung tâm với các vào/ra phân tán, các thiết bị cảm biến và cơ cấu chấp hành. Dữ liệu được phân chia thành hai loại là dữ liệu quá trình được trao đổi tuần hoàn và dữ liệu tham số chỉ được trao đổi khi cần thiết. Phụ thuộc vào kiểu dữ liệu cần trao đổi mà tập giao thức của INTERBUS cũng được phân chia thành hai nhóm có độ phức tạp khác nhau, như được minh họa trên Hình 4.20.

Hình 4.20. Tập giao thức INTERBUS.

| Tên tập giao thức | Số lượng bit | Độ dài chu kỳ |
| :--- | :--- | :--- |
| **T1** | 1024 bit | 10 ms |
| **T2** | 1024 bit | 10 ms |
| **T3** | 1024 bit | 10 ms |
| **T4** | 1024 bit | 10 ms |
| **T5** | 1024 bit | 10 ms |
| **T6** | 1024 bit | 10 ms |
| **T7** | 1024 bit | 10 ms |
| **T8** | 1024 bit | 10 ms |
| **T9** | 1024 bit | 10 ms |
| **T10** | 1024 bit | 10 ms |
| **T11** | 1024 bit | 10 ms |
| **T12** | 1024 bit | 10 ms |
| **T13** | 1024 bit | 10 ms |
| **T14** | 1024 bit | 10 ms |
| **T15** | 1024 bit | 10 ms |
| **T16** | 1024 bit | 10 ms |
| **T17** | 1024 bit | 10 ms |
| **T18** | 1024 bit | 10 ms |
| **T19** | 1024 bit | 10 ms |
| **T20** | 1024 bit | 10 ms |
| **T21** | 1024 bit | 10 ms |
| **T22** | 1024
