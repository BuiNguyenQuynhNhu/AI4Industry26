<!-- PAGE 21 | SOURCE page_021.png | ENGINE qwen_vl -->
# Chương 2: Các hệ thống Bus trường và Bus thiết bị

## Mục 2.1: Bus trường (Fieldbus)

Bus trường (*fieldbus*) thực ra là một khái niệm chung được dùng trong các ngành công nghiệp chế biến để chỉ các hệ thống bus nối tiếp, sử dụng kỹ thuật truyền tin số để kết nối các thiết bị thuộc cấp điều khiển (PC, PLC) với nhau và với các thiết bị ở cấp chấp hành, hay các thiết bị trường.

Các chức năng chính của cấp chấp hành là đo lường, truyền động và chuyển đổi tín hiệu trong trường hợp cần thiết. Các thiết bị có khả năng nối mạng là các vào/ra phân tán (*distributed I/O*), các thiết bị đo lường (*sensor, transducer, transmitter*) hoặc cơ cấu chấp hành (*actuator, valve*) có tích hợp khả năng xử lý truyền thông. Một số kiểu bus trường chỉ thích hợp nối mạng các thiết bị cảm biến và cơ cấu chấp hành với các bộ điều khiển, cũng được gọi là *bus chấp hành/cảm biến*.

Trong công nghiệp chế tạo (tự động hóa dây chuyền sản xuất, gia công, lắp ráp) hoặc một số lĩnh vực ứng dụng khác như tự động hóa tòa nhà, sản xuất xe hơi, khái niệm *bus thiết bị* lại được sử dụng phổ biến. Có thể nói, bus thiết bị và bus trường có chức năng tương đương, nhưng do những đặc trưng riêng biệt của hai ngành công nghiệp, nên một số tính năng cũng khác nhau. Tuy nhiên, sự khác nhau này ngày càng trở nên không rõ rệt, khi mà phạm vi ứng dụng của cả hai loại đều được mở rộng và đan chéo sang nhau. Trong thực tế, người ta cũng dùng chung một khái niệm là *bus trường*.

Do nhiệm vụ của bus trường là chuyển dữ liệu quá trình lên cấp điều khiển để xử lý và chuyển quyết định điều khiển xuống các cơ cấu chấp hành, vậy yêu cầu về tính năng thời gian thực được đặt lên hàng đầu. Thời gian phản ứng tiêu biểu nằm trong phạm vi từ 0,1 tới vài mili giây. Trong khi đó, yêu cầu về lượng thông tin trong một bức điện thường chỉ hạn chế trong khoảng một vài byte, vì vậy tốc độ truyền thông thường chỉ cần ở phạm vi Mbit/s hoặc thấp hơn. Việc trao đổi thông tin về các biến quá trình chủ yếu mang tính chất định kỳ, tuần hoàn, bên cạnh các thông tin tham số hóa hoặc cảnh báo có tính chất bất thường.

Các hệ thống bus trường được sử dụng rộng rãi nhất hiện nay là PROFIBUS, ControlNet, INTERBUS, CAN, WorldFIP, P-NET, Modbus và gần đây phải kể tới Foundation Fieldbus. DeviceNet, AS-i, EIB và Bitbus là một vài hệ thống bus cảm biến/chấp hành tiêu biểu có thể nêu ra ở đây.

```markdown
| Hệ thống Bus Trường | Đặc điểm nổi bật | Phạm vi ứng dụng chính |
| :--- | :--- | :--- |
| PROFIBUS | Tốc độ cao, hỗ trợ nhiều lớp mạng | Công nghiệp nặng, nhà máy |
| ControlNet | Thời gian thực cứng, an toàn | Nhà máy hóa chất, dầu khí |
| INTERBUS | Tích hợp PLC và I/O | Công nghiệp ô tô, điện tử |
| CAN | Đơn giản, chi phí thấp | Ô tô, y tế, công nghiệp nhẹ |
| WorldFIP | Hỗ trợ đa giao thức | Công nghiệp tổng hợp |
| P-NET | Tốc độ cao, cấu trúc cây | Công nghiệp nặng |
| Modbus | Tiêu chuẩn cũ, dễ triển khai | Phân tán, SCADA |
| Foundation Fieldbus | Chuẩn cho cảm biến/chấp hành | Tự động hóa công nghiệp |
| DeviceNet | Chi phí thấp, dùng trong nhà | Nhà máy, cơ sở sản xuất |
| AS-i | Tốc độ cực cao, đơn giản | Cảm biến, chấp hành nhỏ |
| EIB | Mạng điện, xây dựng | Xây dựng, quản lý tòa nhà |
| Bitbus | Tốc độ rất thấp, đơn giản | Cảm biến, chấp hành |
```

```markdown
| Thông số kỹ thuật | Giá trị điển hình | Ghi chú |
| :--- | :--- | :--- |
| Thời gian phản ứng | 0,1 ms - vài ms | Yêu cầu cao |
| Lượng thông tin/bức | ~1 byte | Hạn chế |
| Tốc độ truyền | < 1 Mbit/s | Thường thấp hơn |
| Tính chất dữ liệu | Định kỳ, tuần hoàn | Chủ yếu |
| Dữ liệu đặc biệt | Tham số hóa, cảnh báo | Bất thường |
```

```markdown
| Loại Bus | Đối tượng kết nối | Chức năng chính |
| :--- | :--- | :--- |
| Bus Chấp Hành/Cảm Biến | Cảm biến, Cơ cấu chấp hành | Kết nối với Bộ điều khiển |
| Bus Thiết Bị | PC, PLC, Thiết bị chấp hành | Kết nối trong công nghiệp chế tạo |
| Bus Trường | Đa dạng (Cảm biến, PLC, Chấp hành) | Kết nối trong công nghiệp chế biến |
```
