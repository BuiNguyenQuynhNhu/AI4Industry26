<!-- PAGE 8 | SOURCE page_008.png | ENGINE qwen_vl -->
# Chương 2: Các phương thức truyền dẫn tín hiệu

## Mục 2.6: Bảo toàn dữ liệu

### Tiểu mục 2.6.1: Đặt vấn đề

Trong quá trình truyền dẫn tín hiệu số qua các đường dây điện thoại hoặc cáp quang, dữ liệu thường bị nhiễu, sai lệch hoặc mất mát do các yếu tố như:
*   **Nhiễu điện từ:** Từ các nguồn phát sóng vô tuyến, động cơ điện, sét đánh...
*   **Sai lệch tín hiệu:** Do độ dài đường truyền quá lớn, gây ra hiện tượng suy hao tín hiệu.
*   **Mất gói tin:** Do lỗi bộ nhớ trong thiết bị đầu cuối hoặc lỗi phần cứng trên đường truyền.

Để đảm bảo tính chính xác của dữ liệu khi truyền đi, người ta sử dụng các kỹ thuật kiểm tra và sửa lỗi, bao gồm việc thêm các bit kiểm tra vào dữ liệu gốc trước khi truyền.

### Tiểu mục 2.6.2: Bit chẵn lẻ (Parity bit)

**Nguyên lý hoạt động:**
Bit chẵn lẻ là một bit bổ sung được thêm vào chuỗi dữ liệu để kiểm tra xem tổng số lượng bit "1" trong chuỗi đó là chẵn hay lẻ.

Quy ước:
*   Nếu tổng số bit "1" là **chẵn**: Bit chẵn lẻ = **0**.
*   Nếu tổng số bit "1" là **lẻ**: Bit chẵn lẻ = **1**.

**Ví dụ minh họa:**

| Dữ liệu gốc (Data) | Tổng số bit "1" | Bit chẵn lẻ (Parity) | Kết quả cuối cùng |
| :---: | :---: | :---: | :---: |
| 1010 | 2 (Chẵn) | 0 | 10100 |
| 1111 | 4 (Chẵn) | 0 | 11110 |
| 1011 | 3 (Lẻ) | 1 | 10111 |

**Ưu điểm:**
*   Đơn giản, dễ thực hiện.
*   Phát hiện được lỗi đơn bit (Single-bit error).

**Hạn chế:**
*   Không thể phát hiện lỗi nhiều bit (Multiple-bit errors). Ví dụ: Nếu dữ liệu gốc là `1111` (tổng 4, chẵn) và bị lỗi thành `1101` (tổng 3, lẻ), hệ thống sẽ thêm bit chẵn lẻ là 1, tạo ra kết quả `11011`. Khi nhận lại, tổng vẫn là lẻ, nhưng nếu so với dữ liệu gốc ban đầu thì vẫn thấy sai. Tuy nhiên, nếu lỗi xảy ra ở cả hai bit đầu tiên (ví dụ `1111` -> `0011`), tổng số bit "1" vẫn giữ nguyên tính chất (4 -> 2), hệ thống sẽ cho kết quả đúng mặc dù dữ liệu đã bị thay đổi hoàn toàn.

### Tiểu mục 2.6.3: Bit chẵn lẻ 2 chiều

Để khắc phục hạn chế của bit chẵn lẻ thông thường, người ta áp dụng phương pháp **Bit chẵn lẻ 2 chiều** (Two-way Parity Check).

**Cách hoạt động:**
Thay vì chỉ xét tổng số bit "1", phương pháp này xét sự thay đổi của bit giữa hai lần truyền liên tiếp (hoặc giữa hai dòng dữ liệu liên tiếp).

*   Nếu số bit "1" tăng lên hoặc giảm xuống so với lần trước: Thêm bit chẵn lẻ = **1**.
*   Nếu số bit "1" không đổi: Thêm bit chẵn lẻ = **0**.

**Ví dụ minh họa:**

| Lần truyền | Dữ liệu | Tổng bit "1" | Thay đổi? | Bit chẵn lẻ 2 chiều |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 1010 | 2 | - | 0 |
| 2 | 1110 | 3 | Có (Tăng) | 1 |
| 3 | 1100 | 2 | Có (Giảm) | 1 |
| 4 | 1111 | 4 | Có (Tăng) | 1 |

**Ưu điểm:**
*   Phát hiện được lỗi đơn bit và một số loại lỗi đa bit nhất định.

**Hạn chế:**
*   Chỉ phát hiện được lỗi khi có sự thay đổi về số lượng bit "1". Nếu lỗi xảy ra mà không làm thay đổi tổng số bit "1" (ví dụ: đảo ngược vị trí của hai bit "1"), phương pháp này sẽ không phát hiện được lỗi.

### Tiểu mục 2.6.4: CRC (Cyclic Redundancy Check)

CRC là một kỹ thuật kiểm tra lỗi dựa trên phép chia đa thức trong đại số nhị phân (Polynomial division over GF(2)). Đây là phương pháp mạnh mẽ nhất trong số các phương pháp kiểm tra lỗi đơn giản.

**Nguyên lý hoạt động:**
1.  **Mã hóa:** Dữ liệu gốc được coi là một đa thức $D(x)$, trong đó biến $x$ có hệ số là 0 hoặc 1.
2.  **Phân phối:** Một đa thức sinh ra (Generator Polynomial) $G(x)$ được chọn sẵn.
3.  **Tính toán:** Thực hiện phép chia đa thức $D(x)$ cho $G(x)$ trong trường hữu hạn GF(2).
    *   Trong GF(2): $1 + 1 = 0$, $0 + 0 = 0$.
    *   Phép trừ tương đương với phép cộng.
4.  **Phần dư:** Phần dư của phép chia ($R(x)$) sẽ là giá trị kiểm tra (Check Value).
5.  **Truyền dẫn:** Dữ liệu gốc được ghép nối với phần dư $R(x)$ để tạo thành khung dữ liệu cần truyền.

**Công thức tính CRC:**
Nếu $D(x)$ là đa thức biểu diễn dữ liệu gốc và $G(x)$ là đa thức sinh ra, thì CRC được tính như sau:

$$ R(x) = D(x) \pmod{G(x)} $$

Trong đó:
*   $D(x) = d_n x^n + d_{n-1} x^{n-1} + ... + d_1 x + d_0$
*   $G(x) = g_m x^m + g_{m-1} x^{m-1} + ... + g_1 x + g_0$
*   $R(x)$ là phần dư, bậc của $R(x)$ luôn nhỏ hơn bậc của $G(x)$.

**Ví dụ minh họa:**
Giả sử dữ liệu gốc là `1011` và đa thức sinh ra là `1101` (tương ứng với $x^3+x+1$).

1.  **Chuẩn bị:** Thêm $k$ bit "0" vào cuối dữ liệu gốc, trong đó $k$ là bậc của đa thức sinh ra trừ
