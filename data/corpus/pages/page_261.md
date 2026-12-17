<!-- PAGE 261 | SOURCE page_261.png | ENGINE qwen_vl -->
# Chương 5: Một số vấn đề trong tích hợp hệ thống

sản có cũng như giá dịch vụ thiết kế, lắp đặt và bảo trì đóng vai trò rất quan trọng trong đầu tư tổng thể và lâu dài.

Trong hoàn cảnh Việt nam, việc mua sắm các thiết bị, công cụ phần mềm cũng như các dịch vụ hỗ trợ có nhiều hạn chế, vì vậy yếu tố hiện trạng thị trường, kiến thức và kinh nghiệm sản có ảnh hưởng lớn tới một quyết định. Tuy nhiên, ta cũng cần thận trọng với thói quen và sự ảnh hưởng của nhân mác, cũng như không nên cố giữ những mặc cảm, định kiến về một hệ thống nào. Cùng như bất cứ lĩnh vực nào trong điện tử, tin học, các công nghệ bus trường có những đổi mới, tiến bộ không ngừng. Xu hướng thâm nhập của Ethernet vào cấp điều khiển và cấp chấp hành là một ví dụ tiêu biểu.

## 5.3 Một số chuẩn phần mềm tích hợp hệ thống

### 5.3.1 Chuẩn IEC 61131-5

#### Mô hình giao tiếp mạng

Đối tượng của chuẩn IEC 61131-5 là các dịch vụ do các thiết bị điều khiển khả trình (PLC) thực hiện, hoặc các dịch vụ các PLC có thể yêu cầu từ các thiết bị khác, thể hiện qua các hàm/khối chức năng sử dụng khi lập trình với IEC 61131-5. Phạm vi của chuẩn này vì vậy bó hẹp ở việc giao tiếp giữa các PLC hoặc giữa PLC và một thiết bị khác.

**Dịch vụ giao tiếp**

Thông tin trạng thái và chỉ thị sự có của các thành phần:

*   Thiết bị điều khiển khả trình (tổng thể)
*   Vào/ra
*   Bộ xử lý trung tâm
*   Cung cấp nguồn
*   Bộ nhớ
*   Hệ thống truyền thông

Lưu ý rằng, status cung cấp thông tin về trạng thái của thiết bị điều khiển và các thành phần phản cứng, phần rắn của nó, không quan tâm tới
