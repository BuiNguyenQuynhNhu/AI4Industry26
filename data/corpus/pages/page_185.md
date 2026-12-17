<!-- PAGE 185 | SOURCE page_185.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.2.7 Mã hóa bit

Trước khi được chuyển đổi thành tín hiệu trên đường truyền, CAN sử dụng phương pháp nhồi bit (*bit stuffing*). Đây bit đầu vào cần nhồi bao gồm bit khởi đầu khung, ô phân xứ, ô điều khiển, dữ liệu và dây CRC. Khi nằm bit liên tục giống nhau, bộ phát sẽ tự động bổ sung một bit nghịch đảo vào cuối. Bên nhận sẽ phát hiện ra bit được nhồi và tái tạo thông tin ban đầu. Việc nhồi bit không được thực hiện với các phần còn lại của khung dữ liệu và khung yêu cầu dữ liệu, cũng như với các khung lỗi và khung quá tải. Cuối cùng, dây bit được mã hóa theo phương pháp Non-Return-to-Zero (NRZ), có nghĩa là trong suốt một chu kỳ bit, mức tín hiệu hoặc là trội hoặc là lặn.

## 4.2.8 Các hệ thống tiêu biểu dựa trên CAN

Như đã đề cập, CAN không qui định các giao thức và dịch vụ thuộc lớp ứng dụng, mà để các hệ thống bus thực hiện theo yêu cầu cụ thể khác nhau. Có thể nêu ra ba ví dụ thực hiện tiêu biểu là CANOpen, DeviceNet và SDS. Phần dưới đây so lược các đặc điểm của CANOpen và SDS. Do ứng dụng công nghiệp rộng rãi, DeviceNet sẽ được giới thiệu riêng trong mục 3.3.

### CANopen

CANOpen là một hệ thống mạng do tổ chức CAN in Automation phát triển dựa trên CAN, sử dụng lớp vật lý theo chuẩn ISO 11898 (gần đồng nhất với RS-485). Hơn nữa, lớp ứng dụng của CANOpen lại được định nghĩa trên cơ sở của CAL (*CAN Application Layer*). Có thể nói CANOpen là "CAN-Bus của châu Âu". Các lĩnh vực ứng dụng tiêu biểu là các hệ thống điều khiển chuyển động, các dây chuyền lắp ráp và xử lý nguyên liệu. Ví dụ, các thiết bị được nối mạng có thể là các khối cảm biến đa kênh, cảm biến thông minh, van khí nén, bộ đọc mã vạch, cơ cấu truyền động và giao diện vận hành.

Có thể nêu ra một vài ưu điểm tiêu biểu của CANOpen là:

*   Độ tin cậy cao nhờ các biện pháp bảo toàn dữ liệu tốt
*   Hiệu suất sử dụng đường truyền lớn
*   Thích hợp với điều khiển chuyển động tốc độ cao và điều khiển mạch vòng kín hơn so với các hệ thống mạng khác dựa trên CAN.
