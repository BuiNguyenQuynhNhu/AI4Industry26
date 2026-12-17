<!-- PAGE 203 | SOURCE page_203.png | ENGINE qwen_vl -->
```markdown
# Chương 4: Các hệ thống bus tiêu biểu

Một thiết bị chủ sử dụng ô địa chỉ để chỉ định thiết bị tớ nhận thông báo yêu cầu. Sau khi thực hiện yêu cầu, thiết bị tớ đưa địa chỉ của mình vào khung thông báo đáp ứng, nhờ vậy thiết bị chủ có thể xác định thiết bị tớ nào đã trả lời. Trong một mạng Modbus chuẩn chỉ có một trạm chủ duy nhất, vì thế ô địa chỉ không cần thiết phải chứa cả địa chỉ trạm gửi và trạm nhận.

## Mã hàm

Giống như địa chỉ, phần mã hàm trong một khung thông bao gồm hai ký tự (ASCII) hoặc tám bit (RTU). Các giá trị hợp lệ nằm trong khoảng từ 1-255, trong đó các mã hàm trong thông báo yêu cầu chỉ được phép từ 1-127. Tuy nhiên, hầu hết các thiết bị chỉ hỗ trợ một phần nhỏ số hàm trên và một số mã hàm được dự trữ cho sau này. Một số hàm tiêu biểu được liệt kê trong bảng 4.8.

Khi một thông báo gửi từ thiết bị chủ tới một thiết bị tớ, mã hàm chỉ định hành động mà thiết bị tớ cần thực hiện. Khi thiết bị tớ trả lời, nó cũng dùng chính mã hàm đó trong thông báo đáp ứng bình thường. Trong trường hợp xảy ra lỗi, mã hàm trả lại sẽ là mã hàm trong yêu cầu với bit cao nhất được đặt bằng 1 và phần dữ liệu sẽ chứa thông tin chi tiết về lỗi đã xảy ra.

### Dữ liệu

Trong một thông báo yêu cầu, nội dung phần dữ liệu nói lên chi tiết hành động mà bên nhận cần thực hiện.Ví dụ trong một yêu cầu đọc các thanh ghi thì phần dữ liệu chứa thông tin về địa chỉ thanh ghi đầu tiên, số lượng các thanh ghi cần đọc và chiều dài thực tế của chính phần dữ liệu.

Trong trường hợp bình thường, phần dữ liệu trong thông báo đáp ứng sẽ chứa kết quả của hành động đã thực hiện, ví dụ nội dung các thanh ghi đã đọc. Nếu xảy ra lỗi, phần dữ liệu chứa mã ngoại lệ, nhờ đó mà thiết bị chủ xác định hành động tiếp theo cần thực hiện. Lưu ý rằng, một số hàm không đòi hỏi tham số, vì vậy phần dữ liệu có thể trống.

| Bảng 4.8: Một số mã hàm tiêu biểu |
| :--- |
| **Mã hàm** | **Tên gọi** | **Mô tả** |
| 0x01 | Read Coils | Đọc cuộn |
| 0x02 | Read Discrete Inputs | Đọc đầu vào rời rạc |
| 0x03 | Read Holding Registers | Đọc bộ nhớ giữ |
| 0x04 | Read Input Registers | Đọc bộ nhớ đầu vào |
| 0x05 | Write Single Coil | Viết một cuộn đơn |
| 0x06 | Write Single Register | Viết một bộ nhớ giữ đơn |
| 0x0F | Mask Write Coil | Tắt/Mở cuộn |
| 0x10 | Mask Write Register | Tắt/Mở bộ nhớ giữ |
| 0x11 | Mask Write Multiple Coils | Tắt/Mở nhiều cuộn |
| 0x14 | Mask Write Multiple Registers | Tắt/Mở nhiều bộ nhớ giữ |
| 0x15 | Read Filing Status | Đọc trạng thái lưu trữ |
| 0x16 | Diagnostics | Chẩn đoán |
| 0x17 | Report Slave ID | Báo cáo ID thiết bị tớ |
| 0xFF | Communication Error | Lỗi giao tiếp |

| Bảng 4.9: Các loại lỗi phổ biến |
| :--- |
| **Mã lỗi** | **Tên gọi** | **Mô tả** |
| 0x01 | Illegal Data Address | Địa chỉ dữ liệu không hợp lệ |
| 0x02 | Illegal Data Value | Giá trị dữ liệu không hợp lệ |
| 0x03 | Server Device Failure | Thiết bị tớ lỗi |
| 0x04 | Acknowledge | Xác nhận |
| 0x05 | Slaved Device Failure | Thiết bị tớ lỗi |
| 0x06 | Memory Parity Error | Sai số chẵn lẻ bộ nhớ |
| 0x07 | Gateway Target Node Failure | Thiết bị đích cổng lỗi |
| 0x08 | Gateway Path Failure | Đường dẫn cổng lỗi |
| 0x09 | Gateway Target Node Not Ready | Thiết bị đích cổng chưa sẵn sàng |
| 0x0A | Gateway Target Node Busy | Thiết bị đích cổng bận |
| 0x0B | Gateway Target Node Failed | Thiết bị đích cổng lỗi |
| 0x0C | Gateway Path
