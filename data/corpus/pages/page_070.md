<!-- PAGE 70 | SOURCE page_070.png | ENGINE qwen_vl -->
# Chương 2.5 Tuyến nhập bus

## Mục 2.5.1 Các yếu tố đánh giá tính năng thời gian thực

### Tiểu mục 2.5.1.1 Độ tin cậy, tính năng thời gian thực và hiệu suất sử dụng đường truyền

Độ tin cậy, tính năng thời gian thực và hiệu suất sử dụng đường truyền là ba khía cạnh quan trọng nhất trong việc đánh giá chất lượng của một hệ thống bus. Tính năng thời gian thực ở đây là khả năng đáp ứng nhu cầu trao đổi thông tin một cách kịp thời và tin cậy. Còn hiệu suất sử dụng đường truyền là mức độ khai thác, sử dụng đường truyền.

Ba yếu tố liên quan tới việc đánh giá tính năng thời gian thực là **thời gian đáp ứng tối đa**, **chu kỳ bus** và **độ rung (jitter)**. Thời gian đáp ứng tối đa đối với một trạm là thời gian tối đa mà hệ thống truyền thông cần để đáp ứng nhu cầu trao đổi dữ liệu của trạm đó với một trạm bất kỳ khác.

Rõ ràng, thời gian đáp ứng tối đa không phải là một thông số cố định, mà là một hàm của độ dài dữ liệu cần trao đổi. Tuy vậy, trong một ứng dụng cụ thể ta thường biết trước độ dài dữ liệu tối đa cũng như độ dài dữ liệu tiêu biểu mà các trạm cần trao đổi. Do vậy, bên cạnh thời gian đáp ứng tối đa người ta cũng quan tâm tới **thời gian đáp ứng tiêu biểu**.

Do đặc trưng trong kỹ thuật tự động hóa, đa số các hệ thống bus được sử dụng ở lĩnh vực này làm việc theo chu kỳ. Chỉ một số các hoạt động truyền thông xảy ra bất thường (ví dụ thông tin cảnh báo, dữ liệu tham số,...), còn phần lớn các dữ liệu được trao đổi định kỳ theo chu kỳ tuần hoàn của bus. Chu kỳ bus là khoảng thời gian tối thiểu mà sau đó các hoạt động truyền thông chính lập lại như cũ. Trong điều khiển tự động, chu kỳ bus ảnh hưởng tới sự chính xác của chu kỳ lấy mẫu tín hiệu. Lưu ý sự khác nhau giữa chu kỳ bus và nhịp bus (xem phần 2.1).

Có thể dễ thấy, thời gian đáp ứng và chu kỳ bus có liên quan với nhau, nhưng không ở mức độ rường bức. Chu kỳ bus lớn thường sẽ làm tăng thời gian đáp ứng. Tuy nhiên, thời gian đáp ứng tối đa có thể nhỏ hơn lớn hơn một chu kỳ bus, phụ thuộc vào phương pháp truy nhập bus.

Trong một số hệ bus, ví dụ Foundation Fieldbus H1, khái niệm chu kỳ bus không có ý nghĩa bởi các hoạt động giao tiếp tuần hoàn theo chu kỳ được phân tán và thực hiện theo một lịch trình thời gian (schedule). Khi đó, độ rung là một thông số quan trọng để đánh giá tính năng thời gian thực. Độ rung được hiểu khoảng thời gian sai lệch giữa thời điểm thực tế một trạm gửi được dữ liệu so với thời điểm đã lập lịch, cũng như giữa thời điểm thực tế một trạm nhận được dữ liệu so với thời điểm mong muốn trong lịch trình.

Hiệu suất sử dụng đường truyền được tính bằng phần trăm thời gian đường truyền được sử dụng thực sự hiệu quả vào việc truyền tải dữ liệu. Đại lượng này phụ thuộc vào mật độ lưu thông và vào phương pháp truy nhập bus.

| Yếu tố đánh giá | Mô tả | Đơn vị |
| :--- | :--- | :--- |
| Thời gian đáp ứng tối đa | Thời gian tối đa để hệ thống đáp ứng yêu cầu trao đổi dữ liệu của một trạm với bất kỳ trạm nào khác. | ms |
| Chu kỳ bus | Khoảng thời gian tối thiểu để các hoạt động truyền thông lặp lại như cũ. | ms |
| Độ rung (Jitter) | Sai lệch thời gian giữa thời điểm thực tế và thời điểm dự kiến trong lịch trình. | µs |
| Hiệu suất sử dụng đường truyền | Tỷ lệ thời gian đường truyền được sử dụng thực sự để truyền tải dữ liệu. | % |

### Tiểu mục 2.5.1.2 Thời gian đáp ứng tối đa

Thời gian đáp ứng tối đa ($T_{max}$) là thời gian tối đa mà hệ thống truyền thông cần để hoàn tất việc trao đổi dữ liệu từ một trạm đến một trạm khác. Nó bao gồm thời gian xử lý tại trạm phát, thời gian truyền dẫn trên mạng và thời gian xử lý tại trạm nhận.

Công thức tính thời gian đáp ứng tối đa được biểu diễn như sau:

$$T_{max} = T_{proc\_tx} + T_{prop} + T_{proc\_rx}$$

Trong đó:
*   $T_{proc\_tx}$: Thời gian xử lý tại trạm phát (bao gồm thời gian tạo gói dữ liệu, kiểm tra lỗi CRC, v.v.).
*   $T_{prop}$: Thời gian lan truyền (propagation delay) trên đường truyền vật lý.
*   $T_{proc\_rx}$: Thời gian xử lý tại trạm nhận (bao gồm thời gian giải mã, kiểm tra lỗi, v.v.).

Để đảm bảo tính năng thời gian thực, thời gian đáp ứng tối đa phải nhỏ hơn hoặc bằng giới hạn cho phép của ứng dụng ($T_{limit}$):

$$T_{max} \leq T_{limit}$$

Nếu $T_{max} > T_{limit}$, hệ thống không đạt được yêu cầu về tính năng thời gian thực.

### Tiểu mục 2.5.1.3 Chu kỳ bus

Chu kỳ bus (Bus Cycle Time) là khoảng thời gian cố định mà trong đó toàn bộ các trạm trên mạng đều có cơ hội để gửi và nhận dữ liệu ít nhất một lần. Chu kỳ bus đóng vai trò then chốt trong việc tổ chức luồng thông tin trên mạng.

Các hoạt động trong một chu kỳ bus thường bao gồm:
1.  **Truy nhập bus:** Các trạm đăng ký bản thân và xin quyền sử dụng đường truyền.
2.  **Gửi dữ liệu:** Các trạm gửi dữ liệu theo thứ tự ưu tiên hoặc theo danh sách được định sẵn.
3.  **Nhận dữ liệu:** Các trạm nhận dữ liệu từ các trạm khác.
4.  **Xử lý và cập nhật trạng thái:** Các trạm cập nhật trạng thái của mình và chuẩn bị cho chu kỳ bus tiếp theo.

Mỗi trạm trên mạng sẽ có một thời gian chờ đợi (waiting time) trong chu kỳ bus. Thời gian chờ đợi này phụ thuộc vào số lượng trạm trên mạng và mức độ ưu tiên của từng trạm.

Biểu đồ thời gian của một chu kỳ bus điển hình được minh họa như sau:

```text
+------------------+
|   Chu kỳ Bus    |
|   (T_cycle)     |
+------------------+
|                 |
| [Truy Nhập]     | <--- Thời gian T_access
| [Gửi Dữ Liệu]   | <--- Thời gian T_tx
| [Nhận Dữ Liệu] | <--- Thời gian T_rx
| [Cập Nhật]     | <--- Thời gian T_update
|                 |
+------------------+
```

Trong đó:
*   $T_{cycle} = T_{access} + T_{tx} + T_{rx} + T_{update}$
*   $T_{access}$: Thời gian truy nhập
