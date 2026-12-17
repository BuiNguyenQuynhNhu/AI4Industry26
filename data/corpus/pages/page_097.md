<!-- PAGE 97 | SOURCE page_097.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.8.1 Phương thức truyền dẫn tín hiệu

Tín hiệu được dùng để truyền tải thông tin. Không kể tới môi trường truyền dẫn thì các thành phần cơ bản trong một hệ thống truyền tín hiệu gồm có bộ phát (transmitter, generator), hay còn gọi là bộ kích thích (driver, ký hiệu là D), và bộ thu (receiver, ký hiệu là R). Một thiết bị vừa thu và phát, hay bộ thu phát được gọi với cái tên ghép là transceiver.

Hai phương thức truyền dẫn tín hiệu cơ bản được dùng trong các hệ thống truyền thông công nghiệp, đó là phương thức chênh lệch đối xứng (balanced differential mode) và phương thức không đối xứng hay phương thức đơn cực (unbalanced mode, single-ended mode).

### Truyền dẫn không đối xứng

Truyền dẫn không đối xứng sử dụng điện áp của một dây dẫn so với đất để thể hiện các trạng thái logic (1 và 0) của một tín hiệu số. Chú ý rằng sự liên quan giữa trạng thái logic của một tín hiệu với trạng thái logic của dây bit mang thông tin được truyền phụ thuộc vào phương pháp mà hóa bit, tức là giá trị logic của tín hiệu tại một thời điểm không nhất thiết phải đồng nhất với giá trị logic của bit tương ứng mang thông tin.

Một trong những ưu điểm của phương thức truyền dẫn không đối xứng là chỉ cần một đường dây đất chung cho nhiều kênh tín hiệu trong trường hợp cần thiết, như Hình 2.30 minh họa. Nhờ vậy tiết kiệm được số lượng dây dẫn và các linh kiện ghép nối.

[FIGURE:p2.30_f1 | img:page_097.png]

**Hình 2.30:** Truyền dẫn không đối xứng (3 kênh, 4 dây dẫn)
