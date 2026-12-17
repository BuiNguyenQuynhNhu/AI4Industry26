<!-- PAGE 187 | SOURCE page_187.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.1 SDS (Smart Distributed System)

SDS (Smart Distributed System) nguyên thể là một phát triển riêng, được sử dụng là cơ sở hạ tầng truyền thông trong các hệ thống điều khiển phân tán (DCS) của Honeywell. Một trong các đặc tính tiêu biểu của SDS là tính năng thời gian thực, phù hợp với cả các hệ thống điều khiển có cấu trúc tập trung cũng như phân tán. Trong một hệ thống đòi hỏi ít nhất phải có một máy tính điều khiển, đảm nhiệm chức năng tự động cấu hình cho tất cả các trạm khác sau khi đóng mạch. Tùy theo nhu cầu cũng có thể sử dụng đồng thời nhiều máy tính điều khiển.

SDS hoạt động chủ yếu theo cơ chế hướng sự kiện. Tuy nhiên, cũng có thể vận hành dưới chế độ quét tuần hoàn điều khiển theo thời gian (time-driven) hay hỏi tuần tự điều khiển theo chương trình (polling), trong đó dữ liệu được trao đổi giữa các trạm với một trạm trung tâm.

Lĩnh vực ứng dụng tiêu biểu của SDS cũng tương tự như CANopen, ví dụ trong các dây chuyền lắp ráp, xử lý nguyên liệu, đóng gói và phân loại sản phẩm. Dựa trên chuẩn truyền dẫn RS-485, SDS chủ yếu được sử dụng để nối mạng máy tính điều khiển trung tâm với các thiết bị ở cấp chấp hành như các khối cảm biến đa kênh, cảm biến thông minh, van khí nén, bộ đọc mã vạch, cơ cấu truyền động và giao diện vận hành.

Một vài ưu điểm của SDA là giá thành thấp, kích cỡ vật lý các mạch điện tử từ tương đối nhỏ, độ tin cậy cao, khả năng chẩn đoán hệ thống và sử dụng hiệu quả đường truyền. Tuy nhiên, cũng như các hệ thống dựa trên CAN khác, nhược điểm của SDS là tốc độ truyền cũng như chiều dài đường truyền không lớn lắm, chiều dài dữ liệu trong một thông báo hạn chế. Bên cạnh đó, SDS không được nhiều nhà sản xuất hỗ trợ.

Trong chế độ vận hành bình thường hệ thống được điều khiển bởi sự xuất hiện của các sự kiện. Các chức năng cảnh giới (watchdog) có thể thực hiện, nhằm phát hiện lỗi ở các thành viên trong mạng. SDS hỗ trợ rất tốt việc chẩn đoán các thiết bị cảm biến thông minh, cho phép người vận hành phát hiện các cảm biến cần bảo dưỡng, hoặc sắp bị hỏng. Các hiện tượng trục trặc có thể được phát hiện sớm trước khi xảy ra, vì vậy giảm đáng kể giá thành bảo trì cho hệ thống. Các thiết bị có sự cố được thay thế trong khi hệ thống vẫn tiếp tục vận hành. Một thiết bị mới có khả năng tự nhận biết tốc độ truyền và tự cấu hình. Điều này có ý nghĩa quan trọng đối với các hệ thống lớn, đặc biệt là trong các ngành công nghiệp chế biến.
