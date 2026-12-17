<!-- PAGE 222 | SOURCE page_222.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì hình ảnh bạn cung cấp là **trang 207** của tài liệu, chứ không phải **trang 222**.

Dựa trên nội dung trong hình ảnh bạn đã gửi, đây là bản chuyển đổi sang Markdown chính xác theo các quy tắc đã nêu:

```markdown
# 4.6 AS-i

kính lõi dây phải là 1.5 mm để đáp ứng yêu cầu cung cấp dòng một chiều tối thiểu 2A (24V DC).

## 4.6.3 Cơ chế giao tiếp

AS-i hoạt động theo cơ chế giao tiếp chủ-tớ. Trong một chu kỳ bus, trạm chủ thực hiện trao đổi với mỗi trạm tớ một lần theo phương pháp hỏi tuần tự (polling). Trạm chủ gửi một bức điện có chiều dài 14 bit, trong đó chứa 5 bit địa chỉ trạm tớ và 5 bit thông tin (dữ liệu đầu ra hoặc mã gọi hàm) chờ đợi trạm tớ trả lời nội trong một khoảng thời gian được định nghĩa trước. Bức điện trả lời của các trạm tớ có chiều dài 7 bit, trong đó có 4 bit thông tin (dữ liệu đầu vào hoặc kết quả thực hiện hàm). Vì khoảng cách truyền dẫn tương đối nhỏ, trong khi tốc độ truyền cố định là 167 kbit/s nên thời gian một chu kỳ bus phụ thuộc hoàn toàn vào số lượng trạm tớ ghép nối. Tuy tốc độ truyền không lớn, nhưng thời gian một chu kỳ bus tối đa được đảm bảo không lớn hơn 5 ms (với 31 trạm tớ).

Cơ chế giao tiếp chủ-tớ của AS-i một mặt cho phép thực hiện vi mạch ghép nối cho các trạm tớ rất đơn giản, dẫn đến giá thành thực hiện thấp, mặt khác tạo ra độ linh hoạt của hệ thống. Trong trường hợp xảy ra sự cố nhất thời trên bus, trạm chủ có thể gửi lại riêng từng bức điện mà nó không nhận được trả lời, chứ không cần thiết phải chờ lặp lại cả một chu trình.

Bên cạnh các bức điện dữ liệu định kỳ, trạm chủ cũng có thể gửi kèm các thông báo khác mà không gây ảnh hưởng đáng kể tới thời gian chu kỳ bus. Trong tổng cộng 9 loại thông báo có hai loại phục vụ truyền dữ liệu và tham số, hai loại dùng để đặt địa chỉ trạm tớ, năm loại được sử dụng để nhận dạng và xác định trạng thái các trạm tớ.

## 4.6.4 Cấu trúc bức điện

Các bức điện của AS-i được xây dựng trên nguyên tắc đơn giản, giảm thiểu các thông tin bổ trợ để tăng hiệu suất sử dụng đường truyền. Thực tế, tất cả các bức điện gửi từ trạm chủ (thuật ngữ AS-i: *lời gọi*) có chiều dài cố định là 14 bit và tất cả các bức điện đáp ứng từ các trạm tớ (thuật ngữ AS-i: *trả lời*) đều có chiều dài cố định là 7 bit. Cấu trúc của chúng được minh họa trên Hình 4.29.
```
