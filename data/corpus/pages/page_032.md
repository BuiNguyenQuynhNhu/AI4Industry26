<!-- PAGE 32 | SOURCE page_032.png | ENGINE qwen_vl -->
# Chương 2 Các khái niệm cơ bản

Mã hóa đường truyền có thể bao hàm việc điều biến tín hiệu và dồn kênh, cho phép truyền cùng một lúc nhiều nguồn thông tin và truyền tốc độ cao. Việc dồn kênh có thể thực hiện theo phương pháp phân chia tần số, phân chia thời gian hoặc phân chia mã.

**Hình 2.4:** Ví dụ mã hóa bit

Trong một tín hiệu được truyền tải đi, cần có một phương pháp để bên nhận phân biệt giới hạn giữa các bit dữ liệu nối tiếp nhau, gọi là phương pháp đồng bộ hóa. Để tạo điều kiện thực hiện được việc này một cách đơn giản, tín hiệu thường được phát theo nhịp đều đặn, mỗi nhịp ứng với một bit, như được minh họa trên Hình 2.4.

Quá trình ngược lại với mã hóa là **giải mã**, tức là chuyển đổi các tín hiệu nhận được thành dãy bit tương ứng và sau đó xử lý, loại bỏ các thông tin bổ sung để tái tạo thông tin nguồn.

## Điều chế và điều biến tín hiệu

Điều chế và **điều biến** là hai khái niệm được dùng với nghĩa rất gần nhau. Điều chế được hiểu là quá trình tạo một tín hiệu trực tiếp mang tham số thông tin, thể hiện qua biên độ, tần số hoặc pha, trong đó tham số thông tin có thể lấy một giá trị bất kỳ. Một trường hợp đặc biệt của điều chế là khi nó không được sử dụng vào mục đích truyền dữ liệu và tham số thông tin chỉ có thể lấy hai giá trị logic 1 và 0, người ta dùng khái niệm mã hóa bit như giới thiệu ở trên. Điều chế còn tìm thấy ứng dụng trong các bộ chuyển đổi D/A, các bộ tạo xung (điều chế độ rộng xung, điều chế tần số xung, điều chế vị trí xung, điều chế mã xung).

Khác một chút, điều biến chỉ quá trình dùng tín hiệu mang thông tin để điều khiển, biến đổi các tham số thích hợp của một tín hiệu thứ hai (**tín hiệu mang**). Mục đích cơ bản của điều biến là sự dụng một tín hiệu mang có một dải tần khác để thực hiện phương pháp dồn kênh phân chia tần số, hoặc để tránh truyền dẫn ở dải tần cơ sở dễ bị nhiễu. Đôi khi ranh giới để phân biệt giữa điều chế và điều biến cũng không hoàn toàn rõ ràng, vì vậy trong thực tế khái niệm thứ nhất thường được dùng chung cho cả hai trường hợp. Trong tiếng Anh người ta cũng dùng một thuật ngữ chung là
