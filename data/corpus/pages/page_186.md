<!-- PAGE 186 | SOURCE page_186.png | ENGINE qwen_vl -->
# 4.2 CAN

Giống như các hệ thống mạng khác dựa trên CAN, nhược điểm của CANopen là sự ràng buộc về tốc độ truyền và chiều dài mạng, cũng như lượng dữ liệu hạn chế ở 8 byte trong mỗi bức điện. Bên cạnh đó, giao thức của CANopen cũng tương đối phức tạp, phạm vi chấp nhận hạn chế ở châu Âu.

Phát huy các thế mạnh của CAN, CANopen phát triển một họ các qui chuẩn giao thức cao cấp (lớp ứng dụng và profile giao tiếp) cung cấp các chức năng bổ sung như các đối tượng giao tiếp chuẩn cho dữ liệu quá trình, dữ liệu dịch vụ, quản trị mạng, đồng bộ hóa, đồng dấu thời gian và thông báo khẩn cấp.

CANopen đưa ra một số phương pháp hỗ trợ cải thiện tính năng thời gian thực trong giao tiếp. Bên cạnh cơ chế giao tiếp được mô tả ở lớp liên kết dữ liệu của CAN, CANopen cũng qui định thêm một tập hợp mối liên kết chủ/tớ được định nhằm đơn giản hóa cho người mới sử dụng. Một trong những chức năng quan trọng là phương pháp phân đoạn các khối dữ liệu lớn hơn 8 bytes. Giao thức vận chuyển sử dụng các dịch vụ có xác nhận nhằm đảm bảo lớp profile giao tiếp nhận được dữ liệu cấu hình chính xác. Chính lớp profile giao tiếp của CANopen hỗ trợ khả năng tương tác giữa các sản phẩm của nhiều nhà sản xuất khác nhau.

Dựa trên cơ sở của CAN, lớp profile giao tiếp cung cấp dịch vụ truyền kiểu dữ liệu quá trình theo sự kiện, giảm tải cho đường truyền một cách đáng kể. Đối với các ứng dụng điều khiển chuyển động, CANopen hỗ trợ việc đồng bộ hóa dữ liệu tuần hoàn và không tuần hoàn.

CANopen, DeviceNet và SDS đều sử dụng cơ chế giao tiếp hướng đối tượng và cung cấp các chức năng tương tự cho việc truyền dữ liệu thời gian thực, dữ liệu cấu hình và thông tin quản trị mạng. Tuy nhiên, DeviceNet và SDS vẫn hoạt động hướng theo kiểu liên kết nhiều hơn (connection-oriented), còn CANopen lại hướng nhiều theo kiểu thông báo.

Bên cạnh ứng dụng trong các hệ thống máy móc (ví dụ robot, máy công cụ, máy dệt, máy in, đóng bao bì), CANopen cũng được sử dụng trong các thiết bị y tế học, trong các máy xúc, máy cẩu. Một số lĩnh vực ứng dụng khác là các hệ thống thông tin hành khách trong giao thông vận tải công cộng và các hệ thống điều khiển tàu biển. Tuy vậy, lĩnh vực ứng dụng cơ bản vẫn là điều khiển máy móc kiểu phân tán.
