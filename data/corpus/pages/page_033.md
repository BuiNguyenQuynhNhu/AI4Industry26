<!-- PAGE 33 | SOURCE page_033.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Tốc độ truyền và tốc độ bit

Thời gian cần để truyền một tập dữ liệu, ví dụ một ký tự, phụ thuộc vào hai yếu tố là **tốc độ baud** và phương pháp mã hóa bit. Tốc độ baud được định nghĩa là số lần tín hiệu thay đổi giá trị tham số thông tin (ví dụ biên độ) trong một giây và có đơn vị là **Baud**. Do hầu hết các hệ thống truyền dữ liệu hoạt động theo nhịp tuần hoàn, tốc độ baud tương đương với tần số *nhịp* của hệ thống thu phát. Cũng cần lưu ý rằng, đối với nhiều phương pháp mã hóa bit, tín hiệu không bắt buộc phải thay đổi trạng thái trong mỗi nhịp, vì thế khái niệm tốc độ baud không hoàn toàn chính xác. Thay vào đó, người ta sử dụng các khái niệm tốc độ truyền tốc độ bit.

Tốc độ truyền hay tốc độ **bit** được tính bằng số bit dữ liệu được truyền đi trong một giây, tính bằng **bps** (*bit per second*). Nếu tần số nhịp được ký hiệu là $f$ và số bit truyền đi trong một nhịp là $n$, số bit được truyền đi trong một giây sẽ là $v = f*n$. Như vậy, có hai cách để tăng tốc độ truyền tải là tăng tần số nhịp hoặc tăng số bit truyền đi trong một nhịp. Nếu mỗi nhịp chỉ có một bit duy nhất được chuyển đi thì $v = f$. Như vậy, chỉ đối với các phương pháp mã hóa bit sử dụng hai trạng tín hiệu, và trạng thái tín hiệu thay đổi luân phiên sau mỗi nhịp thì tốc độ bit mới tương đương với tốc độ baud, hay 1Baud tương đương với 1bit/s.

Cần phân biệt giữa tốc độ truyền thông tin hữu ích và tốc độ truyền thông tin tổng thể. Một thông tin cần truyền đi (thông tin hữu ích) sẽ mã hóa nguồn, tức được đóng gói và bổ sung các thông tin phụ trợ cần thiết cho việc truyền tải (**overhead**). Vì vậy tốc độ truyền thông tin tổng thể có thể lớn hơn rất nhiều so với tốc độ truyền thông tin hữu ích, phụ thuộc vào hệ thống truyền thông. Thực tế, tốc độ truyền thông tin hữu ích rất khó xác định được một cách chính xác.

### Thời gian bit/Chu kỳ bit

Trong việc phân tích, đánh giá tính năng thời gian của một hệ thống truyền thông thì thời gian bit là một giá trị hay được dùng. **Thời gian bit** hay **chu kỳ bit** được định nghĩa là thời gian trung bình cần thiết để chuyển một bit, hay chính bằng giá trị nghịch đảo của tốc độ truyền tải:

$$T_B = 1/v$$

$$T_B = 1/f, \text{trường hợp } n = 1$$
