<!-- PAGE 247 | SOURCE page_247.png | ENGINE qwen_vl -->
Chương 4: Các hệ thống bus truyền dữ liệu

Để khác phục ta có thể sử dụng mạng Ethernet tốc độ cao hoặc/và sử dụng cơ chế chuyển mạch. Mạng LAN 802.3 chuyển mạch được xây dựng trên cơ sở 10BASE-T với tốc độ truyền 10 Mbit/s thông thường. Mục đích của việc sử dụng các bộ chuyển mạch là để phân vùng xung đột và vì thế hạn chế xung đột.

![Hinh 4.45: Sử dụng bộ lặp trong mạng LAN 802.3 chuyển mạch](../page_247.png)

Hình 4.45 minh họa cấu trúc ghép nối mạng LAN 802.3 với một bộ chuyển mạch (switch, xem 3.4). Một bộ chuyển mạch tốc độ cao thường gồm 4 đến 32 module, mỗi module có 1 đến 8 cổng nối. Các trạm có thể nối trực tiếp vào một cổng của bộ chuyển mạch, hoặc qua một bộ chia.

Có hai kiểu phân vùng xung đột (collision domain) là theo từng module hoặc theo từng cổng. Một bộ lặp hỗ trợ phân vùng xung đột theo module cho không cho phép các trạm nối chung một module cùng gửi tín hiệu, nhưng cho phép các module hoạt động song song, độc lập. Nếu trạm dịch nằm ở một module khác, bộ chuyển mạch sẽ sao chép bức điện và gửi tới module tương ứng. Một bộ lặp phân vùng xung đột theo từng cổng không những cho phép các module hoạt động song song, mà còn cho phép tất cả các cổng trên một module hoạt động đồng thời tiếp nhận tín hiệu gửi. Cũng với cơ chế sao chép vào bộ đệm, mỗi bức điện sẽ chỉ được gửi ra cổng tương ứng với trạm dịch.

Nguyên tắc hoạt động của mạng LAN 802.3 chuyển mạch được sử dụng rộng rãi trong hệ thống mạng công nghiệp. Với kỹ thuật chuyển mạch hiện đại, không những băng thông tổng thể của hệ thống được nâng cao, mà tính năng thời gian thực cũng được cải thiện đáng kể.

### 4.8.8 Fast Ethernet

Fast Ethernet là sự phát triển tiếp theo của Ethernet, được chuẩn hóa trong IEEE 802.3u. Fast Ethernet cho phép truyền với tốc độ 100 Mbit/s.
