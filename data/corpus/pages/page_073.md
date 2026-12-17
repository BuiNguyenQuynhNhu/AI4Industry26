<!-- PAGE 73 | SOURCE page_073.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Mục 2.1: Phương pháp chủ/tổ

Phương pháp chủ/tổ có một ưu điểm là việc kết nối mạng các trạm tổ đơn giản, độ tổn kém bởi gần như toàn bộ "trí tuệ" tập trung tại trạm chủ. Một trạm chủ thường lại là một thiết bị điều khiển, vậy việc tích hợp thêm chức năng xử lý truyền thông là điều không khó khăn.

Một nhược điểm của phương pháp kiểm soát tập trung chủ/tổ là hiệu suất trao đổi thông tin giữa các trạm tổ bị giảm do phải dữ liệu phải đi qua khâu trung gian là trạm chủ, dẫn đến giảm hiệu suất sử dụng đường truyền. Nếu hai trạm cần trao đổi một biến dữ liệu đơn giản với nhau (một thể là trạm tổ), thì trong trường hợp xấu nhất thời gian đáp ứng vẫn có thể kéo dài tới hơn một chu kỳ bus. Một biện pháp để cải thiện tình huống này là cho phép các trạm tổ trao đổi dữ liệu trực tiếp trong một chứng mục được kiểm soát, như Hình 2.21 minh họa.

Tính huống ở đây là trạm tổ 2 muốn gửi dữ liệu cho trạm tổ 1, trong khi trạm tổ 2 lại được trạm chủ hỏi tới sau trạm tổ 1. Sau khi trạm chủ yêu cầu trạm tổ 1 nhận dữ liệu (`receive_request`) và trạm tổ 2 gửi dữ liệu (`send_request`), trạm tổ 2 có thể gửi trực tiếp tới trạm tổ 1 (`send_data`). Nhận được lệnh kết thúc từ trạm tổ 2 (`send_completed`), trạm tổ 1 sẽ có trách nhiệm thông báo ngược trở lại trạm chủ (`receive_completed`). Như vậy, việc truy nhập đường truyền cũng không bị chồng chéo lên nhau, mà hai trạm tổ vẫn trao đổi được dữ liệu nội trong một chu kỳ bus.

[FIGURE:p2.21_f1 | img:page_073.png]

**Hình 2.21:** Cải thiện trao đổi dữ liệu giữa hai trạm tổ
