<!-- PAGE 132 | SOURCE page_132.png | ENGINE qwen_vl -->
## 3.2 Giao diện mạng

PLC
PS CPU DI DO AI AO

Công DP
Profibus-DP

Hình 3.14: Sử dụng CPU tích hợp giao diện PROFIBUS-DP

Dương nhiên, ta có thể kết hợp với giải pháp sử dụng một module giao
diện riêng biệt để xây dựng một hệ thống mạng phân cấp, như ví dụ trên
Hình 3.15 minh họa với các sản phẩm của Allen-Bradley.

ControlLogix 1
slot 0: CPU Logix5550
slot 1: Ethernet module 1756-ENET
slot 2: ControlNet module 1756-CNB
slot 3: DH+ module 1756-DHRIO

ControlLogix 2
slot 0: CPU Logix5550
slot 1: DH+ module 1756-DHRIO
slot 2: ControlNet module 1756-CNB
slot 3: ControlNet module 1756-CNB

PLC-5 processor với
Ethernet module

PLC-5 processor
tích hợp giao diện
ControlNet

PLC-5 processor
tích hợp giao diện
DH+

Ethernet

DH+

ControlNet

ControlNet

DH+

Hình 3.15: Ví dụ cấu hình mạng PLC hỗn hợp

Cần nói thêm rằng, các CPU có khả năng xử lý truyền thông thường
không cung cấp toàn bộ các dịch vụ của mạng, mà chỉ thực hiện một số
chức năng cơ bản như đặt chế độ làm việc, trao đổi dữ liệu thuận túy và
chẩn đoán lỗi. Tuy nhiên, các hoạt động giao tiếp trực tiếp giữa CPU và các
trạm khác trong mạng đòi hỏi các nhà thiết kế PLC phải tổ chức cách thực
hiện vòng quét như thế nào cho thích hợp với phương thức giao tiếp, nếu
