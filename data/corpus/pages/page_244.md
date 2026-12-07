<!-- PAGE 244 | SOURCE page_244.png | ENGINE qwen_vl -->
trong vi mạch để đảm bảo sự thông minh trên toàn thể giới. Với 46 bit, có thể có tổng cộng $7 \cdot 10^{13}$ địa chỉ toàn cầu, cũng như $7 \cdot 10^{13}$ địa chỉ cực bộ. Tuy nhiên, số lượng các trạm cho phép trong một hệ thống mạng công nghiệp còn phụ thuộc vào kiểu cấp truyền, giao thức phía trên cũng như đặc tính của các thiết bị tham gia mạng.

Một sự khác nhau giữa Ethernet và IEEE 802.3 là ý nghĩa ở tiếp sau phần địa chỉ. Theo đặc tả Ethernet, hai byte này chứa mã giao thức chuyển gọi phía trên. Cụ thể, mã 0800H chỉ giao thức ARP (Address Resolution Protocol). Theo 802.3, ở đây chứa số byte dữ liệu (từ 0 tới 1500). Với điều kiện rằng buộc giao tốc độ truyền v (tính bằng bit/s), chiều dài biên n và khoảng cách truyền l (tính bằng mét) của phương pháp CSMA/CD (xem 2.5.5)

$$l_{v} < 100.000.000n,$$

để đảm bảo tốc độ truyền 10 Mbit/s và khoảng cách 2.500m thì một bước điện phải dài hơn 250 bit hay 32 byte. Xét tới cả thời gian trễ qua bốn bộ lặp, chuẩn 802.3 qui định chiều dài khung tối thiểu là 64 byte (51,2us), không kể phân mở đầu và byte SFD. Như vậy, ô dữ liệu phải có chiều dài tối thiểu là 46 byte. Trong trường hợp dữ liệu thực gần hơn 46 byte, ở PAD (padding) được sử dụng để lấp đầy.

Ở cuối cùng trong khung MAC chứa mã CRC 32 bit với đa thức phát

$$G(x) = x^{32} + x^{26} + x^{23} + x^{22} + x^{16} + x^{12} + x^{11} + x^{10} + x^8 + x^7 + x^5 + x^4 + x^2 + x + 1$$

Phân thông tin được kiểm soát lời bao gồm các ô địa chỉ, ô chiều dài và ô dữ liệu.

## 4.8.5 Truy,nhập bus

Một vấn đề lớn thường gây lo ngại trong việc sử dụng Ethernet ở cáp trường là phương pháp truy nhập bus đầu tiên CSMA/CD và sự ảnh hưởng tốt nhất cũng như tính năng thời gian thực của hệ thống. Ở đây, một trong những yếu tố quyết định tốt nhất của hệ thống là thuật toán tính thời gian chờ truy nhập lại cho các trạm trong trường hợp xảy ra xung đột.

Thời gian lan truyền tín hiệu một lần qua lại đường truyền được gọi là khe thời gian. Giá trị này được tính cho tới da 2,5km đường truyền và bốn bộ lặp là 512 thời gian bit hay 51,2 us. Sau lần xảy ra xung đột đầu tiên , mỗi trạm sẽ chọn ngẫu nhiên 0 hoặc 1 lần khi thời gian chờ trước khi thử
