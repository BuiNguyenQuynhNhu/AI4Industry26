<!-- PAGE 146 | SOURCE page_146.png | ENGINE qwen_vl -->
## 3.4 Thiết bị liên kết mạng

nhau, đặc biệt là giữa các hệ thống bus trường<sup>6</sup>. Trong khi việc chuẩn hóa các hệ thống bus còn mang nhiều vấn đề thì người sử dụng thường mong đợi sự tương thích giữa chúng ở một mức độ nào đó. Tuy nhiên, trước khi trả lời câu hỏi này ta cần phải làm rõ hai vấn đề sau:

* Sự liên kết hay chuyển đổi giữa hai hệ thống mạng nói chung và ở cấp trường nói riêng nhằm mục đích cụ thể gì?
* Hai hệ thống mạng có cùng thực hiện một số dịch vụ tương đương hay không?

Nếu như mục đích của việc liên kết chỉ là khả năng truy nhập dữ liệu xuyên suốt mạng, thì không nhất thiết phải dùng những bộ chuyển đổi "trực tuyến" (on-wire). Một giải pháp đơn giản, thông dụng hơn nhiều là sử dụng một thiết bị trung gian có vai trò tương tự như một gateway, ví dụ một PLC hay một PC, như trong các cấu hình hệ thống phân cấp thường gặp trong thực tế.

### 3.5 Các linh kiện mạng khác

#### Bộ nối (connector)

Bộ nối là linh kiện liên kết giữa cáp truyền với phần cứng giao diện mạng của một thiết bị tham gia. Các phích cắm Sub-D (RS-485, RS-232), các bộ nối chữ T (Ethernet), các bộ nối cáp quang (*optical link module*, OLM) là một vài ví dụ tiêu biểu. Đối với cấu trúc mạng đường thẳng kiểu *daisy-chain*, người ta có thể kết hợp chức năng trở đầu cuối trên bộ nối. Trên Hình 3.27 là hình ảnh một phích cắm PROFIBUS, trên đó có công tác chuyển chế độ trở đầu cuối (ON = chặn, OFF = không chặn).

Hình 3.27: Một bộ nối PROFIBUS (Sub-D)

---
<sup>6</sup> Phải nói một cách chính xác hơn là khả năng liên kết giữa các thiết bị hỗ trợ hai hệ thống mạng khác nhau.
