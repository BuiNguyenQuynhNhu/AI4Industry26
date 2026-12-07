<!-- PAGE 240 | SOURCE page_240.png | ENGINE qwen_vl -->
# Chương 4.8 Ethernet

từ 1-10 Mbit/s cho nhiều môi trường truyền dẫn khác nhau. Bên cạnh đó, trong cấu trúc bus điện cũng có sự khác biệt nhỏ: ô chứa chiều dài bus điện theo 802.3 chỉ định kiểu giao thức phía trên ở Ethernet (xem mục Mã hóa bit và cấu trúc bus điện). Tuy nhiên, ngày nay khi ta nói tới Ethernet cũng là một loại sản phẩm thực hiện theo chuẩn IEEE 802.3.

## 4.8.2 Cấu trúc mạng và ký thuật truyền dẫn

Về mặt logic, Ethernet có cấu trúc bus. Cấu trúc mạng vật lý có thể là đường thẳng hoặc hình sao tùy theo phương tiện truyền dẫn. Bốn loại cáp đồng dùng nhất cùng các đặc tính được liệt kê trong bảng 4.10. Các tên hiệu ứng 10BASE5, 10BASE2, 10BASE-T và 10BASE-F được sử dụng với ý nghĩa sau:

![10BASE5](../images/page_240.png)

Tóc độ truyền (Mbit/s)
| 10BASE5 |
| :--- |
| Truyền đi cơ sở (baseband) |
Khoảng cách truyền (100m) với cáp đồng trục T cho đôi dây xoắn, F cho cặp quang

Loài 10BASE5 còn được gọi là cáp dày (thick Ethernet), loại cáp đồng trục thường có màu vàng theo đề nghị trong 802.3. Ký hiệu 10BASE5 có nghĩa là tốc độ truyền tới đa 10 Mbit/s, phương pháp truyền tải dài cơ sở và chiều dài một đoạn mạng tới đa 500 mét. Loại cáp đồng trục thứ hai có ký hiệu 10BASE2 được gọi là cáp mỏng (thin Ethernet), nhưng hơn hết chế một đoạn mạng ở phạm vi 200 mét và số lượng 30 trạm.

### Bảng 4.10: Một số loại cáp truyền Ethernet thông dụng

| Tên hiệu | Loại cáp | Chiều dài đoạn tới đa | Số trạm tới đa/đoan |
| :--- | :--- | :--- | :--- |
| 10BASE5 | Cáp đồng trục dày | 500 m | 100 |
| 10BASE2 | Cáp đồng trục mỏng | 200 m | 30 |
| 10BASE-T | Đối dây xoắn | 100 m | 1024 |
| 10BASE-F | Cáp quang | 2000 m | 1024 |

Ba kiểu nối dây với cáp đồng trục và đối dây xoắn được minh họa trên Hình 4.42. Với 10BASE5, bộ nối được gọi là với hút *wampire tap*, đóng vai trò một bộ thu phát (*transceiver*). Bộ thu phát chứa vị mạch điện thực hiện chức năng nâng nghe nguồn truyền và nhận biết xung đột. Trong trường hợp xung đột được phát hiện, bộ thu phát gửi một tín hiệu không hợp lệ để tất cả các bộ thu phát khác cũng được biết rằng xung đột
