<!-- PAGE 85 | SOURCE page_085.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

$$p = 10^{-3}$$

Hiệu suất truyền dữ liệu $E = 0,413$.

Rõ ràng, việc tăng lượng thông tin phụ trợ ở một chứng mực nào đó có thể tăng độ tin cậy cho dữ liệu, song hiệu quả truyền dữ liệu vì thế cũng giảm đi. Như đã bàn, nếu tỉ lệ bit lỗi $p = 0,5$ thì bức điện nhận được hoàn toàn không có giá trị. Điều đó có nghĩa là, số lượng bit kiểm lỗi không bao giờ cần thiết phải bằng hoặc lớn hơn một nửa số bit dữ liệu. So sánh ví dụ 2 và ví dụ 3, ta sẽ thấy sự lựa chọn 3 bit thông tin kiểm lỗi ở ví dụ 3 đúng đắn hơn trên cả phương diện hiệu quả truyền dữ liệu và độ tin cậy dữ liệu.

## 2.6.2 Bit chẵn lẻ (Parity bit)

Bit chẵn lẻ là một phương pháp kiểm tra lỗi đơn giản, được áp dụng rất rộng rãi. Nguyên tắc làm việc được mô tả như sau. Tùy theo tổng số các bit 1 trong thông tin nguồn là chẵn hay lẻ mà ta thêm vào một bit thông tin phụ trợ $p = 0$ hoặc $p = 1$, gọi là *parity bit*, hay bit chẵn lẻ. Trong trường hợp này, ta cũng gọi là parity bit một chiều. Phương pháp này rất đơn giản và hiệu quả. Giá trị của bit chẵn lẻ $p$ phụ thuộc vào cách chọn:

*   Nếu chọn *parity chẵn*, thì $p$ bằng 0 khi tổng số bit 1 là chẵn.
*   Nếu chọn *parity lẻ*, thì $p$ bằng 0 khi tổng số bit 1 là lẻ.

Ví dụ dùng parity chẵn:

| Đây bit nguyên bản | 1001101 |
| :--- | :--- |
| Đây bit gửi đi | 10011010 |

Giá sử chỉ một hoặc ba bit trong bức điện gửi đi bị đảo, bên nhận sẽ so sánh và phát hiện được. Nhưng chỉ cần hai bit trong một bức điện bị lỗi, thì bên nhận sẽ không phát hiện được nhờ bit chẵn lẻ. Nói một cách khác, số bit lỗi chắc chắn phát hiện được ở đây là chỉ 1. Vì vậy, khoảng cách Hamming của phương pháp bit chẵn lẻ một chiều luôn là 2. Điều này nói lên khả năng phát hiện lỗi thấp, vậy bit chẵn lẻ ít khi được dùng độc lập mà thường phải kết hợp với các phương pháp khác.

Như đã nêu, tỉ giữa chiều dài thông tin nguồn và thông tin bổ trợ ảnh hưởng mạnh tới hiệu quả của phương pháp. Ở đây, thông tin bổ trợ chỉ là 1 bit. Trong thực tế, chiều dài thông tin nguồn thường được chọn là 7 hoặc 8 bit. Một ví dụ tiêu biểu sử dụng bit chẵn lẻ đã được nêu trong giao thức UART (xem phần 2.4.2).
