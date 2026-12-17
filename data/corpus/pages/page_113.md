<!-- PAGE 113 | SOURCE page_113.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.8.5 MBP (IEC 1158-2)

MBP (*Manchester Coded, Bus-Powered*) là một kỹ thuật truyền dẫn được đưa ra trong chuẩn IEC 1158-2 cũ nhằm vào các ứng dụng điều khiển quá trình trong công nghiệp chế biến như lọc dầu, hóa chất, nơi có yêu cầu nghiêm ngặt về an toàn cháy nổ và nguồn cung cấp cho các thiết bị trường. Chuẩn IEC 61158-2 mới qui định nhiều kỹ thuật truyền dẫn khác nhau, trong đó có MBP, vì vậy tên mới này được sử dụng để tránh nhầm lẫn.

Như cái tên của nó đã thể hiện, MBP sử dụng mã Manchester, cho phép đồng tải nguồn trên đường bus, chế độ truyền đồng bộ và tốc độ truyền 31,25kbit/s. Về mặt tín hiệu, thực chất MBP cũng sử dụng phương thức truyền dẫn chênh lệch đối xứng, với cáp đôi dây xoắn và trở đầu cuối là 100Ω. Mức điện áp tối đa được qui định nằm trong khoảng 0,75-1V. Trong phạm vi dải tần tín hiệu, các trạm phải có trở kháng rất lớn để việc chia nguồn không ảnh hưởng tới chất lượng truyền tải dữ liệu.

Các điều kiện biên đảm bảo cho việc truyền dẫn an toàn trong môi trường dễ cháy nổ được PTB (*Physikalische Technische Bundesanstalt, Viện Kỹ thuật Vật lý Liên bang Đức*) định nghĩa trong mô hình FISCO (*Fieldbus Intrinsically Safe Concept*). TRONG khi chưa có một chuẩn quốc tế chính thức nào cho lĩnh vực này, thì FISCO được công nhận rộng rãi là một mô hình cơ sở cho các hệ thống bus trường làm việc trong môi trường nguy hiểm. Các nguyên tắc sau đây được đưa ra:

* Một đoạn mạng chỉ được phép có một bộ nguồn cung cấp điện
* Trong trạng thái bình thường, mỗi thiết bị trường tiêu hao một dòng cơ sở cố định ($\ge 10mA$)
* Mỗi thiết bị trường hoạt động như một bộ tiêu hao dòng bị động
* Mỗi đầu dây được kết thúc bằng một trở đầu cuối bị động.

Một số đặc tính cơ bản của chuẩn IEC 1158-2 được tóm tắt trong bảng 2.5

| Đặc tính | Giá trị | Ghi chú |
| :--- | :--- | :--- |
| **Tốc độ truyền** | 31,25 kbit/s | Đồng bộ |
| **Mức điện áp** | 0,75 - 1 V | Tối đa |
| **Trở đầu cuối** | 100 $\Omega$ | Đối xứng |
| **Dòng cơ sở** | $\ge 10 mA$ | Bình thường |
| **Loại mạch** | Bị động | Tiêu hao dòng |
| **Đầu dây** | Có trở đầu cuối | Bị động |
