<!-- PAGE 72 | SOURCE page_072.png | ENGINE qwen_vl -->
# Chương 2: Các phương pháp truy nhập bus

## 2.5.2 Chủ/tớ (Master/Slave)

Trong phương pháp chủ/tớ, một trạm chủ (master) có trách nhiệm chủ động phân chia quyền truy nhập bus cho các trạm tớ (slave). Các trạm tớ đóng vai trò bị động, chỉ có quyền truy nhập bus và gửi tín hiệu đi khi có yêu cầu. Trạm chủ có thể dùng phương pháp hỏi tuần tự (polling) theo chu kỳ để kiểm soát toàn bộ hoạt động giao tiếp của cả hệ thống. Nhờ vậy, các trạm tớ có thể gửi các dữ liệu thu thập từ quá trình kỹ thuật tới trạm chủ (có thể là một PLC, một PC, v.v...) cũng như nhận các thông tin điều khiển từ trạm chủ.

**Hình 2.20:** Phương pháp chủ/tớ

[FIGURE:p220_f1 | img:page_072.png]

Trong một số hệ thống, thậm chí các trạm tớ không có quyền giao tiếp trực tiếp với nhau, mà bất cứ dữ liệu cần trao đổi nào cũng phải qua trạm chủ. Nếu hoạt động giao tiếp diễn ra theo chu kỳ, trạm chủ sẽ có trách nhiệm chủ động yêu cầu dữ liệu từ trạm tớ cần gửi và sau đó sẽ chuyển tới trạm tớ cần nhận. Trong trường hợp một trạm tớ cần trao đổi dữ liệu bất thường với một trạm khác phải thông báo yêu cầu của mình khi được trạm chủ hỏi đến và sau đó chờ được phục vụ.

Trình tự được tham gia giao tiếp, hay trình tự được hỏi của các trạm tớ có thể do người sử dụng qui định trước (tiền định) bằng các công cụ tạo lập câu hình. Trong trường hợp hệ thống có một trạm chủ duy nhất, thời gian cần cho trạm chủ hoàn thành việc hỏi tuần tự một vòng duy nhất là thời gian tối thiểu của chu kỳ bus. Do vậy, chu kỳ bus có thể tính toán trước
