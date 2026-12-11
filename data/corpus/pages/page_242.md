<!-- PAGE 242 | SOURCE page_242.png | ENGINE qwen_vl -->
# Chương 4.8 Ethernet

## 4.8.1 Các loại mạng Ethernet

### 4.8.1.1 Mạng Ethernet 10BASE-T

Mạng Ethernet 10BASE-T được sử dụng phổ biến nhất trong các thiết bị điện tử thông thường. Mạng này hoạt động dựa trên một giao thức truyền dẫn đơn giản, chỉ cần hai dây cáp nối với nhau.

#### 4.8.1.1.1 Cấu hình mạng Ethernet 10BASE-T

Bên cạnh việc dùng cáp đồng trục và đôi dây xoắn thì cáp quang cũng được sử dụng nhiều trong Ethernet, trong đó đặc biệt phổ biến là 10BASE-F. Với cách ghép nối duy nhất là điểm-dây, cầu trục mạnh có thể là daisy-chain, hình sao hoặc hình cây. Thông thường, chi phí cho các bộ nối và chân đầu cuối rất lớn nhưng khả năng kháng nhiễu tốt và tốc độ truyền cao là các yếu tố quyết định trong nhiều phạm vi ứng dụng.

Trong nhiều trường hợp, ta có thể sử dụng phối hợp nhiều loại trong một mạng Ethernet. Ví dụ, cáp quang hoặc cáp đồng trục dài có thể sử dụng là đường trục chính hay xung sóng (backbone) trong cầu trục cây, với các đường nhánh là cáp mỏng hoặc đôi dây xoắn. Đối với mạng qui mô lớn, có thể sử dụng các bộ lập. Một hệ thống không hạn chế số lượng các đoạn mạng cùng như số lượng các bộ lập, nhưng đường dẫn giữa hai bộ thu phát không được phép dài quá 2,5km cũng như không được đi qua quá bốn bộ lập.

Toàn bộ các hệ thống theo chuẩn 802.3 sử dụng chế độ truyền dòng bộ với mã Manchester (xem 2.7). Bit 0 tương ứng với sườn lên và bit 1 tương ứng với sườn xuống của xung ở giữa một chu kỳ bit. Mức tín hiệu đối với mỗi trường cấp điện là +0,85V và -0,85V, tạo mức trung hòa là OV.

#### 4.8.1.1.2 Các loại mạng Ethernet 10BASE-T

Trong một mạng Ethernet, không kết nối bộ chia hoặc bộ chuyển mạch thì tất cả các trạm đều có vai trò bình đẳng như nhau. Mỗi trạm (hay nói cách khác là mỗi module giao diện mạng, mỗi card mạng) có một địa chỉ Ethernet riêng biệt, thông nhất toàn cầu. Việc giao tiếp giữa các trạm được thực hiện thông qua các giao thức phía trên, ví dụ NetBIUI, IPX/SPX hoặc TCP/IP. Tuy theo giao thức cũ thế, căn cứ (tên, mã số hoặc địa chỉ) của
