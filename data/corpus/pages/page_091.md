<!-- PAGE 91 | SOURCE page_091.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Nếu thông tin nhận được $D' = 111111\underline{0}1$, qua mẫu bit đặc biệt bên nhận sẽ phát hiện ra lỗi.

Trong thực tế, cả ba phương pháp bit chẵn lẻ, CRC và nhồi bit đều có thể sử dụng phối hợp. Ví dụ một thông tin nguồn, sau khi đã áp dụng phương pháp CRC, có thể tính bit chẵn lẻ cho phần thông tin bổ sung (R). Toàn bộ dãy bit nhận được có thể lại đưa qua khâu nhồi bit hoặc bức điện có thể được truyền theo từng ký tự UART với kiểm tra chẵn lẻ cho từng ký tự, trước khi thực hiện mã hóa bit.

## 2.7 Mã hóa bit

Mã hóa bit là quá trình chuyển đổi dãy bit (1,0) sang một tín hiệu thích hợp để có thể truyền dẫn trong môi trường vật lý³. Việc chuyển đổi này chính là sự dùng một tham số thông tin thích hợp để mã hóa dãy bit cần truyền tải. Các tham số thông tin có thể được chứa đựng trong biên độ, tần số, pha hoặc sườn xung, v.v... Sự thích hợp ở đây phải được đánh giá dựa theo các yêu cầu kỹ thuật như khả năng chống nhiễu cũng như gây nhiễu, khả năng đồng bộ hóa và triệt tiêu dòng một chiều.

### 2.7.1 Các tiêu chuẩn trong mã hóa bit

#### Tần số của tín hiệu

Các tín hiệu được sử dụng trong truyền dữ liệu thường không phải là các dao động điều hòa, tần số của chúng biến thiên theo thời gian, phụ thuộc vào dãy bit cần mã hóa và phụ thuộc vào phương pháp mã hóa bit. Cần phân biệt giữa tần số tín hiệu và tần số nhịp của bus. Đối với một tốc độ truyền cố định thì tần số nhịp là một hằng số, còn tần số tín hiệu có thể thay đổi. Tuy nhiên tần số tín hiệu cũng tỉ lệ một cách tương đối với tần số nhịp, nó có thể lớn hoặc nhỏ hơn tần số nhịp, tùy theo cách mã hóa bit.

Tần số của tín hiệu ảnh hưởng tới nhiều tính năng của hệ thống. Tín hiệu có tần số càng cao hoặc dải tần rộng một mặt sẽ gây ra suy giảm tín hiệu càng lớn, mặt khác sẽ gây nhiều điện từ lớn hơn ra môi trường xung quanh. Nhược điểm thứ nhất dẫn đến phải hạn chế chiều dài dây dẫn hoặc

---
³ Mã hóa bit (bit coding, signal encoding) là một khái niệm hẹp hơn điều chế (modulation).
