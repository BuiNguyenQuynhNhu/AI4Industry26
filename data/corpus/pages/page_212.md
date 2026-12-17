<!-- PAGE 212 | SOURCE page_212.png | ENGINE qwen_vl -->
# 4.5 INTERBUS

chuyển (shift register). Hình 4.22 minh họa khái quát nguyên tắc làm việc theo cơ chế này.

Trong một chu kỳ bus, trạm chủ sẽ đọc từ bộ nhớ đệm và gửi trong một khung tổng hợp các dữ liệu đầu ra của tất cả các trạm. Theo một chiều xoay vòng được qui định sẵn, khung tổng hợp hay thanh ghi chuyển đó sẽ lần lượt tới từng trạm. Mỗi thiết bị được cấp phát một khe thời gian tương ứng với một "khoang" trong thanh ghi để thực hiện chức năng trao đổi dữ liệu. Khoảng thời gian đó cho phép một trạm đọc dữ liệu đầu vào hoặc/gửi dữ liệu đầu ra trong khoang riêng. Thời gian tổng cộng mà tất cả các trạm cần sẽ tương đương với chiều dài của khung tổng hợp.

![Hình 4.22: Nguyên tắc làm việc của INTERBUS](page_197.png)

Khi khung tổng hợp đi hết một vòng và quay trở lại, trạm chủ đã đưa dữ liệu đầu ra tới tất cả các trạm và đồng thời nhận được ảnh của toàn bộ dữ liệu đầu vào. Nếu thủ tục trên diễn ra không có lỗi, trạm chủ sẽ gửi một bức điện ngắn, đặc biệt tới lần lượt các trạm để báo hiệu kết thúc một chu kỳ bus và cho phép các thiết bị cập nhật dữ liệu quá trình một cách (gần như) đồng thời.
