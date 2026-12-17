<!-- PAGE 102 | SOURCE page_102.png | ENGINE qwen_vl -->
# 2.8 Kỹ thuật truyền dẫn

Một ưu điểm của chuẩn RS-232 là có thể sử dụng công suất phát tương đối thấp, nhờ trở kháng đầu vào hạn chế trong phạm vi từ 3-7k$\Omega$. Bảng 2.2 dưới đây tóm tắt một số thông số điện học quan trọng của RS-232.

## Bảng 2.2: Tóm tắt các thông số quan trọng của RS-232

| Thông số | Điều kiện | Tối thiểu | Tối đa |
| :--- | :--- | :--- | :--- |
| Điện áp đầu ra hở mạch | | | 25V |
| Điện áp đầu ra khi có tải | $3\text{k}\Omega \le R_L \le 7\text{k}\Omega$ | 5V | 15V |
| Trở kháng đầu ra khi cắt nguồn | $-2\text{V} \le V_O \le 2\text{V}$ | | 300$\Omega$ |
| Dòng ra ngắn mạch | | | 500mA |
| Điện dung tải | | | 2500pF |
| Trở kháng đầu vào | $3\text{V} \le V_I \le 25\text{V}$ | 3k$\Omega$ | 7k$\Omega$ |
| Ngưỡng cho giá trị logic 0 | | | 3V |
| Ngưỡng cho giá trị logic 1 | | -3V | |

### Giao diện cơ học

Chuẩn EIA/TIA-232F qui định ba loại giắc cắm RS-232 là DB-9 (chín chân), DB-25 (25 chân) và ALT-A (26 chân), trong đó hai loại đầu được sử dụng rộng rãi hơn. Loại DB-9 cũng đã được chuẩn hóa riêng trong EIA/TIA-574. Trên Hình 2.36 là sơ đồ giắc cắm loại 9 chân cũng như chiều các tín hiệu ghép nối giữa một DTE và một DCE, còn trên Hình 2.37 là sơ đồ giắc cắm 25 chân.

Ý nghĩa của các chân quan trọng được mô tả dưới đây.

*   **RxD (Receive Data):** Đường nhận dữ liệu
*   **TxD (Transmit Data):** Đường gửi dữ liệu
*   **DTR (Data Terminal Ready):** Chân DTR thường ở trạng thái ON khi thiết bị đầu cuối sẵn sàng thiết lập kênh truyền thông. Qua việc giữ mạch DTR ở trạng thái ON, thiết bị đầu cuối cho phép DCE của nó ở chế độ "tự trả lời" chấp nhận lời gọi không yêu cầu. Mạch DTR ở trạng thái OFF chỉ khi thiết bị đầu cuối không muốn DCE của nó chấp nhận lời gọi từ xa (chế độ cục bộ).
*   **DSR (Data Set Ready, DCE Ready):** Cả hai modem chuyển mạch DSR sang ON khi một đường truyền thông đã được thiết lập giữa hai bên.
