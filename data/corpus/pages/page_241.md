<!-- PAGE 241 | SOURCE page_241.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus truyền dữ liệu

dả xay ra. Như vậy, chức năng của module giao diện mạng được giảm nhẹ.
Cáp nối giữa bộ thu phát và card giao diện mạng được gọi là cáp thu phát.
có thể dài tới 50 mét và chứa tới năm đôi dây xoắn bọc lớn tiếng biết (STP). Hai đôi dây cần cho trao đổi dữ liệu, hat đôi cho truyền tín hiệu điều khiển, còn đôi dây thứ năm có thể sử dụng để cung cấp nguồn cho bộ thu phát. Một số bộ thu phát cho phép nói tới tâm trạm qua các cổng khác nhau, nhưng vậy tiết kiệm được số lượng bộ nối cũng như công lập đạt.

![Hinh 4.42: Ba kiểu mạng Ethernet với cáp đồng trục và đôi dây xoắn](img:page_241.png)

VỚI 10BASE2, card giao diện mạng được nối với cáp đồng trục thông qua bộ nối tụ động BNC hình chữ T. Bộ thu phát được tích hợp trong mạch điện tử của module giao diện mạng bên trong máy tính. Như vậy, nơi trạm có một bộ thu phát riêng biệt.

Về bản chất, có hai kiểu dây với cáp đồng trục như nói trên đều thực hiện câu truy bus (vật lý cũng như logic), vì thế có tu điểm là tiết kiệm dây dẫn. Tuy nhiên, các loại phân cực như đất cáp, lòng bó nối rất khó phát hiện trực tuyến. Mặc dù đã có một số biện pháp khác phục, phương pháp tin cậy hơn là sử dụng cầu trục hình sao với một bó chia (hub) hoặc một bó chuyển mạch (switch, xem 3.5). Cầu trục này thường được áp dụng với đôi dây xoắn, nhưng cũng có thể áp dụng được với cáp đồng trục (ví dụ Industrial Ethernet).

VỚI 10BASE-T, các trạm được nối với nhau qua một bó chia giống như cách nối các máy điện thoại. Trong cầu trục này, việc bó sung hoặc tách một trạm ra khỏi mạng cũng như việc phát hiện lỗ cấp truyền rất đơn giản. Bên cạnh đó điểm là tổn dây dẫn và công đi dây thì chi phí cho bó chia chất lượng cao cũng là một vấn đề. Ben cạnh đó, khoảng cách tối
