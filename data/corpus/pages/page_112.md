<!-- PAGE 112 | SOURCE page_112.png | ENGINE qwen_vl -->
# 2.8 Kỹ thuật truyền dẫn

## 97

### Hình 2.45: Các phương pháp chặn đầu cuối RS-485/RS-422

| PHƯƠNG PHÁP | Không chặn | Song song | RC | Tín cậy |
| :--- | :--- | :--- | :--- | :--- |
| **TỐC ĐỘ:** | Thấp | Cao | Trung bình | Cao |
| **C. LƯỢNG:** | Kém | Tốt | Hạn chế | Tốt |
| **TỐN HAO NGUỒN:** | Thấp | Cao | Thấp | Cao |

Phương pháp thứ hai được gọi là chặn RC, sử dụng kết hợp một tụ C mắc nối tiếp với điện trở R. Mạch RC này cho phép khắc phục nhược điểm của cách sử dụng một điện trở thuần nêu trên. Trong lúc tín hiệu ở giai đoạn quá độ, tụ C có tác dụng ngắn mạch và trở R có tác dụng chặn đầu cuối. Khi tụ C đảo chiều sẽ cản trở dòng một chiều và vì thế có tác dụng giảm tải. Tuy nhiên, hiệu ứng thông thấp (lowpass) của mạch RC không cho phép hệ thống làm việc với tốc độ cao.

Một biến thể của phương pháp chặn song song cũng được sử dụng rộng rãi có tên là chặn tín cậy, bởi nó có tác dụng khác nữa là tạo thiên áp tín cậy (fall-safe biasing) đảm bảo một dòng tối thiểu cho trường hợp bus rối hoặc có sự cố.

#### Nối đất

Mặc dù mức tín hiệu được xác định bằng điện áp chênh lệch giữa hai dây dẫn A và B không có liên quan tới đất, hệ thống RS-485 vẫn cần một đường dây nối đất để tạo một đường thoát cho nhiều chế độ chung và các dòng khác, ví dụ dòng đầu vào bộ thu. Một sai lầm thường gặp trong thực tế là chỉ dùng dây ấy để nối hai trạm. Trong trường hợp như vậy, dòng chế độ chung sẽ tìm cách quay ngược trở lại nguồn phát, bức xạ nhiều ra môi trường xung quanh, ảnh hưởng tới tính tương thích điện từ của hệ thống. Nối đất sẽ có tác dụng tạo một đường thoát trở kháng nhỏ tại một vị trí nhất định, giúp giảm thiểu bức xạ.

![Hình 2.45](img/page_97.png)

**Hình 2.45**: Các phương pháp chặn đầu cuối RS-485/RS-422

*   **A, B**: Hai dây dẫn tín hiệu.
*   **V+**: Nguồn dương.
*   **GND**: Trỏ đất.
*   **R**: Điện trở.
*   **C**: Tụ điện.

Các sơ đồ minh họa bốn phương pháp chặn đầu cuối khác nhau:
1.  **Không chặn**: Hai dây dẫn A và B mở đầu.
2.  **Song song**: Hai dây dẫn A và B được nối với nhau qua một điện trở R.
3.  **RC**: Dây dẫn A nối với tụ C mắc nối tiếp với điện trở R, dây dẫn B nối với điện trở R.
4.  **Tín cậy**: Dây dẫn A nối với tụ C mắc nối tiếp với điện trở R, dây dẫn B nối với điện trở R, toàn bộ mạch được nối đất qua điện trở.
