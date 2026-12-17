<!-- PAGE 213 | SOURCE page_213.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì hình ảnh bạn cung cấp là **trang 198** của tài liệu, chứ không phải **trang 213**.

Dựa trên hình ảnh đã tải lên, đây là nội dung được chuyển đổi sang Markdown chính xác theo các quy tắc bạn yêu cầu:

```markdown
# Chương 4: Các hệ thống bus tiêu biểu

Bên cạnh dữ liệu quá trình mang tính chất tuần hoàn, một trạm cũng có thể gửi hoặc nhận kèm dữ liệu tham số khi cần thiết nội trong khe thời gian cho phép. Mỗi thành viên có nhu cầu trao đổi dữ liệu tham số sẽ được cấp một khe thời gian dài từ 2-16 Byte. Một khối dữ liệu lớn sẽ được cắt ra nhiều phần nhỏ để lần lượt gửi kèm theo dữ liệu quá trình, vì thế không ảnh hưởng đáng kể tới việc trao đổi dữ liệu tuần hoàn. Sau mỗi chu kỳ bus, một phần khối dữ liệu tham số được truyền xong. Việc chia nhỏ khối dữ liệu thành các phần nhỏ tại trạm gửi cũng như việc lắp ghép các phần nhỏ trở lại tại trạm nhận thuộc chức năng của lớp liên kết dữ liệu, người sử dụng không cần can thiệp tới. Nguyên tắc truyền kết hợp dữ liệu quá trình và dữ liệu tham số được minh họa trên Hình 4.23.

## Hình 4.23: Giao thức truyền INTERBUS

| Loop-back | Dữ liệu quá trình | Dữ liệu quá trình | Dữ liệu quá trình | Dữ liệu tham số 1 | Chu kỳ 1 | Dữ liệu tham số 1 | Dữ liệu quá trình | FCS |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Trạm 1 | Trạm 2 | Trạm 3 | | | | Trạm n-1 | Trạm n | |

Có thể nói, tính năng thời gian thực của một hệ thống INTERBUS thể hiện qua các yếu tố sau. Thứ nhất, trình tự các trạm tham gia truy nhập bus hoàn toàn được xác định trước. Thứ hai, căn cứ vào lượng dữ liệu cần trao đổi của các trạm có thể xác định được chu kỳ bus một cách tương đối chính xác. Tiếp theo, cách sử dụng khung tổng hợp quay vòng cho phép giảm thiểu phần thông tin giao thức bổ trợ. Cùng với yếu tố này, chế độ truyền hai chiều toàn phần của mạch vòng cho phép tăng hiệu suất truyền một cách đáng kể so với các hệ thống bus khác. Hơn thế nữa, phương pháp truyền khung tổng hợp đảm bảo tính đồng bộ của các dữ liệu vào/ra. Đây là một khía cạnh kỹ thuật quan trọng trong các bài toán điều khiển, bởi các thiết bị nhận được dữ liệu đầu ra và gửi dữ liệu đầu vào đồng loạt nội trong một vòng quét.
```
