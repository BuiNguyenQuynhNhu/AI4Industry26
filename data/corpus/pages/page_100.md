<!-- PAGE 100 | SOURCE page_100.png | ENGINE qwen_vl -->
# 2.8 Kỹ thuật truyền dẫn

* $V_{GPD}$: Chênh lệch điện áp đất (ground-potential difference) giữa các trạm trong một hệ thống. Giới hạn cho giá trị này được qui định cụ thể trong mỗi chuẩn.

## Trở đầu cuối (terminating resistance)

Thông thường, một tín hiệu được phát đi khi tới một đầu dây sẽ phản xạ ngược trở lại, giống như hiện tượng phản xạ ánh sáng. Khi tốc độ truyền đổi thấp hoặc dây dẫn tương đối ngắn, sao cho thời gian bit TB lớn hơn gấp nhiều lần so với thời gian lan truyền tín hiệu TS, tín hiệu phản xạ sẽ suy giảm và triệt tiêu sau một vài lần qua lại, không gây ảnh hưởng tới chất lượng của tín hiệu mang bit dữ liệu được phát tiếp theo. Trong trường hợp khác sẽ xảy ra xung đột tín hiệu, vì vậy người ta dùng một trở kết thúc, hay trở đầu cuối để hấp thụ tín hiệu ban đầu. Ý tưởng ở đây là khi một đường dây dẫn dài vô hạn thì sẽ không xảy ra hiện tượng phản xạ tín hiệu. Vì vậy, trở đầu cuối được chọn có giá trị tương đương với trở kháng đặc trưng (trở kháng sóng) của cáp truyền.

### 2.8.2 RS-232

RS-232 (tương ứng với chuẩn châu Âu là CCITT V.24) lúc đầu được xây dựng phục vụ chức năng chủ yếu trong việc ghép nối điểm-điểm giữa hai thiết bị đầu cuối (DTE, Data Terminal Equipment), ví dụ giữa hai máy tính (PC, PLC, v.v...), giữa máy tính và máy in, hoặc giữa một thiết bị đầu cuối và và một thiết bị truyền dữ liệu (DCE, Data Communication Equipment), ví dụ giữa máy tính và Modem (Hình 2.34).

![Hình 2.34: Giao tiếp giữa hai máy tính thông qua Modem và RS-232](page_100.png)

Mặc dù tính năng hạn chế, RS-232 là một trong các chuẩn tín hiệu có từ lâu nhất, vì thế được sử dụng rất rộng rãi. Ngày nay, mỗi máy tính cá
