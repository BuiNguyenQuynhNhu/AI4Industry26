<!-- PAGE 61 | SOURCE page_061.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Lớp vật lý (physical layer)

Lớp vật lý là lớp dưới cùng trong mô hình phân lớp chức năng truyền thông của một trạm thiết bị. Lớp này đảm nhiệm toàn bộ công việc truyền dẫn dữ liệu bằng phương tiện vật lý. Các qui định ở đây mô tả giao diện vật lý giữa một trạm thiết bị và môi trường truyền thông:

*   Các chi tiết về cấu trúc mạng (bus, cây, hình sao,...)
*   Kỹ thuật truyền dẫn (RS-485, MBP, truyền cáp quang,...)
*   Phương pháp mã hóa bit (NRZ, Manchester, FSK,...)
*   Chế độ truyền tải (dải rộng/dải cơ sở/dải mang, đồng bộ/không đồng bộ)
*   Các tốc độ truyền cho phép
*   Giao diện cơ học (phích cắm, jack cắm,...).

Lưu ý rằng lớp vật lý hoàn toàn không đề cập tới môi trường truyền thông, mà chỉ nói tới giao diện với nó. Có thể nói, qui định về môi trường truyền thông nằm ngoài phạm vi của mô hình OSI.

Lớp vật lý cần được chuẩn hóa sao cho một hệ thống truyền thông có sự lựa chọn giữa một vài khả năng khác nhau. Trong các hệ thống bus trường, sự lựa chọn này không lớn quá, hầu hết dựa trên một vài chuẩn và kỹ thuật cơ bản.

Tiến trình thực hiện giao tiếp theo mô hình OSI được minh họa bằng một ví dụ trao đổi dữ liệu giữa một máy tính điều khiển và một thiết bị đo thông minh, như thế hiện trên Hình 2.17. Các mũi tên nét gạch chấm biểu thị quan hệ giao tiếp logic giữa các lớp tương đương thuộc hai trạm. Lớp vật lý thuộc trạm A được nối trực tiếp với lớp vật lý thuộc trạm B qua cáp truyền. Trong thực tế, các chức năng thuộc lớp vật lý và lớp liên kết dữ liệu được thực hiện hầu hết trên các mạch vi điện tử của phần giao diện mạng. Đối với máy tính điều khiển hoặc thiết bị đo thì phần giao diện mạng có thể tích hợp trong phần xử lý trung tâm, hoặc dưới dạng một module riêng.

Khi chương trình điều khiển ở trạm A cần cập nhật giá trị đo, nó sẽ sử dụng dịch vụ trao đổi dữ liệu ở lớp ứng dụng để gửi một yêu cầu tới trạm B. Trong thực tế, quá trình này có thể được thực hiện đơn giản bằng cách gọi một hàm trong thư viện giao tiếp của mạng được sử dụng. Quan hệ nối giữa hai trạm đã được thiết lập sẵn.

[FIGURE:p061_f1 | img:page_061.png]
**Hình 2.17:** Mô hình giao tiếp vật lý giữa trạm A và trạm B.

| Thành phần | Trạm A | Cáp truyền | Trạm B |
| :--- | :--- | :--- | :--- |
| **Lớp Ứng dụng** | Chương trình điều khiển | - | - |
| **Lớp Giao tiếp** | Thư viện giao tiếp mạng | - | - |
| **Lớp Vật lý** | Mạch vi điện tử (Giao diện mạng) | Cáp truyền | Mạch vi điện tử (Giao diện mạng) |
| **Lớp Liên kết** | - | - | - |
| **Môi trường** | - | Môi trường truyền thông | - |
