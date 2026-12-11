<!-- PAGE 239 | SOURCE page_239.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus truyền thông

## 4.8 Ethernet

Ethernet là kiểu mạng cục bộ (LAN) được sử dụng rộng rãi nhất hiện nay. Thực chất, Ethernet chỉ là mạng cáp dưới (lớp vật lý và một phần lớp liên kết dữ liệu), vì vậy có thể sử dụng các giao thức khác nhau ở phía trên, trong đó TCP/IP là tập giao thức được sử dụng phổ biến nhất. Tuy vậy, mỗi nhà cung cấp sản phẩm có thể thực hiện giao thức riêng hoặc theo một chuẩn quốc tế cho giải pháp của mình trên cơ sở Ethernet. High Speed Ethernet (HSE) của Fieldbus Foundation chính là một trong những giao thức bus truyền thống được chuẩn hóa quốc tế theo IEC 61158.

Ethernet có xuất xứ là tên gọi một sản phẩm của công ty Xerox, được sử dụng đầu tiên vào năm 1975 để nối mạng 100 trạm máy tính với cáp đồng trục dài 1km, tốc độ truyền 2,94 Mbit/s và áp dụng phương pháp truy nhập bus CSMA/CD. Từ sự thành công của sản phẩm này, Xerox đã cùng DEC và Intel đã xây dựng một chuẩn 10 Mbit/s-Ethernet. Chuẩn này chính là cơ sở cho IEEE 802.3 sau này. Đặc biệt, với phiên bản 100 Mbit/s (Fast Ethernet, IEEE 802.3u), Ethernet ngày càng đóng vai trò quan trọng trong các hệ thống công nghiệp. Bên cạnh việc sử dụng cáp đồng trục, đôi đây xóa và cáp quang, gần đây Ethernet không dây (Wireless LAN, IEEE 802.11) cũng đang thu hút sự quan tâm lớn.

### 4.8.1 Kiến trúc giao thức

Hình 4.41 minh họa kiến trúc giao thức của Ethernet/IEEE 802.3 trong tập chuẩn IEEE 802. Lặp liên kết dữ liệu được chia thành 2 lớp con là lớp LLC (Logical Link Control) và MAC (Medium Access Control). Như vậy, phạm vi của Ethernet/IEEE 802.3 chỉ bao gồm lớp vật lý và lớp MAC.

![Hình 4.41: Ethernet/IEEE 802.3 trong tập chuẩn IEEE 802](../images/page_239.png)

Điểm khác biệt cơ bản so với đặc tả Ethernet lúc đầu là chuẩn 802.3 đã đưa ra một họ các hệ thống mạng trên cơ sở CSMA/CD, với tốc độ truyền 10 Mbit/s.
