<!-- PAGE 134 | SOURCE page_134.png | ENGINE qwen_vl -->
## 3.2 Giao diện mạng

### CP 5412 (A2)

<!-- Image (379, 106, 506, 329) -->

**Hình 3.16:** Card giao diện PROFIBUS CP5412 (Siemens)

Sử dụng card giao diện, một máy tính cá nhân (công nghiệp) đặt tại trung tâm có thể đồng thời thực hiện nhiệm vụ điều khiển cơ sở thay cho một PLC và đảm nhiệm chức năng hiển thị quá trình, điều khiển giám sát từ xa qua hệ thống bus trường. Thế mạnh của giải pháp "PC-based control" này chính là giá thành thấp và tính mở của hệ thống. Một vấn đề có hữu của máy tính cá nhân là độ tin cậy thấp trong môi trường công nghiệp một phần được khắc phục bởi vị trí đặt xa quá trình kỹ thuật. Hơn thế nữa, có thể thiết kế một cấu hình dự phòng nâng cao độ tin cậy của giải pháp.

#### Bộ thích ứng mạng qua cổng nối tiếp/song song

Trong các cấu hình ứng dụng đơn giản, có thể dùng các bộ thích ứng mạng (*adapter*) nối qua các cổng của máy tính như:

*   Các cổng nối tiếp theo chuẩn RS-232 (COM1, COM2)
*   Cổng nối tiếp theo chuẩn USB (*Universal Serial Bus*)
*   Các cổng song song (LPT1, LPT2)

Như được minh họa trên **Hình 3.17**, một bộ thích ứng mạng có vai trò như một trạm trong mạng, thực hiện chuyển đổi tín hiệu từ một cổng nối tiếp hoặc song song của máy tính sang tín hiệu theo chuẩn của mạng, đồng thời đảm nhiệm việc xử lý giao thức truyền thông.
