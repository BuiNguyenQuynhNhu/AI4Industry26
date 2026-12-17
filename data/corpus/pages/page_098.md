<!-- PAGE 98 | SOURCE page_098.png | ENGINE qwen_vl -->
# Chương 2.8 Kỹ thuật truyền dẫn

## Mục 2.8.1 Truyền dẫn chênh lệch đối xứng

### Tiểu mục 2.8.1.1 Nguyên lý hoạt động

Vật liệu nền tảng cho việc đánh giá mức tín hiệu bậc cao là khả năng chống nhiễu kém. Nguyên nhân gây nhiễu nhiều ở đây có thể là môi trường xung quanh, sự xuyên âm (crosstalk) hoặc do chênh lệch điện áp đất của các đối tác truyền thông. Điều này cũng dẫn đến sự hạn chế về chiều dài dây dẫn cũng như tốc độ truyền.

Truyền dẫn chênh lệch đối xứng sử dụng điện áp giữa hai dây dẫn (A và B hay dây - và dây +) để biểu diễn trạng thái logic (1 và 0) của tín hiệu, không phụ thuộc vào đất (Hình 2.31).

Khái niệm "chênh lệch đối xứng" ở đây được thể hiện qua sự cân xứng (tương đối) về điện áp của hai dây A và B đối với điện áp chế độ chung trong điều kiện làm việc bình thường. Một tác động nhiễu ở bên ngoài sẽ làm tăng hay giảm tức thời điện áp ở cả hai dây một giá trị gần tương đương, vì thế tín hiệu ít bị sai lệch. Sự khác nhau về điện áp đất giữa các thiết bị tham gia truyền thông cũng hầu như không ảnh hưởng trực tiếp tới việc đánh giá giá trị logic của tín hiệu. Một nguyên nhân gây nhiễu khác là sự xuyên âm cũng được loại trừ đáng kể khi dùng đôi dây xoắn (twisted pair). Những ưu điểm trên đây dẫn đến sự phổ biến của phương thức truyền dẫn chênh lệch đối xứng trong các hệ thống truyền thông tốc độ cao và phạm vi rộng.

[FIGURE:p098_f1 | img:page_098.png]
**Hình 2.31:** Truyền dẫn chênh lệch đối xứng (3 kênh, 7 dây dẫn)
