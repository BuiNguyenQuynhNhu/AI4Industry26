<!-- PAGE 90 | SOURCE page_090.png | ENGINE qwen_vl -->
# Chương 2.6 Bảo toàn dữ liệu

## 2.6.1 Mã hóa dữ liệu

Tên gọi: Mã $(8i+8, 8i)$, với $i = 1...15$ là số byte (octet) của dữ liệu

Lớp cấu trúc (format class): FT2

Đa thức phát: $G = 11100101$, tức $x^7 + x^6 + x^5 + x^2 + 1$

Khoảng cách Hamming: HD = 4

Ví dụ với $i = 7$, ta sẽ có mã $(64, 56)$, tức bức điện dài 8 byte chứa 7 byte dữ liệu. Trong 8 bit kiểm lỗi có 7 bit là phần dư R được tính theo phương pháp CRC, bit còn lại chính là parity bit chẵn của R, sau đó giá trị mỗi bit lại được đảo lại.

## 2.6.5 Nhồi bit (Bit Stuffing)

Nhồi bit (bit stuffing) thường không được coi như một phương pháp bảo toàn dữ liệu độc lập, mà thường được sử dụng với mục đích chính là tạo một dãy bit thuận lợi cho việc đóng gói dữ liệu và mã hóa bit. Các bức điện thường dùng một dãy bit đặc biệt làm cờ hiệu khởi đầu và kết thúc, do vậy đòi hỏi trong phần còn lại không được phép xuất hiện mẫu bit này. Bên cạnh đó, trong quá trình mã hóa bit người ta cũng cố gắng triệt tiêu dòng một chiều bằng cách loại bỏ các chuỗi dài bit 1 liên tục. Vì vậy, người ta tìm cách nhồi thêm một số bit vào dãy bit nguyên bản để tránh xuất hiện chuỗi dài bit 1 liên tục như trên tránh trùng lặp với một số mẫu bit đặc biệt. Hiệu ứng của cách làm này chính là tạo điều kiện cho bên nhận để phát hiện lỗi hơn, ví dụ trong trường hợp mẫu bit đặc biệt xuất hiện trong phần nội dung của bức điện nhận được.

Phương pháp nhồi bit được thực hiện theo nguyên tắc sau:

*   **Bên gửi:** Nếu trong dữ liệu có $n$ bits 1 đứng liền nhau thì thêm một bit 0 vào ngay sau đó. Như vậy trong dãy bit được chuyển đi không thể xuất hiện $n+1$ bits 1 đi liền nhau.
*   **Bên nhận:** Nếu phát hiện thấy $n$ bits 1 liền nhau mà bit tiếp theo là 0 thì được tách ra, còn nếu là bit 1 thì dữ liệu chắc chắn bị lỗi.

Ví dụ với $n = 5$ (như ở CAN-Bus):

*   Thông tin nguồn $I = 0111111$
*   Thông tin gửi đi $D = 01111101$
*   Nếu thông tin nhận được $D' = 01111101$, bên nhận có thể coi xác suất cao không có lỗi, thông tin nguồn I sẽ được hồi phục bằng cách bỏ đi bit 0 đứng sau năm bit 1 (gạch chân).
