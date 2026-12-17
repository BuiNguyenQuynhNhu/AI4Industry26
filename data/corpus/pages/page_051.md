<!-- PAGE 51 | SOURCE page_051.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Giao thức cao cấp gần với người sử dụng, thường được thực hiện bằng phần mềm. Một số ví dụ về giao thức cao cấp là FTP (File Transfer Protocol) dùng trong trao đổi file từ xa, HTTP (Hypertext Transfer Protocol) dùng để trao đổi các trang HTML trong các ứng dụng Web, MMS (Manufacturing Message Specification) dùng trong tự động hóa công nghiệp.

Giao thức cấp thấp gần với phần cứng, thường được thực hiện trực tiếp bởi các mạch điện tử. Một số ví dụ giao thức cấp thấp quen thuộc là TCP/IP (Transmission Control Protocol/Internet Protocol) được dùng phổ biến trong Internet, HART (Highway Adressable Remote Transducer) dùng trong điều khiển quá trình, HDLC (High Level Data-link Control) làm cơ sở cho nhiều giao thức khác và UART dùng trong đa số các giao diện điện lý của các hệ thống bus trường. Hai giao thức nói sau - HDLC và UART - có vai trò quan trọng trong truyền thông công nghiệp và vì vậy được giới thiệu sơ lược dưới đây.

## Giao thức HDLC

HDLC cho phép chế độ truyền bit nối tiếp đồng bộ hoặc không đồng bộ. Một bức điện, hay còn gọi là *khung* (frame) có cấu trúc như sau:

| 01111110 | 8/16 bit | 8 bit | n bit | 16/32 bit | 01111110 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Cờ** | **Địa chỉ** | **Điều khiển** | **Dữ liệu** | **FCS** | **Cờ** |

Mỗi khung được khởi đầu và kết thúc bằng một cờ hiệu (*flag*) với dãy bit `01111110`. Dãy bit này được đảm bảo không bao giờ xuất hiện trong các phần thông tin khác qua phương pháp nhồi bit (*bit stuffing*), tức cứ sau một dãy 5 bit có giá trị 1 (`11111`) thì một bit 0 lại được bổ sung vào (chỉ tiết xem phần *Bảo toàn dữ liệu*). Ở địa chỉ tiếp theo chứa địa chỉ bên gửi và bên nhận. Tùy theo cách gán địa chỉ 4 hoặc 8 bit (tương ứng với 32 hoặc 256 địa chỉ khác nhau), ở này có chiều dài là 8 hoặc 16 bit.

Trong HDLC có ba loại bức điện, được phân biệt qua ô thông tin điều khiển (8 bit), đó là:

*   **Information Frames**: Khung thông tin (I-Format)
*   **Supervisory Frames**: Khung giám sát vận chuyển dữ liệu (S-Format)
*   **Unnumbered Frames**: Khung bổ trợ kiểm soát các mối liên kết giữa các trạm (U-Format).
