<!-- PAGE 225 | SOURCE page_225.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì trong hình ảnh bạn cung cấp là **trang 210** của tài liệu, chứ không phải trang 225 như bạn đã đề cập.

Nội dung trong hình ảnh hiện tại thuộc về **Chương 4: Các hệ thống bus tiêu biểu**, cụ thể là mục **4.6.6 Bảo toàn dữ liệu**.

Dưới đây là bản chuyển đổi sang Markdown chính xác cho nội dung có trong hình ảnh bạn gửi:

```markdown
# Chương 4: Các hệ thống bus tiêu biểu

Do các xung điện áp được tạo ra có dạng gần giống xung hình sin, có nghĩa là dải tần của tín hiệu rất hẹp và tần số của tín hiệu tương đương với tần số nhịp bus, tác động bức xạ nhiều tia bên ngoài được giảm thiểu. Bên cạnh đó, mẫu điểm biên đặc biệt của tín hiệu trên đường truyền một mặt giúp bên nhận có thể tái tạo nhịp và mặt khác có thể phát hiện lỗi trong một số trường hợp nhất định. Hơn thế nữa, sự thay đổi tuần tự giữa các xung âm và dương sẽ làm triệt tiêu dòng một chiều ngoài mong muốn, tạo khả năng xếp chồng dòng nuôi cung cấp cho các thiết bị. Có thể nhận thấy, phương pháp này phối hợp được các ưu điểm của mã Manchester và AFP, thỏa mãn các yêu cầu như đã bàn trên đây.

## 4.6.6 Bảo toàn dữ liệu

AS-i sử dụng các bức điện rất ngắn và yêu cầu hiệu suất sử dụng các bức điện rất cao, vậy không thực hiện chức năng bảo toàn dữ liệu ở lớp 2 như đa số các hệ thống bus khác. Thay vào đó, lớp 1 chịu trách nhiệm hoàn toàn trong việc kiểm tra lỗi, dựa vào bit chẵn/lẻ kết hợp với phương pháp mã hóa bit hợp lý. Trước hết, trong một chu kỳ bit (6 µs) tín hiệu trên đường truyền được thu lấy mẫu 16 lần. Theo phương pháp điều chế APM mô tả ở phần trên, trong mỗi chu kỳ bit có một hoặc hai xung và các xung kế tiếp phải đảo chiều. Chỉ các tín hiệu có dạng này mới được công nhận và giải mã trở lại, ngược lại sẽ được coi là nhiễu và bị loại bỏ. Tiếp theo, mỗi bức điện đều có chiều dài cố định, có bit đầu, bit cuối và được ngăn cách bằng một thời gian nghỉ, vậy một số sai lệch nhất định trong tín hiệu cũng sẽ được phát hiện. Cuối cùng, nội dung thông tin sử dụng trong mỗi bức điện (chữ hoặc tổ) được kiểm tra bằng một bit chẵn lẻ.

Mặc dù theo lý thuyết thì khoảng cách Hamming của phương pháp bit chẵn/lẻ chỉ là 2, nhưng tỉ lệ lỗi còn lại (xác xuất một bức điện bị lỗi không phát hiện được) được đánh giá là rất thấp. Ví dụ, ngay cả khi tỉ lệ bit lỗi là 0.0012 (tức khoảng 200 lỗi/s) thì khoảng cách trung bình giữa hai lần lỗi của các bức điện trạm chủ lớn hơn 10 năm.

Mỗi bức điện bị lỗi sẽ phải gửi lại. Vì lý do các bức điện ngắn nên việc gửi lại các bức điện lỗi chỉ gây ảnh hưởng đáng kể tới thời gian chu kỳ bus khi tỉ lệ bit lỗi rất lớn. Ví dụ với 31 trạm tổ, trong trường hợp truyền không có lỗi thì trong một chu kỳ bus có 33 bức điện kể cả 2 bức điện thông báo tham số được trao đổi. Thời gian chu kỳ bus sẽ là:
```
