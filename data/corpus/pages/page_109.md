<!-- PAGE 109 | SOURCE page_109.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Tốc độ truyền tải và chiều dài dây dẫn

Cũng như RS-422, RS-485 cho phép khoảng cách tối đa giữa trạm đầu và trạm cuối trong một đoạn mạng là 1200m, không phụ thuộc vào số trạm tham gia. Tốc độ truyền dẫn tối đa có thể lên tới 10Mbit/s, một số hệ thống gắn dây có khả năng làm việc với tốc độ 12Mbit/s. Tuy nhiên có sự ràng buộc giữa độ truyền dẫn tối đa và độ dài dây dẫn cho phép, tức là một mạng dài 1200m không thể làm việc với tốc độ 10MBd. Quan hệ giữa chúng phụ thuộc nhiều vào chất lượng cáp được dùng cũng như phụ thuộc vào việc đánh giá chất lượng tín hiệu. Một ví dụ đặc trưng được biểu diễn qua đồ thị trên **Hình 2.42**.

Tốc độ truyền tối đa cũng phụ thuộc vào chất lượng cáp mạng, cụ thể là đôi dây xoắn kiểu STP có khả năng chống nhiễu tốt hơn loại UTP và vì thế có thể truyền với tốc độ cao hơn. Có thể sử dụng các bộ lặp để tăng số trạm trong một mạng, cũng như chiều dài dây dẫn lên nhiều lần, đồng thời đảm bảo được chất lượng tín hiệu.

**Hình 2.42:** Quan hệ giữa tốc độ truyền và chiều dài dây dẫn tối đa trong RS-422/RS-485 sử dụng đôi dây xoắn AWG 24.

## Cấu hình mạng

RS-485 là chuẩn duy nhất do EIA đưa ra mà có khả năng truyền thông đa điểm thực sự chỉ dùng một đường dẫn chung duy nhất, được gọi là bus. Chính vì vậy mà nó được dùng làm chuẩn cho lớp vật lý ở đa số các hệ thống bus hiện thời.

Cấu hình phổ biến nhất là sử dụng hai dây dẫn cho việc truyền tín hiệu, như được minh họa trên **Hình 2.43**. Trong trường hợp này, hệ thống chỉ có thể làm việc với chế độ hai chiều gián đoạn (*half-duplex*) và các trạm có thể nhận quyền bình đẳng trong việc truy nhập đường dẫn. Chú ý rằng

[FIGURE:p109_f1 | img:page_109.png]
