<!-- PAGE 81 | SOURCE page_081.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.5 Giới thiệu về các phương pháp truyền dẫn

### 2.5.1 Giới thiệu chung

Trong phần này, chúng ta sẽ xem xét một số phương pháp truyền dẫn phổ biến hiện nay như CSMA/CD, Token Ring, FDDI, v.v. Mỗi phương pháp đều có những ưu điểm và hạn chế riêng.

### 2.5.2 Phương pháp CSMA/CD

CSMA/CD (Carrier Sense Multiple Access with Collision Detection) là phương pháp được sử dụng rộng rãi nhất trong mạng LAN dựa trên Ethernet. Nguyên lý hoạt động của CSMA/CD bao gồm các bước sau:

1. **Kiểm tra kênh (Carrier Sense):** Trước khi gửi dữ liệu, máy tính sẽ kiểm tra xem kênh truyền có đang bị chiếm dụng bởi tín hiệu từ máy khác hay không. Nếu kênh rảnh, máy tính mới bắt đầu gửi dữ liệu.

2. **Gửi dữ liệu:** Khi kênh rảnh, máy tính sẽ gửi dữ liệu vào kênh truyền.

3. **Phát hiện va chạm (Collision Detection):** Trong quá trình gửi dữ liệu, máy tính sẽ liên tục giám sát kênh truyền để phát hiện xem có xảy ra va chạm giữa hai hoặc nhiều máy tính cùng lúc gửi dữ liệu không. Nếu phát hiện va chạm, máy tính sẽ dừng việc gửi dữ liệu ngay lập tức.

4. **Định thời gian chờ (Backoff Algorithm):** Sau khi phát hiện va chạm, máy tính sẽ thực hiện định thời gian chờ trước khi thử lại việc gửi dữ liệu. Thời gian chờ được tính toán ngẫu nhiên dựa trên công thức sau:

$$T_{backoff} = k \times 2^m \times T_s$$

Trong đó:
- $k$: Hệ số điều chỉnh, thường nằm trong khoảng từ 1 đến 10.
- $m$: Số lần va chạm đã xảy ra, bắt đầu từ 0.
- $T_s$: Đơn vị thời gian cơ bản, thường là 50 µs (micro giây).

5. **Lặp lại quá trình:** Nếu sau khi định thời gian chờ mà vẫn chưa thể gửi dữ liệu thành công, máy tính sẽ lặp lại quá trình kiểm tra kênh và gửi dữ liệu cho đến khi hoàn tất việc truyền dữ liệu.

#### Ưu điểm của CSMA/CD

- **Đơn giản và dễ triển khai:** CSMA/CD là phương pháp đơn giản và dễ triển khai, phù hợp với các môi trường mạng nhỏ và lớn.
- **Hiệu quả cao:** Với việc kiểm tra kênh trước khi gửi dữ liệu và phát hiện va chạm, CSMA/CD giúp giảm thiểu sự xung đột giữa các máy tính cùng lúc gửi dữ liệu, từ đó nâng cao hiệu suất truyền dẫn.
- **Phù hợp với môi trường chia sẻ kênh:** CSMA/CD rất phù hợp với các môi trường mạng chia sẻ kênh truyền, nơi nhiều máy tính cùng lúc truy cập vào kênh truyền.

#### Hạn chế của CSMA/CD

- **Không thích hợp với môi trường truyền dẫn tốc độ cao:** Khi tốc độ truyền dẫn tăng lên, khả năng phát hiện va chạm của CSMA/CD sẽ giảm đi, dẫn đến việc tăng tỷ lệ va chạm và giảm hiệu suất truyền dẫn.
- **Khó áp dụng trong môi trường truyền dẫn đường dài:** Do giới hạn về khoảng cách truyền dẫn, CSMA/CD khó áp dụng trong các môi trường truyền dẫn đường dài như mạng quang học hoặc mạng vô tuyến.

### 2.5.3 Phương pháp Token Ring

Token Ring là phương pháp truyền dẫn dựa trên vòng tròn, trong đó mỗi nút mạng sẽ nhận được một token (đơn vị tín hiệu đặc biệt) để gửi dữ liệu. Khi nhận được token, nút mạng sẽ kiểm tra xem có cần gửi dữ liệu không. Nếu có, nút mạng sẽ gắn thông tin vào token và gửi token tiếp theo vòng tròn. Khi vòng tròn quay trở lại nút ban đầu, nút sẽ giải phóng token và bắt đầu vòng mới.

#### Ưu điểm của Token Ring

- **Tránh va chạm:** Vì chỉ có một nút mạng được phép gửi dữ liệu tại một thời điểm, nên Token Ring tránh được tình trạng va chạm giữa các nút mạng.
- **Ổn định và đáng tin cậy:** Token Ring cung cấp một môi trường truyền dẫn ổn định và đáng tin cậy, phù hợp cho các ứng dụng yêu cầu độ chính xác cao.

#### Hạn chế của Token Ring

- **Phức tạp hơn so với CSMA/CD:** Token Ring phức tạp hơn so với CSMA/CD do yêu cầu phải quản lý vòng tròn và token.
- **Không thích hợp với môi trường truyền dẫn tốc độ cao:** Tương tự như CSMA/CD, Token Ring cũng gặp khó khăn khi áp dụng trong môi trường truyền dẫn tốc độ cao.

### 2.5.4 Phương pháp FDDI

FDDI (Fiber Distributed Data Interface) là phương pháp truyền dẫn dựa trên vòng tròn kép, sử dụng hai vòng tròn độc lập để truyền dữ liệu. Một vòng tròn dùng để truyền dữ liệu theo chiều thuận, còn vòng tròn kia dùng để truyền dữ liệu theo chiều nghịch. Khi vòng tròn thuận bị lỗi, dữ liệu sẽ được chuyển sang vòng tròn nghịch để đảm bảo truyền dẫn liên tục.

#### Ưu điểm của FDDI

- **Chống lỗi tốt:** FDDI có khả năng chống lỗi tốt nhờ sử dụng hai vòng tròn độc lập.
- **Tốc độ cao:** FDDI hỗ trợ tốc độ truyền dẫn lên đến 100 Mbps, phù hợp cho các ứng dụng yêu cầu tốc độ cao.

#### Hạn chế của FDDI

- **Chi phí cao:** FDDI đòi hỏi sử dụng cáp quang và thiết bị chuyên dụng, dẫn đến chi phí triển khai cao.
- **Phức tạp:** FDDI phức tạp hơn cả CSMA/CD và Token Ring do yêu cầu phải quản lý hai vòng tròn độc lập.

### 2.5.5 So sánh các phương pháp truyền dẫn

| Tiêu chí          | CSMA/CD       | Token Ring    | FDDI          |
|-------------------|---------------|---------------|---------------|
| Loại mạng         | Chia sẻ kênh  | Vòng tròn     | Vòng tròn kép |
| Khả năng chống lỗi | Trung bình   | Tốt           | Rất tốt       |
| Tốc độ tối đa     | 10 Mbps       | 4 Mbps        | 100 Mbps      |
| Chi phí triển khai | Thấp         | Trung bình    | Cao           |
| Độ phức tạp       | Đơn giản      | Trung bình    | Cao           |

Từ bảng trên, ta có thể thấy rằng mỗi phương pháp truyền dẫn đều có những ưu điểm và hạn chế riêng, tùy thuộc vào nhu cầu cụ thể của từng ứng dụng. Việc lựa chọn phương pháp phù hợp phụ thuộc vào nhiều yếu tố như loại mạng, yêu cầu về tốc độ, chi phí triển khai, và độ phức tạp của hệ thống.
