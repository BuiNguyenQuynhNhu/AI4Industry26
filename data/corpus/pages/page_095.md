<!-- PAGE 95 | SOURCE page_095.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.7.5 FSK

Trong phương pháp điều chế dịch tần số FSK (Frequency Shift Keying), hai tần số khác nhau được dùng để mã hóa các trạng thái logic 0 và 1, như được mô tả trên Hình 2.29. Đây chính là phương pháp điều chế tần số tín hiệu mang, hay truyền tải đại lượng.

[FIGURE:p2.29_f1 | img:page_095.png]
**Hình 2.29:** Mã hóa dịch tần số FSK

Tín hiệu có dạng hình sin, các tần số có thể bằng hoặc là bội số tần số nhịp bus nên có thể dùng để đồng bộ nhịp. Một ưu điểm tiếp theo của phương pháp này là độ bền vững đối với tác động nhiễu. Nhờ tính chất điều hòa của tín hiệu mà dòng một chiều được triệt tiêu, nên có thể sử dụng chỉnh lưu để đồng bộ nguồn nuôi các thiết bị kết nối mạng.

Một nhược điểm của FSK là tần số tín hiệu tương đối cao. Điều này một mặt dẫn đến khả năng gây nhiễu mạnh đối với bên ngoài và mặt khác hạn chế việc tăng tốc độ truyền. Thực tế, phương pháp này chỉ được sử dụng cho các hệ thống có tốc độ truyền tương đối thấp.

## 2.8 Kỹ thuật truyền dẫn

Truyền dữ liệu nối tiếp, không đồng bộ là phương pháp được sử dụng chủ yếu trong các hệ thống mạng truyền thông công nghiệp. Với phương pháp này, các bit được truyền từ bên gửi tới bên nhận một cách tuần tự trên cùng một đường truyền. Cùng chính vì không có một đường dây riêng biệt mang tín hiệu nhịp, nên việc đồng bộ hóa thuộc trách nhiệm do bên gửi và bên nhận thỏa thuận trên cơ sở một giao thức truyền thông.
