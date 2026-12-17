<!-- PAGE 184 | SOURCE page_184.png | ENGINE qwen_vl -->
# 4.2 CAN

## 4.2.6 Bảo toàn dữ liệu

Nhằm đảm bảo mức an toàn tối đa trong truyền dẫn dữ liệu, mỗi trạm CAN đều sử dụng kết hợp nhiều biện pháp để tự kiểm tra, phát hiện và báo hiệu lỗi. Các biện pháp kiểm soát lỗi sau đây được áp dụng:

* Theo dõi mức tín hiệu của mỗi bit truyền đi và so sánh với tín hiệu nhận được trên bus
* Kiểm soát qua mã CRC
* Thực hiện nhồi bit (nhồi một bit nghịch đảo sau năm bit giống nhau)
* Kiểm soát khung thông báo.

Với các biện pháp trên, hiệu quả đạt được là:

* Phát hiện được tất cả các lỗi toàn cục
* Phát hiện được tất cả các lỗi cục bộ tại bộ phát
* Phát hiện được tới 5 bit lỗi phân bố ngẫu nhiên trong một bức điện
* Phát hiện được các lỗi đột ngột có chiều dài nhỏ hơn 15 bit trong một thông báo
* Phát hiện được các lỗi có số bit lỗi là chẵn
* Tỉ lệ lỗi còn lại (xác suất một thông báo còn bị lỗi không phát hiện) nhỏ hơn $4.7 \cdot 10^{-11}$.

Tất cả các trạm nhận thông báo phải kiểm tra sự nguyên vẹn của thông tin và xác nhận thông báo. Khi phát hiện ra sự sai lệch trong một thông báo, các trạm đều có trách nhiệm truyền khung lỗi. Các thông báo bị lỗi đó sẽ bị dừng và được tự động phát lại. Thời gian hồi phục từ khi phát hiện lỗi đến khi bắt đầu gửi thông báo tiếp theo tối đa là 31 thời gian bit, nếu như không có lỗi xảy ra tiếp theo.

Các trạm CAN có khả năng phân biệt giữa nhiều nhất thời với lỗi kéo dài, ví dụ lỗi khi một trạm có sự cố. Các trạm bị hỏng sẽ được tự động tách ra khỏi mạng (về mặt logic).
