<!-- PAGE 79 | SOURCE page_079.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Điều kiện răng buộc

Khả năng thực hiện phương pháp CSMA/CD bị hạn chế bởi một điều kiện răng buộc giữa chiều dài dây dẫn, tốc độ truyền thông và chiều dài bức điện. Chỉ khi một trạm phát hiện được xung đột xảy ra trong khi bức điện chưa gửi xong mới có khả năng hủy bỏ bức điện (có thể chỉ đơn giản bằng cách không gửi tiếp có hiệu kết thúc). Còn nếu bức điện đã được gửi đi xong rồi mới phát hiện xảy ra xung đột thì đã quá muộn, một trạm khác có thể đã nhận được và xử lý bức điện với nội dung sai lệch.

Trong trường hợp xấu nhất hai trạm cùng gửi thông tin có thể ở hai đầu của dây dẫn, trạm thứ hai chỉ gửi điện trước khi tín hiệu từ trạm thứ nhất tới một chút. Tín hiệu bị xung đột xảy ra ở đây phải mất thêm một khoảng thời gian nữa đúng bằng thời gian lan truyền tín hiệu $T_s$ mới quay trở lại trạm thứ nhất. Như vậy điều kiện thực hiện phương pháp CSMA/CD là thời gian gửi một bức điện phải lớn hơn hai lần thời gian lan truyền tín hiệu, tức:

$$
(\text{Chiều dài bức điện } n \text{ / Tốc độ truyền } v) > 2T_s
$$

$$
<=> n/v > 2l/(0.66*300.000.000),
$$

với $l$ là chiều dài dây dẫn và hệ số $k = 0.67$

$$
<=> lv < 100.000.000n
$$

Đây chính là điều kiện răng buộc trong việc nâng cao tốc độ và tăng chiều dài dây dẫn. Ví dụ đối với một mạng Fast Ethernet (100Mbit/s) có chiều dài 100m thì một bức điện không thể ngắn hơn 100 bit. Hệ quả của điều kiện răng buộc này là hiệu suất truyền thông sẽ rất thấp nếu như dữ liệu cần trao đổi không lớn. Một lần nữa, ta thấy rằng phương pháp này không thích hợp lắm cho các hệ thống mạng cấp thấp.
