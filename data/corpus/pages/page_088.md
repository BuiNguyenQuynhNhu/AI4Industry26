<!-- PAGE 88 | SOURCE page_088.png | ENGINE qwen_vl -->
# Chương 2.6 Bảo toàn dữ liệu

## 2.6.4 CRC

CRC (Cyclic Redundancy Check) còn được gọi là phương pháp mã đa thức hoặc mã vòng. Phương pháp này được sử dụng trong hầu hết các hệ thống truyền thông. Tuy cái tên của nó không biểu hiện nhiều, nhưng ý tưởng ở đây là thông tin kiểm lỗi (ở đây được gọi là *checksum*) phải được tính bằng một thuật toán thích hợp, trong đó giá trị mỗi bit của thông tin nguồn đều được tham gia nhiều lần vào quá trình tính toán.

Để tính toán thông tin kiểm lỗi đó, người ta dùng một "đa thức phát" $G$ (generator polynomial) có một dạng đặc biệt. Chính vì thế phương pháp này còn được gọi là phương pháp dùng đa thức. $G$ được qui ước dưới dạng nhị phân, tức các hệ số của nó chỉ có giá trị 1 hoặc 0 tương ứng với các chữ số trong một dãy bit. Ví dụ:

Dạng đa thức: $G = x^7 + x^6 + x^5 + (0x^4 + 0x^3) + x^2 + (0x^1) + 1$

Dạng nhị phân: $G = \{11100101\}$

Dạng octal: $G = \{345\}$

### Nguyên tắc cơ bản của phương pháp CRC

Giả sử đa thức $G$ có bậc $n$, ví dụ $x^3+x+1$ tương ứng với dãy bit $\{1011\}$. Dãy bit mang thông tin nguồn $I$ được thêm vào $n$ bit 0 và coi như một đa thức nhị phân $P$. Ví dụ thông tin nguồn là $\{110101\}$ thì sau khi thêm 3 bit 0, ta có dãy bit $\{110101000\}$ tương ứng với đa thức $P = x^8+x^7+x^5+x^3$.

*   Đa thức $P$ được chia cho đa thức $G$, dựa vào các qui tắc đơn giản của phép trừ không có nhớ như sau:
    *   $1 - 1 = 0$
    *   $0 - 0 = 0$
    *   $1 - 0 = 1$
    *   $0 - 1 = 1$

*   Không cần quan tâm tới kết quả của phép chia, phần dư $R$ (lấy $n$ chữ số) của phép chia được thay thế vào chỗ của $n$ chữ 0 bổ sung trong $P$, tức là ta có $D = P + R$. Theo tính chất của phép chia đa thức nhị phân, nếu $D-R$ chia hết cho $G$ thì $D=P+R$ cũng vậy. $R$ được gọi là *checksum* và $D$ chính là dãy bit được gửi đi thay cho $I$.

*   Giả sử dãy bit nhận được là $D'$ không chia hết cho $G$ thì tức là $D$ khác $D'$, ta có thể khẳng định được rằng bức điện chắc chắn bị lỗi. Ngược lại, nếu $D'$ chia hết cho $G$, thì xác suất rất cao là bức điện
