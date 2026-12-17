<!-- PAGE 181 | SOURCE page_181.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

Transmission Request), dùng để phân biệt giữa khung dữ liệu (bit trội) và khung yêu cầu dữ liệu (bit lặn).

*   Ở điều khiển dài 6 bit, trong đó 4 bit cuối mã hóa chiều dài dữ liệu (bit trội = 0, bit lặn = 1). Tùy theo dạng khung là chuẩn hay mở rộng mà ý nghĩa của hai bit còn lại khác nhau một chút.
*   Ở dữ liệu có chiều dài từ 0..8 byte, trong đó mỗi byte được truyền đi theo thứ tự từ bit có giá trị cao nhất (MSB) đến bit có giá trị thấp nhất (LSB).
*   Ở kiểm soát lỗi CRC bao gồm 15 bit được tính theo phương pháp CRC và 1 bit lặn phân cách. Đây bit đầu vào để tính bao gồm bit khởi đầu khung, ở phần xử lý, ở điều khiển và ở dữ liệu, với đa thức phát
    $$G = X^{15} + X^{14} + X^{10} + X^8 + X^7 + X^4 + X^3 + 1$$
*   Ở xác nhận ACK (Acknowlegment) gồm 2 bit, được phát đi là các bit lặn. Mỗi trạm nhận được bức điện phải kiểm tra mã CRC, nếu đúng sẽ phát chòng một bit trội trong thời gian nhận được bit ARC đầu tiên (ARC slot). Như vậy, một bức điện được truyền chính xác sẽ có một bit ARC trội nằm giữa hai bit lặn phân cách (một bit phân cách CRC và một bit phân cách ACK).
*   Kết thúc khung được đánh dấu bằng 7 bit lặn.

## Khung lỗi

Một khung lỗi được gửi từ bất kỳ trạm nào phát hiện lỗi trên bus. Khung lỗi bao gồm cờ lỗi (Error Flag) và phân cách lỗi (Error Delimiter). CAN phân biệt hai loại lỗi là lỗi chủ động (Active Error) và lỗi bị động (Passive Error). Tương ứng với chúng là hai dạng cờ lỗi:

*   Dạng cờ lỗi chủ động bao gồm sáu bit trội liền nhau.
*   Dạng cờ lỗi bị động bao gồm sáu bit lặn liền nhau, trừ trường hợp nó bị ghi đè lên bởi các bit trội từ các trạm khác.

Một trạm "lỗi chủ động" khi phát hiện lỗi sẽ báo hiệu bằng cách gửi một cờ lỗi chủ động. Cờ lỗi chủ động vì phạm luật nhĩi bit (xem phần mã hóa bit) hoặc phá bỏ dạng cố định của ở ACK hay ở kết thúc khung. Chính vì vậy, tất cả các trạm khác cũng phát hiện ra lỗi và bắt đầu gửi cờ lỗi. Cuối cùng, dây bit trội quan sát được trên bus thực tế là kết quả của sự xếp chồng nhiều cờ lỗi khác nhau phát riêng từ các trạm. Tổng chiều dài của dây này xê dịch trong khoảng từ 6 tới 12 bit.
