<!-- PAGE 39 | SOURCE page_039.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.2.4 Truyền tải dài cơ sở, dài mang và dài rộng

### Truyền tải dài cơ sở

Một tín hiệu mang một nguồn thông tin có thể biểu diễn bằng tổng của nhiều dao động có tần số khác nhau nằm trong một phạm vi hẹp, được gọi là **dải tần cơ sở** hay **dải hẹp**. Tín hiệu được truyền đi cũng chính là tín hiệu được tạo ra sau khi mã hóa bit, nên có tần số cố định hoặc nằm trong một khoảng hẹp nào đó, tùy thuộc vào phương pháp mã hóa bit. Ví dụ có thể qui định mức tín hiệu cao ứng với bit 0 và mức tín hiệu thấp ứng với bit 1. Tần số của tín hiệu thường nhỏ hơn, hoặc cũng lớn là tương đương với tần số nhịp bus. Tuy nhiên, trong một nhịp (có thể tương đương hoặc không tương đương với chu kỳ của tín hiệu), chỉ có thể truyền đi một bit duy nhất. Có nghĩa là, đường truyền chỉ có thể mang một kênh thông tin duy nhất, mọi thành viên trong mạng phải chia thời gian để sử dụng đường truyền. Tốc độ truyền tải vì thế tuy có bị hạn chế, nhưng phương pháp này dễ thực hiện và tin cậy. Được dùng chủ yếu trong các hệ thống mạng truyền thông công nghiệp.

### Truyền tải dài mang

Trong một số trường hợp, dải tần cơ sở không tương thích trong môi trường làm việc. Ví dụ, tín hiệu có các tần số này có thể bức xạ nhiều ảnh hưởng tới hoạt động của các thiết bị điện tử khác, hoặc ngược lại, bị các thiết bị khác gây nhiễu. Để khắc phục tình trạng này, người ta sử dụng một tín hiệu khác - gọi là **tín hiệu mang**, có tần số nằm trong một dải tần thích
