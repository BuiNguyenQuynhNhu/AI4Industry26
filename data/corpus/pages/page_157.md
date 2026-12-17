<!-- PAGE 157 | SOURCE page_157.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

Ngoài các dịch vụ trao đổi dữ liệu, lớp 2 của PROFIBUS còn cung cấp các dịch vụ quản trị mạng. Các dịch vụ này phục vụ việc đặt cấu hình, tham số hóa, đặt chế độ làm việc, đọc các thông số và trạng thái làm việc của các trạm cũng như đưa ra các thông báo sự kiện.

## 4.1.5 Cấu trúc bức điện

Một bức điện (telegram) trong giao thức thuộc lớp 2 của PROFIBUS được gọi là khung (frame). Ba loại khung có khoảng cách Hamming là 4 và một loại khung đặc biệt đánh dấu một token được qui định như sau:

*   Khung với chiều dài thông tin cố định, không mang dữ liệu:
    [SD1 DA SA FC FCS ED]
*   Khung với chiều dài thông tin cố định, mang 8 byte dữ liệu:
    [SD3 DA SA FC DU FCS ED]
*   Khung với chiều dài thông tin khác nhau, với 1-246 byte dữ liệu:
    [SD2 LE LEr SD2 DA SA FC DU FCS ED]
*   Token:
    [SD4 DA SA]

Các ô DA, SA, FC và DU (nếu có) được coi là phần mang thông tin. Trừ ô DU, mỗi ô còn lại trong một bức điện đều có chiều dài 8 bit (tức một ký tự) với các ý nghĩa cụ thể như sau:

**Bảng 4.2:** Ngữ nghĩa khung bức điện FDL

| Ký hiệu | Tên đầy đủ | Ý nghĩa |
| :--- | :--- | :--- |
| SD1...<br>SD4 | Start Delimiter | Byte khởi đầu, phân biệt giữa các loại khung<br>SD1 = 10H, SD2=68H, SD3 = A2H, SD4=DCH |
| LE | Length | Chiều dài thông tin (4-249 byte) |
| LEr | Length repeated | Chiều dài thông tin nhắc lại vì lý do an toàn |
| DA | Destination Address | Địa chỉ đích (trạm nhận), từ 0-127 |
| SA | Source Address | Địa chỉ nguồn (trạm gửi), từ 0-126 |
| DU | Data Unit | Khối dữ liệu sử dụng |
| FC | Frame Control | Byte điều khiển khung |
| FCS | Frame Check Sequence | Byte kiểm soát lỗi, HD = 4 |
| ED | End Delimiter | Byte kết thúc, ED = 16H |
