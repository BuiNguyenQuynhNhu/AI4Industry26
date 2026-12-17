<!-- PAGE 27 | SOURCE page_027.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Mục 2.1: Dữ liệu

Thông tin là một đại lượng khá trừu tượng, vì vậy cần được biểu diễn dưới một hình thức khác. Khả năng biểu diễn thông tin rất đa dạng, ví dụ qua chữ viết, hình ảnh, cử chỉ, v.v...Dạng biểu diễn thông tin phụ thuộc vào mục đích, tính chất của ứng dụng. Đặc biệt, thông tin có thể được mô tả, hay nói cách khác là được "số lượng hóa" bằng dữ liệu để có thể lưu trữ và xử lý trong máy tính. Trong trường hợp đó, ta cũng nói rằng thông tin được "số hóa sử dụng hệ đếm nhị phân, hay mã hóa nhị phân". Nói trong ngữ cảnh cấu trúc một bức điện, dữ liệu chính là phần thông tin hữu ích được biểu diễn bằng dãy các bit {1,0}.

Tuy trong thực tế, các khái niệm như xử lý thông tin và xử lý dữ liệu, truyền tải thông tin và truyền tải dữ liệu hay được dùng với các ý nghĩa tương tự, ta cần phân biệt rõ ràng giữa thông tin và dữ liệu. Ví dụ, hai tập dữ liệu khác nhau có thể mô tả cùng một nội dung thông tin. Ngược lại, hai tập dữ liệu giống nhau có thể mang những thông tin khác nhau, tùy theo cách mô tả. Ta có thể so sánh quan hệ giữa dữ liệu và thông tin với quan hệ trong toán học giữa số và ý nghĩa sử dụng của số.

Theo nghĩa thứ hai, dữ liệu được hiểu là phần biểu diễn thông tin hữu dụng (thông tin nguồn) trong một bức điện. Tuy nhiên, cần cứ vào ngữ cảnh cụ thể mà ta không sợ nhầm lẫn giữa hai cách sử dụng thuật ngữ này.

## Mục 2.2: Lượng thông tin

Thông tin chính là sự xóa bỏ tính bất định, ví dụ một sự khẳng định về một sự kiện có xảy ra hay không, một câu trả lời đúng hay sai. Mức độ của sự xóa bỏ tính bất định này - hay nói cách khác, giá trị về sự hiểu biết một nguồn thông tin mang lại - được gọi là **lượng thông tin**. Chính vì dữ liệu là một dạng biểu diễn thông tin có thể xử lý được trong máy tính, nên lượng thông tin được cộng được đo bằng đơn vị dữ liệu (**bit = binary digit**).

Trong trường hợp thông tin về sự khẳng định đúng/sai, rõ ràng chỉ cần một bit để ghi mã 1 hoặc 0, hay nói cách khác là lượng thông tin bằng 1 bit. Với một ví dụ khác, để biểu diễn hay phân biệt một màu nào trong số 16 màu ta cần 4 bit, trong 256 màu cần 8 bit. Để biểu diễn hay phân biệt
