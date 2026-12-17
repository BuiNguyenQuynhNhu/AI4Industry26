<!-- PAGE 64 | SOURCE page_064.png | ENGINE qwen_vl -->
# Chương 2. Kiến trúc giao thức

## Mục 2.4. So sánh OSI với TCP/IP

### Tiểu mục 2.4.1. Bảng so sánh các lớp

| OSI | TCP/IP |
| :--- | :--- |
| Lớp ứng dụng | Lớp ứng dụng<br>TELNET, FTP<br>SNMP, SMTP<br>DNS |
| Lớp biểu diễn dữ liệu | |
| Lớp kiểm soát nối | |
| Lớp vận chuyển | Lớp vận chuyển<br>TCP, UDP |
| Lớp mạng | Lớp Internet<br>ICMP, IP, ARP, RARP |
| Lớp liên kết dữ liệu | Lớp truy nhập mạng |
| Lớp vật lý | Lớp vật lý |

**Hình 2.18:** So sánh TCP/IP với OSI

### Tiểu mục 2.4.2. Lớp vận chuyển

Cơ chế bảo đảm dữ liệu được vận chuyển một cách tin cậy hoàn toàn không phụ thuộc vào đặc tính của các ứng dụng sử dụng dữ liệu. Chính vì thế, cơ chế này được sắp xếp vào một lớp độc lập để tất cả các ứng dụng khác nhau có thể sử dụng chung, được gọi là lớp vận chuyển. Có thể nói, TCP là giao thức tiêu biểu nhất, phổ biến nhất phục vụ việc thực hiện chức năng nêu trên. TCP hỗ trợ việc trao đổi dữ liệu trên cơ sở dịch vụ có nối.

Bên cạnh TCP, giao thức UDP (User Data Protocol) cũng được sử dụng cho lớp vận chuyển. Khác với TCP, UDP cung cấp dịch vụ không có nối cho việc gửi dữ liệu mà không đảm bảo tuyệt đối đến đích, không đảm bảo trình tự đến đích của các gói dữ liệu. Tuy nhiên, UDP lại đơn giản và hiệu suất, chỉ đòi hỏi một cơ chế xử lý giao thức tối thiểu, vì vậy thường được dùng làm cơ sở thực hiện các giao thức cao cấp theo yêu cầu riêng của người sử dụng; một ví dụ tiêu biểu là giao thức SNMP.

### Tiểu mục 2.4.3. Lớp Internet

Tương tự như lớp mạng ở OSI, lớp Internet có chức năng chuyển giao dữ liệu giữa nhiều mạng được liên kết với nhau. Giao thức IP được sử dụng
