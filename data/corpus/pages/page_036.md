<!-- PAGE 36 | SOURCE page_036.png | ENGINE qwen_vl -->
# Chương 2.2 Chế độ truyền tải

## 2.2.1 Truyền bit song song và truyền bit nối tiếp

### Truyền bit song song

Phương pháp truyền bit song song (Hình 2.5a) được dùng phổ biến trong các bus nội bộ của máy tính như bus địa chỉ, bus dữ liệu và bus điều khiển. Tốc độ truyền tài phụ thuộc vào số các kênh dẫn, hay cũng chính là độ rộng của một bus song song, ví dụ 8 bit, 16 bit, 32 bit hay 64 bit. Chính vì nhiều bit được đi đồng thời, vấn đề đồng bộ hóa tại nơi phát và nơi nhận tín hiệu phải được giải quyết. Điều này gây trở ngại lớn khi khoảng cách giữa các đối tác truyền thông tăng lên. Ngoài ra, giá thành cho các bus song song cũng là một yếu tố dẫn đến phạm vi ứng dụng của phương pháp truyền này chỉ hạn chế ở khoảng cách nhỏ, có yêu cầu rất cao về thời gian và tốc độ truyền.

### Truyền bit nối tiếp

Với phương pháp truyền bit nối tiếp, từng bit được chuyển đi một cách tuần tự qua một đường truyền duy nhất (Hình 2.5b). Tuy tốc độ bit vì thế bị hạn chế, nhưng cách thức hiện lại đơn giản, độ tin cậy của dữ liệu cao. Tất cả các mạng truyền thông công nghiệp đều sử dụng phương pháp truyền này.

[FIGURE:p25_f1 | img:page_036.png]
**Hình 2.5:** Truyền bit song song (a) và truyền bit nối tiếp (b)

Một mạng truyền thông công nghiệp có nhiệm vụ kết nối các thiết bị kỹ thuật có khả năng xử lý thông tin hay nói cách khác là xử lý dữ liệu. Những thiết bị đó dù tồn tại dưới dạng này hay dạng khác cũng đều là những máy tính, có bộ vi xử lý và hệ thống bus nội bộ song song. Vì vậy, để có thể dùng phương pháp truyền nối tiếp, ta cần các bộ chuyển đổi giữa bus song song và nối tiếp, như được minh họa trên Hình 2.6.
