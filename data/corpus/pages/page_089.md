<!-- PAGE 89 | SOURCE page_089.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Nhận được không có lỗi. Ta nói "xác suất cao", bởi mỗi bit trong thông tin nguồn tham gia nhiều vòng (cyclic) vào tính toán thông tin bổ trợ nên khả năng "dữ liệu sai mà kết quả đúng" là rất ít.

## Ví dụ minh họa

*   Thông tin cần truyền $I = 110101$
*   Đa thức qui ước $G = 1011$ (tức $x^3 + x + 1$)
*   Thêm 3 bit 0 vào thông tin nguồn $I$, ta có $P = 110101000$
*   Chia đa thức $P : G$ theo kiểu nhị phân

```text
      1011
    ---------
110101000 | 111101
          -1011
          -------
           01100
          -1011
          -------
            01111
           -1011
           -------
             01000
            -1011
            -------
              001100
             -1011
             -------
               0111  <- Phần dư R
```

*   Dây bit được chuyển đi: $D = P + R = 110101111$
*   Giả sử dữ liệu nhận được là $D' = 110101111$
*   Chia đa thức $D' : G$

$$
\begin{array}{r|l}
110101111 & 1011 \\
\hline
& 111101
\end{array}
$$

Phần dư $0000 \rightarrow$ Xác suất rất cao là không có lỗi

Một điều đáng chú ý là tuy phương pháp CRC có vẻ như phức tạp, nhưng thực sự việc thực hiện nó lại rất đơn giản. Phép chia đa thức nhị phân ở đây được thực hiện thuận tiện bởi các phép trừ không có nhớ - hay chính là các phép logic XOR. Bên cạnh đó chỉ cần các phép sao chép và so sánh bit thông thường.

Như ta thấy, khả năng phát hiện lỗi được đặc trưng qua khoảng cách Hamming phụ thuộc hoàn toàn vào cách chọn đa thức qui ước $G$. Tuy nhiên, để phương pháp này đạt được hiệu quả tối ưu, cần cân nhắc cả tổng quan hệ giữa chiều dài của dây bit mang thông tin nguồn và bậc của đa thức $G$. Một cách ký hiệu thường được dùng để chỉ quan hệ này được gọi là mã $(m, n)$, trong đó $m$ là tổng số bit và $n$ là số bit mang dữ liệu. Một cấu trúc bức điện theo tiêu chuẩn DIN 19 244:

[FIGURE:p089_f1 | img:page_089.png]
**Mô tả:** Sơ đồ cấu trúc mã (m,n) theo tiêu chuẩn DIN 19 244.
*Cấu trúc:* Chứa các khối: Mã kiểm soát (Control Code), Dữ liệu (Data), và các vùng định dạng (Header/Footer).
*Tham số:* $m$: Tổng số bit, $n$: Số bit dữ liệu.
*Thứ tự:* Bit đầu tiên là bit kiểm soát, tiếp theo là dữ liệu, cuối cùng là bit kiểm soát.
