<!-- PAGE 250 | SOURCE page_250.png | ENGINE qwen_vl -->
# 4.8 Ethernet

## Kiến trúc giao thức HSE

![Hình 4.46: Kiến trúc giao thức HSE](img/page_250.png)

**NMA:** Network Management Agent (Diễn viên quản trị mạng)

**VFD:** Virtual Field Device (Thiết bị trường ảo)

**OD:** Object Directory (Thu mục đối tượng)

**SMIB:** System Management Information Base (Cơ sở thông tin quản lý hệ thống)

**NMIB:** Network Management Information Base (Cơ sở thông tin quản trị mạng)

**SMK:** System Management Kernel (Nhân quản trị hệ thống)

**LRE:** LAN Redundancy Entity

**DHCP:** Dynamic Host Control Protocol (Giao thức điều khiển cấp phát địa chỉ động)

**SNTP:** Simple Network Time Protocol (Giao thức thời gian mạng đơn giản)

**SNMP:** Simple Network Management Protocol (Giao thức quản trị mạng đơn giản)

**FBFA:** Function Block Application (Ứng dụng khối chức năng)

### Cấu trúc dự phòng

Về cơ bản, giải pháp dự phòng HSE dựa vào các cấu trúc và thành phần Ethernet thông dụng. Cả hai dạng dự phòng - dự phòng mạng và dự phòng thiết bị - đều được hỗ trợ. Một ví dụ cấu hình dự phòng tiêu biểu được minh họa trên Hình 4.47.

### Khối chức năng linh hoạt

Khối chức năng (Function Block, FB) là một khái niệm trọng tâm trong Foundation Fieldbus H1 và HSE. Mở rộng mô hình khối chức năng cho các ứng dụng sản xuất gián đoạn, các khối chức năng linh hoạt (Flexible Function Block, FFB) được coi như phần mềm bao bọc, đại diện cho các thuật toán ứng dụng đặc biệt hoặc các cổng vào/ra tương tự cũng như số. Các ngôn ngữ chuẩn được định nghĩa trong IEC 61131-3 có thể sử dụng để tạo các khối chức năng linh hoạt, tương tự như với các khối chức năng thông thường. Cũng thông qua các khối chức năng linh hoạt này, việc liên kết với H1 cũng như với các hệ thống sử dụng giao thức khác được thực hiện một cách thống nhất.
