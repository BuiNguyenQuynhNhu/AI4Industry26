<!-- PAGE 42 | SOURCE page_042.png | ENGINE qwen_vl -->
# Chương 2 Cấu trúc mạng

## 2.3 Cấu trúc mạng

### Liên kết nhiều điểm (multipoint)

Trong một môi liên kết có nhiều đối tác tham gia và có thể trao đổi thông tin qua lại tự do theo bất kỳ hướng nào. Bất kỳ một đối tác nào cũng có quyền phát và bắt cứ trạm nào cũng nghe được. Cũng như kiểu liên kết điểm-nhiều điểm, có thể sử dụng một cặp dẫn duy nhất để nối mạng giữa các đối tác.

Một hệ thống truyền thông không nhất thiết phải hỗ trợ tất cả các kiểu liên kết như trên. Đường nhiên, khả năng liên kết điểm-nhiều điểm bao hàm khả năng liên kết điểm-diểm cũng như liên kết nhiều điểm bao hàm hai khả năng còn lại. Khả năng liên kết nhiều điểm là đặc trưng của mạng truyền thông công nghiệp.

#### Topology

Topology là cấu trúc liên kết của một mạng, hay nói cách khác chính là tổng hợp của các liên kết. Topology có thể hiểu là cách sắp xếp, tổ chức về mặt vật lý của mạng, nhưng cũng có thể là cách sắp xếp logic của các nút mạng, cách định nghĩa về tổ chức logic các mối liên kết giữa các nút mạng. Tuy hai khái niệm topology và cấu trúc mạng không hoàn toàn giống nhau, trong thực tế chúng được dùng với nghĩa tương đương. Cùng một phần vì vấn đề ngôn ngữ, thuật ngữ sau sẽ được dùng trong phạm vi cuốn sách này.

Có thể phân biệt các dạng cấu trúc cơ bản là bus, mạch vòng (tích cực) và hình sao. Một số cấu trúc phức tạp hơn, ví dụ cấu trúc cây, đều có thể xây dựng trên cơ sở phối hợp ba cấu trúc cơ bản này.

### 2.3.1 Cấu trúc bus

Trong cấu trúc đơn giản này, tất cả các thành viên của mạng đều được nối trực tiếp với một đường dẫn chung. Đặc điểm cơ bản của cấu trúc bus là việc sử dụng chung một đường dẫn duy nhất cho tất cả các trạm, vì thế tiết kiệm được cáp dẫn và công lắp đặt.

Có thể phân biệt ba kiểu cấu hình trong cấu trúc bus: daisy-chain và trunk-line/drop-line và mạch vòng không tích cực (Hình 2.8). Hai cấu hình đầu cũng được xếp vào kiểu cấu trúc đường thẳng, bởi hai đầu đường truyền không khép kín.

Với daisy-chain, mỗi trạm được nối mạng trực tiếp tại giao lộ của hai đoạn dây dẫn, không qua một đoạn dây nối phụ nào. Ngược lại, trong cấu hình trunk-line/drop-line, mỗi trạm được nối qua một đường nhánh (drop-

[FIGURE:p28_f1 | img:page_27.png]

**Hình 2.8:** Các kiểu cấu trúc bus.

a) Daisy-chain  
b) Trunk-line/Drop-line  
c) Mạch vòng không tích cực  

*Đường truyền:* Dây dẫn chung kết nối các trạm.  
*Trạm:* Thiết bị tham gia mạng.  
*Mối liên kết:* Điểm nối giữa các thành phần.  
*Thứ tự:* Từ trái sang phải, từ trên xuống dưới.
