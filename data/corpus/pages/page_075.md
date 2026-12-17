<!-- PAGE 75 | SOURCE page_075.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Về nguyên tắc, TDMA có thể thực hiện theo nhiều cách khác nhau. Có thể phân chia thứ tự truy nhập bus theo vị trí sắp xếp của các trạm trong mạng, theo thứ tự địa chỉ, hoặc theo tính chất của các hoạt động truyền thông. Cũng có thể kết hợp TDMA với phương pháp chủ/tổ nhưng cho phép các trạm tổ giao tiếp trực tiếp. Có hệ thống lại sử dụng một bức điện tổng hợp có cấu trúc giống như sơ đồ phân chia thời gian trên Hình 2.22 để các trạm có thể đọc và ghi dữ liệu vào phần tương ứng.

Cũng như phương pháp chủ/tổ, chính vì tính chất tiên định của cách phân chia thời gian mà phương pháp này thích hợp cho các ứng dụng thời gian thực. Trong một số trường hợp, người ta cũng áp dụng kết hợp hai phương pháp chủ/tổ và TDMA.

## 2.5.4 Token Passing

Token là một bức điện ngắn không mang dữ liệu, có cấu trúc đặc biệt để phân biệt với các bức điện mang thông tin nguồn, được dùng tương tự như một chìa khóa. Một trạm được quyền truy nhập bus và gửi thông tin đi chỉ trong thời gian nó được giữ token. Sau khi không còn nhu cầu gửi thông tin, trạm đang giữ token sẽ phải gửi tiếp tới trạm khác theo một trình tự nhất định. Nếu trình tự được dùng của trình tự sắp xếp vật lý trong một mạch vòng (tích cực hoặc không tích cực), ta dùng khái niệm *Token Ring* (chuẩn IEEE 802.4). Còn nếu trình tự được qui định chỉ có tính chất logic như ở cấu trúc bus (ví dụ theo thứ tự địa chỉ), ta nói tới *Token Bus* (chuẩn IEEE 802.5). Trong mọi trường hợp đều hình thành một mạch vòng logic.

[FIGURE:p23_f1 | img:page_075.png]

Hình 2.23: Hai dạng của phương pháp Token Passing
