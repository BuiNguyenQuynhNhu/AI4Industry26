<!-- PAGE 106 | SOURCE page_106.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì hình ảnh bạn cung cấp là **trang 91** của tài liệu, chứ không phải **trang 106**.

Dựa trên nội dung trong hình ảnh bạn đã gửi, đây là bản chuyển đổi sang Markdown chính xác:

```markdown
# 2.8 Kỹ thuật truyền dẫn

tức trong một thời điểm chỉ có một tín hiệu duy nhất được truyền đi. Để thực hiện truyền hai chiều toàn phần (full-duplex) ta cần hai đôi dây.

RS-422 có khả năng ghép nối điểm-điểm, hoặc điểm-nhiều điểm trong một mạng đơn giản - cụ thể là duy nhất một trạm được phát và 10 trạm có thể nhận tín hiệu. Tuy vậy, trong thực tế RS-422 thường chỉ được dùng để ghép nối điểm-điểm với mục đích thay thế RS-232 cho khoảng cách truyền thông lớn và tốc độ cao hơn.

Trong cả hai trường hợp sử dụng cấu hình hai dây hay bốn dây, việc sử dụng thêm một dây đất (C) đóng một vai trò khác rất quan trọng, tuy không giúp gì cho việc xác định giá trị logic tương ứng với mức tín hiệu. Trên một khoảng cách vài trăm đến hàng ngàn mét, mức điện áp đất có thể rất khác nhau. Điều cần thiết ở đây là giữ một mức điện áp chế độ chung $V_{CM}$ cho các trạm tham gia ở một giới hạn qui định, nếu không dữ liệu truyền đi sẽ bị mất và các cổng kết nối sẽ bị phá hỏng. Ngưỡng giới hạn qui định cho $V_{CM}$ đối với RS-422 là $\pm 7V$.

## 2.8.4 RS-485

### Đặc tính điện học

Về các đặc tính điện học, RS-485 và RS-422 giống nhau về cơ bản. RS-485 cũng sử dụng tín hiệu điện áp chênh lệch đối xứng giữa hai dây dẫn A và B. Ngưỡng giới hạn qui định cho VCM đối với RS-485 được nói rộng ra khoảng -7V đến 12V, cũng như trở kháng đầu vào cho phép lớn gấp ba lần so với RS-422. Các thông số quan trọng được tóm tắt trong bảng 2.4.

#### Bảng 2.4: Tóm tắt các thông số quan trọng của RS-485

| Thông số | Điều kiện | Tối thiểu | Tối đa |
| :--- | :--- | :--- | :--- |
| Điện áp đầu ra hở mạch | | $\pm 1,5V$ | $\pm 6V$ |
| Điện áp đầu ra khi có tải | $R_{LOAD} = 54\Omega$ | $\pm 1,5V$ | $\pm 5V$ |
| Dòng ra ngắn mạch | | | $\pm 250mA$ |
| Thời gian quá độ đầu ra | $R_{LOAD} = 54\Omega$<br>$C_{LOAD} = 54pF$ | | $30\% \ T_B^*$ |
| Điện áp chế độ chung đầu ra $V_{OC}$ | $R_{LOAD} = 54\Omega$ | -1V | 3V |
| Độ nhạy cảm đầu vào | $-7V \leq V_{CM} \leq 12V$ | | $\pm 200mV$ |
| Điện áp chế độ chung $V_{CM}$ | | -7V | 12V |
| Trở kháng đầu vào | | 12k$\Omega$ | |
```
