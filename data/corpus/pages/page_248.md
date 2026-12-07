<!-- PAGE 248 | SOURCE page_248.png | ENGINE qwen_vl -->
# Chương 4.8 Ethernet

Để đảm bảo tương thích với Ethernet, toàn bộ cơ chế giao tiếp và kiến trúc giao thức được giữ nguyên, duy chỉ có thời gian bit được giảm từ 100ns xuống 10ns. Về mặt kỹ thuật, cáp đồng trục loại 10BASE5 và 10BASE2 vẫn có thể sử dụng cho Fast Ethernet với chiều dài tối đa xuống mơn. Tuy nhiên, phương pháp nối mạng sử dụng đôi dây xoắn và bộ chia có ưu thế vượt trội, vì vậy tất cả các hệ Fast Ethernet đều không hỗ trợ cáp đồng trục. Ba loại cáp chuẩn cho Fast Ethernet được liệt kê trong bảng 4.11.

## Bảng 4.11: Một số loại cáp truyền Fast Ethernet thông dụng

| Tên hiệu | Loại cáp | Chiều dài đoạn tới da |
| :--- | :--- | :--- |
| 100BASE-T4 | Đối dây xoắn hang 3 | 100 m |
| 100BASE-TX | Đối dây xoắn hang 5 | 100 m |
| 100BASE-FX | Cáp quang | 2000 m |

Loài 100BASE-T4 sử dụng bốn đối dây xoắn UTP hang 3. Đài tán của hàng cáp này bị giới hạn ở 25MHz, trong khi mà Manchester sử dụng trong Ethernet thông thường tạo tần số tín hiệu cao gấp đôi so với tần số nhịp, tốc độ truyền trên mỗi đối dây lê ra chỉ là 12,5 Mbit/s. Để đạt được tốc độ truyền 100 Mbit/s, một phương pháp mà hóa bit với tín hiệu mà mực thay vì hai mức được sử dụng ở đây. Dòng thời, 100BASE-T4 phải dùng bốn đối dây xoắn (vì thế có ký hiệu T4), trong đó một đối luồng truyền tín hiệu vào bộ chia, một đối luồng truyền ra và hai đối còn lại được sử dụng linh hoạt theo chiều ngang truyền. Với ba đối dây và ba mức tín hiệu, trong một nhíp có thể truyền được 4 bit, tăng tốc độ truyền tổng cộng lên 100 Mbit/s.

Với 100BASE-TX, đối dây xoắn hang 5 được sử dụng có khả năng làm việc ở tần số nhịp 125MHz và cao hơn nữa. Việc sử dụng hai đối dây xoắn tạo khả năng truyền hai chiều dòng thờii. Khác với 100BASE-T4, một phương pháp mà hóa bit có tên là 4B5B được sử dụng ở đây. Đây bit từ không MAC được mã hóa lại thành các tổ hợp 5 bit trên đường truyền. Chỉ có 16 trong 32 tổ hợp biểu diễn dữ liệu, các tổ hợp còn lại được sử dụng cho đánh dấu, điều khiển và tín hiệu phản ứng.

Đối với mỗi loại mạng trên, việc nối dây có thể thông qua một bộ chia hoặc một bộ chuyển mạch. Một bộ chuyển mạch có chi phí cao hơn nhiều so với một bộ chia, nhưng nâng cao hiệu suất của hệ thống một cách đáng kể nhờ chức năng phân vùng xung đột.
