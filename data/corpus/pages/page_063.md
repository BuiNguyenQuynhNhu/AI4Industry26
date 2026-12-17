<!-- PAGE 63 | SOURCE page_063.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Ứng. Trước khi chuyển lên lớp trên tiếp theo, phần thông tin này được tách ra. đương nhiên, các quá trình này đòi hỏi hai lớp đối tác của hai bên phải hiểu được thông tin đó có cấu trúc và ý nghĩa như thế nào, tức là phải sử dụng cùng một giao thức. Cuối cùng, chương trình thu thập dữ liệu bên thiết bị do nhận được yêu cầu và chuyển giá trị do cập nhật trở lại trạm A cũng theo đúng trình tự như trên.

## 2.4.5 Kiến trúc giao thức TCP/IP

TCP/IP (Transmission Control Protocol/Internet Protocol) là kết quả nghiên cứu và phát triển giao thức trong mạng chuyển mạch gói thử nghiệm mang tên Arpanet do ARPA (Advanced Research Projects Agency) thuộc Bộ quốc phòng Hoa kỳ tài trợ. Khái niệm TCP/IP dùng để chỉ cả một tập giao thức và dịch vụ truyền thông được công nhận thành chuẩn cho Internet. Cho đến nay, TCP/IP đã xâm nhập tới rất nhiều phạm vi ứng dụng khác nhau; trong đó có các mạng máy tính cục bộ và mạng truyền thông công nghiệp.

Kiến trúc giao thức TCP/IP và đối chiếu với mô hình OSI được minh họa trên Hình 2.18. Khác với OSI, thực ra không có một mô hình giao thức nào được công bố chính thức cho TCP/IP. Tuy nhiên, dựa theo các chuẩn giao thức đã được phát triển, ta có thể sắp xếp các chức năng truyền thông cho TCP/IP thành năm lớp độc lập là lớp ứng dụng, lớp vận chuyển, lớp Internet, lớp truy nhập mạng và lớp vật lý.

Nếu tách riêng TCP và IP thì đó là những chuẩn riêng về giao thức truyền thông, tương đương với lớp vận chuyển và lớp mạng trong mô hình OSI. Nhưng người ta cũng dùng TCP/IP để chỉ một mô hình truyền thông, ra đời trước khi có chuẩn OSI.

### Lớp ứng dụng

Lớp ứng dụng thực hiện các chức năng hỗ trợ cần thiết cho nhiều ứng dụng khác nhau. Với mỗi loại ứng dụng cần một module riêng biệt, ví dụ FTP (File Transfer Protocol) cho chuyển giao file, TELNET cho làm việc với trạm chủ từ xa, SMTP (Simple Mail Transfer Protocol) cho chuyển thư điện tử, SNMP (Simple Network Management Protocol) cho quản trị mạng và DNS (Domain Name Service) phục vụ quản lý và tra cứu danh sách tên và địa chỉ Internet.

[FIGURE:p063_f1 | img:page_063.png]
**Hình 2.18:** Kiến trúc giao thức TCP/IP so sánh với mô hình OSI.

| Lớp | Chức năng chính | Giao thức tiêu biểu |
| :--- | :--- | :--- |
| **Ứng dụng** | Cung cấp giao diện cho người dùng, xử lý logic ứng dụng cụ thể. | HTTP, FTP, SMTP, Telnet, DNS, SNMP |
| **Vận chuyển** | Đảm bảo độ tin cậy, kiểm soát dòng chảy, phân đoạn/giải phân đoạn dữ liệu. | TCP (độ tin cậy), UDP (không độ tin cậy) |
| **Internet** | Định tuyến gói tin, định địa chỉ logic (IP). | IP (Internet Protocol) |
| **Truy nhập mạng** | Quản lý truy cập vào phương tiện truyền dẫn vật lý. | Ethernet, Wi-Fi, PPP |
| **Vật lý** | Truyền tín hiệu nhị phân (bit) trên dây dẫn hoặc sóng vô tuyến. | RS-232, RS-485, Fiber Optic |
