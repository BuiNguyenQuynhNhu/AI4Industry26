<!-- PAGE 71 | SOURCE page_071.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Mục 2.1: Các phương pháp truy nhập bus

### Tiểu mục 2.1.1: Phân loại phương pháp truy nhập bus

Có thể phân loại cách truy nhập bus thành nhóm các phương pháp tiên định và nhóm các phương pháp ngẫu nhiên (**Hình 2.19**). Với các phương pháp tiên định, trình tự truy nhập bus được xác định rõ ràng. Việc truy nhập bus được kiểm soát chặt chẽ theo cách tập trung ở một trạm chủ (phương pháp **Master/Slave** hay **chủ/tố**), theo sự qui định trước về thời gian (phương pháp **TDMA**) hoặc phân tán bởi các thành viên (phương pháp **Token Passing**). Nếu mỗi hoạt động truyền thông được hạn chế bởi một khoảng thời gian hoặc một độ dài dữ liệu nhất định, thì thời gian đáp ứng tối đa cũng như chu kỳ bus có thể tính toán được. Các hệ thống này vì thế được gọi có tính năng thời gian thực.

[FIGURE:p2_1_f1 | img:page_071.png]
**Hình 2.19:** Phân loại các phương pháp truy nhập bus

Ngược lại, trong các phương pháp ngẫu nhiên trình tự truy nhập bus không được qui định chặt chẽ trước, mà để xảy ra hoàn toàn theo nhu cầu của các trạm. Mỗi thành viên trong mạng có thể thử truy nhập bus để gửi thông tin đi bất cứ lúc nào. Điều loại trừ tác hại của việc xung đột gây nên, có những phương pháp phổ biến như nhận biết xung đột (**CSMA/CD**) hoặc tránh xung đột (**CSMA/CA**). Nguyên tắc hoạt động của các phương pháp này là khi có xung đột tín hiệu xảy ra, thì ít nhất một trạm phải ngừng gửi và chờ một khoảng thời gian nào đó trước khi thử lại, mặc dù khả năng thành công kể cả lúc này cũng không được đảm bảo. Người ta thường coi
