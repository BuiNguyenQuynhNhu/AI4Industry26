<!-- PAGE 105 | SOURCE page_105.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì hình ảnh bạn cung cấp là **trang 90** của tài liệu, chứ không phải **trang 105**.

Dựa vào nội dung trong hình ảnh bạn đã gửi, đây là bản chuyển đổi sang Markdown chính xác:

```markdown
# Chương 2: Cơ sở kỹ thuật

## 2.8.3 RS-422

Khác với RS-232, RS-422 sử dụng tín hiệu điện áp chênh lệch đối xứng giữa hai dây dẫn A và B, nhờ vậy giảm được nhiễu và cho phép tăng chiều dài dây dẫn một cách đáng kể. RS-422 thích hợp cho phạm vi truyền dẫn tới 1200 mét mà không cần bộ lặp. Điện áp chênh lệch dương ứng với trạng thái logic 0 và âm ứng với trạng thái logic 1. Điện áp chênh lệch ở đầu vào bên nhận có thể xuống tới 200mV. Một vài thông số quan trọng được tóm tắt trong bảng 2.3.

### Bảng 2.3: Tóm tắt các thông số quan trọng của RS-422

| Thông số | Điều kiện | Tối thiểu | Tối đa |
| :--- | :--- | :--- | :--- |
| Điện áp đầu ra hở mạch | | $\pm 10\text{V}$ | |
| Điện áp đầu ra khi có tải | $R_T = 100\Omega$ | $\pm 2 \text{ V}$ | |
| Trở kháng đầu ra | | | $100\Omega$ |
| Dòng ra ngắn mạch | | | $\pm 150\text{mA}$ |
| Thời gian quá độ đầu ra | $R_T = 100\Omega$ | | $10\% \ T_B^*$ |
| Điện áp chế độ chung đầu ra $V_{OC}$ | $R_T = 100\Omega$ | | $\pm 3\text{V}$ |
| Độ nhạy cảm đầu vào | $-7\text{V} \le \text{VCM} \le 7\text{V}$ | | $\pm 200\text{mV}$ |
| Điện áp chế độ chung $V_{CM}$ | | $-7\text{V}$ | $7\text{V}$ |
| Trở kháng đầu vào | | $4\text{k}\Omega$ | |

* $T_B$ - Thời gian bit

Trong cấu hình ghép nối tối thiểu cho RS-422 cần một đôi dây dùng để truyền dẫn tín hiệu (A và B). Trong cấu hình này chỉ có thể dùng phương pháp truyền một chiều (simplex) hoặc hai chiều gián đoạn (half-duplex),

![Hình 2.38: Một số ví dụ ghép nối với RS-232](img/page_90.png)

**Hình 2.38:** Một số ví dụ ghép nối với RS-232

a) Cấu hình ghép nối tối thiểu

b) Chế độ bắt tay

TxD: Transmit Data  
RxD: Receive Data  
RTS: Request To Send  
CTS: Clear To Send  
DTR: Data Terminal Ready  
DSR: Data Set Ready  
GND: Ground
```
