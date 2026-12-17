<!-- PAGE 28 | SOURCE page_028.png | ENGINE qwen_vl -->
# Chương 2 Các khái niệm cơ bản

Một chữ cái trong bảng ký tự có 256 chữ cái và ký hiệu cần 8 bit. Một thông báo cần gửi đi như "Hello" gồm có 5 ký tự sẽ cần 40 bit. Ta nói rằng, lượng thông tin ở đây là 4 bit, 8 bit, 40 bit.... Ta có 1 kbit = 1024 bit, 1 Mbit = 1024 kbit và 1 Gbit = 1024 Mbit.

## Tín hiệu

Việc trao đổi thông tin (giữa người và người, giữa người và máy) hay dữ liệu (giữa máy và máy) chỉ có thể thực hiện được nhờ **tín hiệu**. Có thể định nghĩa, tín hiệu là diễn biến của một đại lượng vật lý chứa đựng thông tin tín/dữ liệu và có thể truyền dẫn được. Theo quan điểm toán học thì tín hiệu được coi là một hàm của thời gian. Trong các lĩnh vực kỹ thuật, các loại tín hiệu thường dùng là điện, quang, khí nén, thủy lực và âm thanh.

Các tham số sau đây thường được dùng trực tiếp, gián tiếp hay kết hợp để biểu thị nội dung thông tin:

*   Biên độ (điện áp, dòng,...)
*   Tần số, nhịp xung, độ rộng của xung, sườn xung
*   Pha, vị trí xung

Không phân biệt tính chất vật lý của tín hiệu (điện, quang, khí nén,...), ta có thể phân loại tín hiệu dựa vào tập hợp giá trị của tham số thông tin hoặc dựa vào diễn biến thời gian thành những dạng sau:

*   **Tương tự:** Tham số thông tin có thể có một giá trị bất kỳ trong một khoảng nào đó
*   **Rời rạc:** Tham số thông tin chỉ có thể có một số giá trị (rời rạc) nhất định.
*   **Liên tục:** Tín hiệu có ý nghĩa tại bất kỳ thời điểm nào trong một khoảng thời gian quan tâm. Nói theo ngôn ngữ toán học, một tín hiệu liên tục là một hàm liên tục của biến thời gian trong một khoảng xác định.
*   **Gian đoạn:** Tín hiệu có ý nghĩa tại những thời điểm nhất định.

Thực ra, các đường biểu diễn tín hiệu trên Hình 2.2b, c và $d$ chỉ có tính chất minh họa, các tín hiệu thực thường không có dạng lý tưởng như vậy, mà biên độ, pha hay tần số của chúng nằm trong những khoảng giá trị liên tục.
