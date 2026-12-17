<!-- PAGE 82 | SOURCE page_082.png | ENGINE qwen_vl -->
# Chương 2.6 Bảo toàn dữ liệu

## Mục I: Các loại lỗi và phương pháp bảo toàn

### Tiểu mục 1.1 Phân loại lỗi truyền dẫn

*   Lỗi phát hiện được, không sửa được
*   Lỗi phát hiện được nhưng sửa được, và
*   Lỗi không phát hiện được.

Biện pháp thứ nhất là sử dụng các thiết bị phản cứng cao cấp và các biện pháp bọc lót đường truyền để giảm thiểu tác động của nhiễu. Song đây chỉ là một biện pháp hạn chế mà không thể loại trừ hoàn toàn khả năng bị lỗi. Mặt khác, giá thành cao cũng là một yếu tố cản trở đến việc thực hiện trong công nghiệp.

Bảo toàn dữ liệu chính là phương pháp sử dụng xử lý giao thức để phát hiện và khắc phục lỗi, trong đó phát hiện lỗi đóng vai trò hàng đầu. Khi đã phát hiện được lỗi, có thể có cách khôi phục dữ liệu, hay biện pháp đơn giản hơn là yêu cầu gửi lại dữ liệu. Các phương pháp bảo toàn dữ liệu thông dụng là:

*   Parity bit 1 chiều và 2 chiều
*   CRC (Cyclic Redundancy Check)
*   Nhồi bit (Bit stuffing).

### Tiểu mục 1.2 Nguyên lý cơ bản

Nhiệm vụ bảo toàn dữ liệu là một có thể sắp xếp thuộc lớp 2 (lớp liên kết dữ liệu) trong mô hình qui chiếu OSI. Trong quá trình mã hóa nguồn, bên gửi bổ sung một số thông tin phụ trợ, được tính theo một thuật toán qui ước vào bức điện cần gửi đi. Dựa vào thông tin bổ trợ này mà bên nhận có thể kiểm soát và phát hiện ra lỗi trong dữ liệu nhận được (giải mã).

Chú ý rằng kể cả thông tin nguồn và thông tin phụ trợ đều có thể bị lỗi, nên phải cân nhắc quan hệ giữa lượng thông tin nguồn và lượng thông tin phụ trợ, nếu không một phương pháp bảo toàn dữ liệu sẽ không đạt được mong muốn về độ tin cậy của dữ liệu, thậm chí có thể sẽ phản tác dụng. Trước khi phân tích, đánh giá tác dụng của các phương pháp bảo toàn dữ liệu, cần đưa ra một số định nghĩa như dưới đây.

### Tiểu mục 1.3 Tỷ lệ bit lỗi

Tỷ lệ bit lỗi $p$ là thước đo đặc trưng cho độ nhiễu của kênh truyền dẫn, được tính bằng tỷ lệ giữa số bit bị lỗi trên tổng số bit được truyền đi. Nói một cách khác, tỷ lệ bit lỗi chính là xác suất một bit truyền đi bị lỗi. Lưu ý rằng, tỷ lệ bit lỗi xấu nhất không phải là 1, mà là 0.5. Trong trường hợp $p = 1$, tức là bất cứ bit nào truyền đi cũng bị sai lệch, ta chỉ việc đảo lại tất
