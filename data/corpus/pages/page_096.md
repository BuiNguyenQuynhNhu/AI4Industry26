<!-- PAGE 96 | SOURCE page_096.png | ENGINE qwen_vl -->
# Chương 2 Kỹ thuật truyền dẫn

## Mục 2.8 Các chuẩn truyền dẫn TIA/EIA

EIA (Electronic Industry Association) và TIA (Telecommunication Industry Association) là các hiệp hội đã xây dựng và phát triển một số chuẩn giao diện cho truyền thông công nghiệp, trong đó có các chuẩn truyền dẫn nối tiếp. Theo nghĩa truyền thống, một chuẩn truyền dẫn nối tiếp trước hết được hiểu là các qui định được thống nhất về giao diện vật lý giữa các thiết bị cuối xử lý dữ liệu (Data Terminal Equipment, DTE) và các thiết bị truyền dữ liệu (Data Communication Equipment, DCE). Một ví dụ tiêu biểu của giao diện DTE/DCE là chuẩn RS-232 giữa máy tính và Modem. Tuy vậy, phạm vi sử dụng các chuẩn truyền nối tiếp không chỉ hạn chế ở việc kết nối giữa DTE và DCE theo nghĩa cổ điển.

Các chuẩn truyền nối tiếp được đề cập tới trong chương mục này là các chuẩn được sử dụng rộng rãi nhất trong truyền thông công nghiệp, đó là EIA/TIA-232, EIA/TIA-422 và đặc biệt là EIA/TIA-485. Trước kia, các chuẩn đó được đặt chữ "RS" ở đầu với nghĩa là "Recommended Standard". Sau này, "RS" đã được thống nhất thay thế bằng "EIA/TIA". Chú ý rằng, chữ cái ở cuối mỗi tên chuẩn ký hiệu phiên bản chính lý, bổ sung. Ví dụ, EIA/TIA-232-E chỉ phiên bản chính lý lần thứ năm của RS-232, EIA/TIA-485-A chỉ phiên bản chính lý lần thứ nhất của RS-485.

Các chuẩn truyền dẫn của EIA/TIA được chia thành ba phạm trù sau:

*   Các chuẩn giao diện trọn vẹn (Complete Interface Standards), ví dụ EIA/TIA-232-F, EIA/TIA-530-A và EIA/TIA-561, đưa ra toàn bộ các qui định về mặt chức năng, về mặt cơ học và về mặt điện học.
*   Các chuẩn riêng về điện học (Electrical Only Standards), ví dụ EIA/TIA-232-F phần 2, EIA/TIA-422-B và EIA/TIA-485-A, chỉ định nghĩa các thông số về mặt điện học, được trích dẫn trong các chuẩn giao diện trọn vẹn.
*   Các chuẩn về chất lượng tín hiệu (Signal Quality Standards), ví dụ EIA-334-A, EIA-363 và EIA-404-A, định nghĩa các thuật ngữ và phương pháp cho việc đánh giá chất lượng tín hiệu.

Phần trình bày dưới đây tập trung vào các vấn đề liên quan tới giao diện về mặt điện học của ba chuẩn EIA/TIA-232-F, EIA/TIA-422-B và EIA/TIA-485-A. Để tiện cho việc trình bày cũng như theo dõi, chữ "RS" sẽ được sử dụng trong suốt phần cuối của cuốn sách này. Do vai trò quan trọng tuyệt đối của RS-485 trong mạng truyền thông công nghiệp, chuẩn này sẽ được mô tả kỹ lưỡng nhất.

[FIGURE:p096_f1 | img:page_096.png]
**Hình 2.8.1:** Sơ đồ giao diện DTE/DCE theo chuẩn RS-232.
*Cấu trúc:* Hiển thị hai thiết bị chính: Data Terminal Equipment (DTE) và Data Communication Equipment (DCE). Giữa chúng là một đường dây truyền dẫn nối tiếp. Các điểm kết nối được đánh dấu rõ ràng để minh họa giao diện vật lý.

[FIGURE:p096_f2 | img:page_096.png]
**Hình 2.8.2:** Sơ đồ giao diện DTE/DCE theo chuẩn RS-422.
*Cấu trúc:* Tương tự hình 2.8.1 nhưng sử dụng chuẩn RS-422. Điểm khác biệt nằm ở loại cáp và cách bố trí các chân kết nối trên connector, phù hợp với yêu cầu điện học của chuẩn này.

[FIGURE:p096_f3 | img:page_096.png]
**Hình 2.8.3:** Sơ đồ giao diện DTE/DCE theo chuẩn RS-485.
*Cấu trúc:* Hiển thị giao diện dựa trên chuẩn RS-485. Cáp kết nối bao gồm các đường dây A và B, thường được dùng cho truyền dẫn đa điểm.

[FIGURE:p096_f4 | img:page_096.png]
**Hình 2.8.4:** So sánh các chuẩn truyền dẫn nối tiếp.
*Cấu trúc:* Bảng so sánh các chuẩn RS-232, RS-422 và RS-485 dựa trên các tiêu chí: Loại cáp, Số điểm kết nối tối đa, Khoảng cách truyền dẫn, Tốc độ truyền dẫn, và Phạm vi ứng dụng.

| Tiêu chí | RS-232 | RS-422 | RS-485 |
| :--- | :--- | :--- | :--- |
| **Loại cáp** | Cáp đôi (Twisted pair) | Cáp đôi (Twisted pair) | Cáp đôi (Twisted pair) |
| **Số điểm kết nối** | Tối đa 2 điểm | Tối đa 1 điểm | Tối đa 15 điểm |
| **Khoảng cách** | ~15 m | ~1200 m | ~1200 m |
| **Tốc độ** | ≤ 9600 bps | ≤ 10 Mbps | ≤ 10 Mbps |
| **Phạm vi ứng dụng** | Máy tính - Modem, Thiết bị cầm tay | Truyền dẫn điểm đơn, Thiết bị công nghiệp | Mạng truyền dẫn công nghiệp, Mạng cảm biến |

[FIGURE:p096_f5 | img:page_096.png]
**Hình 2.8.5:** Cấu trúc pin của chuẩn RS-422.
*Cấu trúc:* Minh họa sơ đồ mạch điện của chuẩn RS-422. Bao gồm các chân kết nối từ connector D-sub, các điện trở pull-up/pull-down, và các đường dây truyền dẫn A/B. Các điện trở giúp xác định trạng thái logic của tín hiệu.

[FIGURE:p096_f6 | img:page_096.png]
**Hình 2.8.6:** Cấu trúc pin của chuẩn RS-485.
*Cấu trúc:* Minh họa sơ đồ mạch điện của chuẩn RS-485. Tương tự RS-422 nhưng có thêm các điện trở pull-up/pull-down ở cả hai đầu của đường dây truyền dẫn để hỗ trợ hoạt động đa điểm.

[FIGURE:p096_f7 | img:page_096.png]
**Hình 2.8.7:** Cấu trúc pin của chuẩn RS-485 (cách khác).
*Cấu trúc:* Minh họa sơ đồ mạch điện của chuẩn RS-485 theo cách bố trí khác, nhấn mạnh vào sự
