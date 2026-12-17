<!-- PAGE 84 | SOURCE page_084.png | ENGINE qwen_vl -->
# Chương 2.7 Bảo toàn dữ liệu

## Mục 2.7.1 Hiệu suất truyền dữ liệu

### Tiểu mục 2.7.1.1 Công thức tính hiệu suất

Hiệu suất truyền dữ liệu $E$ là một thông số đặc trưng cho việc sử dụng hiệu quả các bức điện phục vụ chức năng bảo toàn dữ liệu, được tính bằng tỉ lệ số bit mang thông tin nguồn (bit dữ liệu) không bị lỗi trên toàn bộ số bit được truyền. Ta có:

$$E = \frac{m(1-p)^n}{n}$$

Trong đó:
*   $m$: Số lượng bit dữ liệu trong mỗi bức điện
*   $n$: Chiều dài bức điện
*   $p$: Tỉ lệ bit lỗi

#### Ví dụ 1: Cấu trúc đơn giản

| Tham số | Giá trị | Ghi chú chi tiết |
| :--- | :--- | :--- |
| $m$ | 8 bit | Bit dữ liệu thuần túy |
| $n$ | 11 bit | (1 bit đầu + 8 bit dữ liệu + 1 bit chèn lẻ + 1 bit cuối) |
| $p$ | $10^{-3}$ | Tỉ lệ lỗi giả định |
| **Kết quả** | **$E = 0,72$** | Hiệu suất truyền dữ liệu |

#### Ví dụ 2: Cấu trúc CRC

| Tham số | Giá trị | Ghi chú chi tiết |
| :--- | :--- | :--- |
| $m$ | 8 bit | Bit dữ liệu thuần túy |
| $n$ | 24 bit | (4 bit đầu + 8 bit dữ liệu + 8 bit CRC + 4 bit cuối) |
| $p$ | $10^{-3}$ | Tỉ lệ lỗi giả định |
| **Kết quả** | **$E = 0,325$** | Hiệu suất truyền dữ liệu |

#### Ví dụ 3: Cấu trúc Start/Stop

| Tham số | Giá trị | Ghi chú chi tiết |
| :--- | :--- | :--- |
| $m$ | 8 bit | Bit dữ liệu thuần túy |
| $n$ | 19 bit | (4 start bit + 8 bit dữ liệu + 3 bit CRC + 4 stop bit) |
