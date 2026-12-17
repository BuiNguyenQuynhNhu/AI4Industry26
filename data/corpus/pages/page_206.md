<!-- PAGE 206 | SOURCE page_206.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì hình ảnh bạn cung cấp là **trang 191** của tài liệu, chứ không phải **trang 206**.

Dựa vào quy tắc "KHÔNG tự bịa nội dung không có trên ảnh", tôi chỉ có thể xử lý nội dung hiển thị trong hình ảnh hiện tại (trang 191) để đảm bảo độ chính xác tuyệt đối.

Dưới đây là kết quả số hóa nội dung từ hình ảnh bạn đã gửi:

```markdown
# 4.4 Modbus

độ truyền có thể lên tới 1 Mbit/s. Kỹ thuật điều khiển truy nhập môi trường ở đây là Token-Passing.

## Khung Modbus trên mạng Modbus Plus

Khác với mạng Modbus chuẩn, các thông báo Modbus được gửi trên mạng Modbus Plus được đóng thành các khung LLC (Logical Link Control). Mỗi khung LLC lại được lớp MAC (Medium Access Control) bổ sung các thông tin như địa chỉ trạm gửi và trạm nhận cũng như số lượng byte được truyền. Trước khi mã hóa bit, một khung MAC lại được đóng gói thành một bức điện HDLC (High-level Data Link Control). Quá trình xử lý giao thức và cấu trúc các khung liên quan được minh họa trên Hình 4.19.

[FIGURE:p191_f1 | img:page_191.png]
*Hình 4.19: Khung thông báo Modbus trên Modbus Plus*

Các ô trên Hình 4.19 có ý nghĩa cụ thể như sau:

*   **Output Path (1 Byte):** Đường dẫn đầu ra, chỉ thị một kênh logic của trạm chủ, có vai trò trong việc dồn kênh/phân kênh.
*   **Router Counter (1 Byte):** Số đếm các router mà khung thông báo đã đi qua.
*   **Transaction Sequence Number (1 Byte):** Mã số phiên giao dịch (một phiên giao dịch có thể bao gồm nhiều bức điện).
*   **Routing Path (5 Byte):** Mã số đường dẫn, chứa thông tin chọn đường đi tối ưu trong một hệ thống liên mạng.
```
