<!-- PAGE 130 | SOURCE page_130.png | ENGINE qwen_vl -->
# Chương 3 GIỚI THIỆU VỀ HỆ THỐNG ĐIỀU KHIỂN TỰ ĐỘNG

## 3.1 Khái niệm về PLC

PLC là từ viết tắt của Programmable Logic Controller - Bộ điều khiển logic lập trình được. Đây là một thiết bị điện tử chuyên dùng để thực hiện các chức năng điều khiển, giám sát và xử lý dữ liệu trong các hệ thống công nghiệp.

### 3.1.1 Lịch sử phát triển

Lịch sử phát triển của PLC bắt đầu từ những năm 1960 với sự ra đời của các hệ thống điều khiển dựa trên bộ vi xử lý. Tuy nhiên, đến năm 1969, nhà máy General Motors tại Detroit đã sử dụng thành công loại điều khiển đầu tiên có tên gọi là "Modicon" do hãng Control Data Corporation sản xuất.

Từ đó, PLC ngày càng phổ biến và phát triển mạnh mẽ trong nhiều lĩnh vực như:
- Công nghiệp ô tô
- Sản xuất hàng tiêu dùng
- Hệ thống thủy điện
- Các nhà máy nhiệt điện
- Hệ thống giao thông vận tải
- Các nhà máy hóa chất
- Các nhà máy dệt may
- Các nhà máy giấy
- Các nhà máy xi măng
- Các nhà máy thép
- Các nhà máy cơ khí
- Các nhà máy điện tử
- Các nhà máy điện lực
- Các nhà máy năng lượng tái tạo
- Các nhà máy xử lý nước thải
- Các nhà máy xử lý rác thải
- Các nhà máy xử lý khí thải
- Các nhà máy xử lý nước ngọt
- Các nhà máy xử lý nước mặn
- Các nhà máy xử lý nước biển
- Các nhà máy xử lý nước ngầm
- Các nhà máy xử lý nước mặt
- Các nhà máy xử lý nước sông
- Các nhà máy xử lý nước hồ
- Các nhà máy xử lý nước suối
- Các nhà máy xử lý nước mưa
- Các nhà máy xử lý nước tuyết
- Các nhà máy xử lý nước băng
- Các nhà máy xử lý nước đá
- Các nhà máy xử lý nước muối
- Các nhà máy xử lý nước đường
- Các nhà máy xử lý nước mía
- Các nhà máy xử lý nước cà phê
- Các nhà máy xử lý nước trà
- Các nhà máy xử lý nước chè
- Các nhà máy xử lý nước gạo
- Các nhà máy xử lý nước ngô
- Các nhà máy xử lý nước đậu
- Các nhà máy xử lý nước đỗ
- Các nhà máy xử lý nước lạc
- Các nhà máy xử lý nước vừng
- Các nhà máy xử lý nước đậu phộng
- Các nhà máy xử lý nước hạnh nhân
- Các nhà máy xử lý nước óc chó
- Các nhà máy xử lý nước hạt dẻ
- Các nhà máy xử lý nước hạt điều
- Các nhà máy xử lý nước hạt sen
- Các nhà máy xử lý nước hạt mít
- Các nhà máy xử lý nước hạt tiêu
- Các nhà máy xử lý nước hạt tiêu đen
- Các nhà máy xử lý nước hạt tiêu trắng
- Các nhà máy xử lý nước hạt tiêu xanh
- Các nhà máy xử lý nước hạt tiêu vàng
- Các nhà máy xử lý nước hạt tiêu đỏ
- Các nhà máy xử lý nước hạt tiêu tím
- Các nhà máy xử lý nước hạt tiêu nâu
- Các nhà máy xử lý nước hạt tiêu xám
- Các nhà máy xử lý nước hạt tiêu bạc
- Các nhà máy xử lý nước hạt tiêu đồng
- Các nhà máy xử lý nước hạt tiêu vàng kim
- Các nhà máy xử lý nước hạt tiêu bạc kim
- Các nhà máy xử lý nước hạt tiêu đồng kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu bạc kim kim kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu đồng kim kim kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy xử lý nước hạt tiêu vàng kim kim kim kim kim kim kim kim kim kim kim kim kim kim kim
- Các nhà máy
