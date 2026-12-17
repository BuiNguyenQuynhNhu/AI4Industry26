<!-- PAGE 153 | SOURCE page_153.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

tất cả các trạm không được phép vượt quá một giá trị tối đa cho phép. Các thử nghiệm cho thấy cũng có thể ghép nối tối đa 32 trạm trong một đoạn mạng RS-485IS.

## Truyền dẫn với cáp quang

Cáp quang thích hợp đặc biệt trong các lĩnh vực ứng dụng có môi trường làm việc nhiều mạnh hoặc đòi hỏi phạm vi phủ mạng lớn. Các loại cáp quang có thể sử dụng ở đây là:

*   Sợi thủy tinh đa chế độ với khoảng cách truyền tối đa 2-3km và sợi thủy tinh đơn chế độ với khoảng cách truyền có thể trên 15km.
*   Sợi chất dẻo với chiều dài tối đa 80m và sợi HCS với chiều dài tối đa 500m.

Do đặc điểm liên kết điểm-điểm ở cáp quang, cấu trúc mạng chỉ có thể là hình sao hoặc mạch vòng. Trong thực tế, cáp quang thường được sử dụng hỗn hợp với RS-485 nên cấu trúc mạng phức tạp hơn.

## Truyền dẫn với MBP

Trong một số ngành công nghiệp chế biến, đặc biệt là ngành xăng dầu, hóa chất, môi trường làm việc rất nhạy cảm với xung điện nên mức điện áp cao trong chuẩn truyền dẫn RS-485 không thích hợp. PROFIBUS-PA sử dụng lớp vật lý theo phương pháp MBP (chuẩn IEC 1158-2 cũ). Phương pháp mã hóa bit Manchester rất bền vững với nhiễu nên cho phép sử dụng mức tín hiệu thấp hơn nhiều so với RS-485, đồng thời cho phép các thiết bị tham gia bus được cung cấp nguồn với cùng đường dẫn tín hiệu.

Kỹ thuật truyền dẫn MBP thông thường được sử dụng cho một đoạn mạng an toàn riêng (thiết bị trường trong khu vực dễ cháy nổ), được ghép nối với đoạn RS-485 qua các bộ nối đoạn (*segment coupler*) hoặc các liên kết (*link*). Một *segment coupler* hoạt động theo nguyên tắc chuyển đổi tín hiệu ở lớp vật lý, vì vậy có sự hạn chế về tốc độ truyền bên đoạn RS-485. Trong khi đó, một *link* ánh xạ toàn bộ các thiết bị trường trong một đoạn MBP thành một trạm tổ duy nhất trong đoạn RS-485, không hạn chế tốc độ truyền bên đoạn RS-485.

Với MBP, các cấu trúc mạng có thể sử dụng là đường thẳng (đường trục/đường nhánh), hình sao hoặc cây. Cáp truyền thông dụng là đôi dây xoắn STP với trở đầu cuối dạng RC ($100\Omega$ và $2\mu F$). Số lượng trạm tối đa trong một đoạn là 32, tuy nhiên số lượng thực tế phụ thuộc vào công suất bộ nạp nguồn bus. Trong khu vực nguy hiểm, công suất bộ nạp nguồn bị
