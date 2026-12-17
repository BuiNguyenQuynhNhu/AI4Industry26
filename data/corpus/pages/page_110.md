<!-- PAGE 110 | SOURCE page_110.png | ENGINE qwen_vl -->
# 2.8 Kỹ thuật truyền dẫn

đường dẫn được kết thúc bằng hai trở tại hai đầu chứ không được phép ở giữa đường dây. Vì mục đích đơn giản, dây đất không được vẽ ở đây, tuy nhiên trong thực tế việc nối dây đất là rất cần thiết.

![Hình 2.43: Cấu hình mạng RS-485 hai dây](page_95.png)

**Hình 2.43:** Cấu hình mạng RS-485 hai dây

Một mạng RS-485 cũng có thể được nối theo kiểu 4 dây, như Hình 2.44 mô tả. Một trạm chủ (master) đóng vai trò điều khiển toàn bộ giao tiếp giữa các trạm kể cả việc truy nhập đường dẫn. Các trạm tớ (slave) không thể liên hệ trực tiếp mà đều phải qua trạm chủ. Trạm chủ phát tín hiệu yêu cầu và các trạm tớ có trách nhiệm đáp ứng. Vấn đề kiểm soát thâm nhập đường dẫn ở đây chính là việc không chế các trạm tớ không trả lời cùng một lúc. Với cấu hình này, việc truyền thông có thể thực hiện chế độ hai chiều toàn phần (full-duplex), phù hợp với các ứng dụng đòi hỏi tốc độ truyền tải thông tin cao, tuy nhiên ở đây phải trả giá cho hai đường dây bổ sung.

## Cấp nối

RS-485 không phải là một chuẩn trọn vẹn mà chỉ là một chuẩn về đặc tính điện học, vì vậy không đưa ra các qui định cho cấp nối cũng như các bộ nối. Có thể dùng đôi dây xoắn, cáp tròn hoặc các loại cáp khác, tuy nhiên đôi dây xoắn là vẫn là loại cáp được sử dụng phổ biến nhất nhờ đặc tính chống tạp nhiễu và xuyên âm.

## Trở đầu cuối

Do tốc độ truyền thông và chiều dài dây dẫn có thể khác nhau rất nhiều trong các ứng dụng, hầu như tất cả các bus RS-485 đều yêu cầu sử dụng trở đầu cuối tại hai đầu dây. Sử dụng trở đầu cuối có tác dụng chống các hiệu ứng phụ trong truyền dẫn tín hiệu, ví dụ sự phản xạ tín hiệu. Trở đầu cuối dùng cho RS-485 có thể từ $100\Omega$ đến $120\Omega$. Một sai lầm thường gây
