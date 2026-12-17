<!-- PAGE 29 | SOURCE page_029.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Vật dụng các dạng tín hiệu khác nhau cũng là để thể hiện thông tin phục vụ những mục đích sử dụng khác nhau. Khi các giá trị tham số thông tin của một tín hiệu được biểu diễn bằng mã nhị phân, thì dạng tín hiệu đặc biệt này được gọi là **tín hiệu số**. Nói một cách khác, tín hiệu số dùng để truyền tải thông tin đã được mã hóa nhị phân. Với tín hiệu số, ta chỉ cần phân biệt giữa hai trạng thái của tín hiệu ứng với các bit 0 và 1, vì vậy sẽ hạn chế được một cách hiệu quả sự sai lệch thông tin bởi sự tác động của nhiễu.

[FIGURE:p29_f1 | img:page_029.png]

**Hình 2.2:** Một số dạng tín hiệu thông dụng

Lưu ý sự phân biệt giữa tín hiệu tương tự với tín hiệu rời rạc không đơn thuần ở dạng tín hiệu thực tế được dùng, mà quan trọng hơn là ở ý nghĩa của tham số thông tin sử dụng trong tín hiệu. Tham số thông tin không nhất thiết phải là một biến số học, mà rất có thể một biến logic. Như vậy, nhìn vào một tín hiệu ta chưa thể nói ngay được đó là tín hiệu số hay không. Ví dụ, ta hoàn toàn có thể sử dụng một tín hiệu như trên Hình 2.2a để mã hóa các bit 1 và 0 ứng với biên độ lớn hoặc nhỏ hơn không. Trong trường hợp này, tham số thông tin không phải là giá trị số học của biên độ, mà là giá trị logic của mệnh đề “biên độ lớn hơn 0?”.
