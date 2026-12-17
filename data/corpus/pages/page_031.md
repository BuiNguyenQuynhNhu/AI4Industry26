<!-- PAGE 31 | SOURCE page_031.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

truyền tín hiệu số) với các phương pháp truyền tín hiệu truyền thống cũng tương tự như vậy. Trong các hệ thống truyền thông công nghiệp hiện đại ta chỉ quan tâm tới truyền tín hiệu số, hay nói cách khác là truyền dữ liệu. Các chuẩn giao tiếp trong các hệ thống này cũng là các chuẩn giao tiếp số.

## Mã hóa/Giải mã

Hình 2.3 minh họa nguyên tắc cơ bản của truyền thông. Thông tin cần trao đổi giữa các đối tác được mã hóa trước khi được một hệ thống truyền dẫn tín hiệu chuyển tới phía bên kia. Trong thuật ngữ truyền thông, mã hóa chỉ quá trình biến đổi nguồn thông tin (dữ liệu) cần trao đổi sang một chuỗi tín hiệu thích hợp để truyền dẫn. Quá trình này ít nhất thường bao gồm hai bước: mã hóa nguồn và mã hóa đường truyền.

Trong quá trình mã hóa nguồn, dù liệu mang thông tin thực dụng hay dữ liệu nguồn được bổ sung các thông tin phụ trợ cần thiết cho việc truyền dẫn, ví dụ địa chỉ bên gửi và bên nhận, kiểu dữ liệu, thông tin kiểm lỗi, v.v... Dữ liệu thực khi gửi đi cũng có thể được phân chia thành nhiều gói dữ liệu bức điện để phù hợp với phương pháp truyền, nên lại để tăng hiệu suất đường truyền, hoặc mã hóa bảo mật. Như vậy, lượng thông tin chứa đựng trong một tín hiệu sẽ nhiều hơn lượng thông tin thực dụng cần truyền tải.

[FIGURE:p2.3_f1 | img:page_031.png]
**Hình 2.3:** Nguyên tắc cơ bản của truyền thông

Sau khi đã được mã hóa nguồn, mã hóa đường truyền là quá trình tạo tín hiệu tương ứng với các bit trong gói dữ liệu hay bức điện theo một phương pháp nhất định để phù hợp với đường truyền và kỹ thuật truyền. Hình 2.4 minh họa một ví dụ mã hóa đường truyền đơn giản, các bit 0 được thể hiện bằng mức điện áp cao và các bit 1 bằng mức điện áp thấp.

Trong truyền thông công nghiệp, mã hóa đường truyền đồng nghĩa với mã hóa bit, bởi tín hiệu do khâu mã hóa từng bit tạo ra cũng chính là tín hiệu được truyền dẫn. Đối với các hệ thống truyền thông khác, quá trình
