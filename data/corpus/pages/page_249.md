<!-- PAGE 249 | SOURCE page_249.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì trong hình ảnh bạn cung cấp là **trang 234** của tài liệu, chứ không phải trang 249 như bạn đã yêu cầu.

Nội dung trong ảnh hiện tại thuộc về **Chương 4: Các hệ thống bus tiêu biểu**, cụ thể là phần **4.8.9 High Speed Ethernet**.

Dưới đây là bản chuyển đổi sang Markdown cho nội dung thực tế có trong hình ảnh bạn gửi:

```markdown
# Chương 4: Các hệ thống bus tiêu biểu

Loại 100BASE-FX cũng cho phép truyền hai chiều toàn phần, sử dụng hai sợi quang đa chế độ cho hai chiều. Đối với các ứng dụng đòi hỏi khoảng cách truyền lớn hoặc khả năng kháng nhiễu cao thì đây là giải pháp thích hợp.

## 4.8.9 High Speed Ethernet

High Speed Ethernet (HSE) là một công nghệ bus do Fieldbus Foundation (FF) phát triển trên cơ sở Fast Ethernet và cũng là một trong tám hệ bus được chuẩn hóa trong IEC 61158 vào cuối năm 1999. Với tốc độ truyền 100 Mbit/s, HSE được thiết kế cho việc nối mạng trên cấp điều khiển và điều khiển giám sát, bổ sung cho mạng H1 cấp thấp (xem 4.7). HSE sử dụng địa chỉ 48-bit và 64-byte khung MAC tối thiểu như Ethernet chuẩn, trong khi có thể đồng thời truyền các thông báo dịch vụ H1 cũng như các thông báo riêng của HSE. Bên cạnh đó, HSE hỗ trợ rất tốt việc dự phòng, đồng bộ thời gian cũng liên kết nhiều giao thức.

### Kiến trúc giao thức

Hình 4.46 mô tả kiến trúc giao thức HSE. Phía dưới, HSE sử dụng hoàn toàn lớp vật lý và lớp MAC theo IEEE 802.3. Cũng như nhiều hệ thống dựa trên Ethernet khác, lớp mạng sử dụng giao thức IP (Internet Protocol) và lớp vận chuyển sử dụng TCP (Transmission Control Protocol) hoặc UDP (User Datagram Protocol). Đặc biệt, HSE đã bổ sung mười một đặc tả, trong đó hầu hết thuộc lớp ứng dụng như qui định về các khối chức năng ứng dụng, các dịch vụ quản trị mạng, quản lý hệ thống, cơ chế dự phòng, truy nhập thiết bị trường...

### Cấp phát địa chỉ động

High Speed Ethernet sử dụng các giao thức chuẩn DHCP (Dynamic Host Control Protocol) và IP (Internet Protocol) cũng như chức năng quản lý hệ thống để cấp phát động địa chỉ cho các trạm. Sau khi nhận được yêu cầu cấp địa chỉ từ một thiết bị, DHCP Server sẽ tìm một địa chỉ IP còn trống và cấp phát cho thiết bị đã yêu cầu. Tiếp theo, thiết bị thông báo cho phần quản lý hệ thống (System Manager) và được cấp phát một nhãn thiết bị vật lý (Physical Device Tag). Một khi địa chỉ và mối liên kết được thiết lập, phần quản lý hệ thống có thể nạp cấu hình xuống thiết bị.
```
