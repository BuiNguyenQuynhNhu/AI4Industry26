<!-- PAGE 200 | SOURCE page_200.png | ENGINE qwen_vl -->
# 4.4 Modbus

như tốc độ truyền, parity chẵn/lẻ, v.v... Chế độ truyền cũng như các tham số phải giống nhau đối với tất cả các thành viên của một mạng Modbus.

## Chế độ ASCII

Khi các thiết bị trong một mạng Modbus chuẩn giao tiếp với chế độ ASCII (American Standard Code for Information Interchange), mỗi byte trong thông báo được gửi thành hai ký tự ASCII 7 bit, trong đó mỗi ký tự biểu diễn một chữ số hex. Ưu điểm của chế độ truyền này là nó cho phép một khoảng thời gian trống tối đa một giây giữa hai ký tự mà không gây ra lỗi. Cấu trúc một ký tự khung gửi đi được thể hiện như sau:

| Start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | P | Stop |
| :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :---: |
| *Startbit* | | | | | | | | *Parity* | *Stopbit* |

Mỗi ký tự khung bao gồm

*   1 bit khởi đầu (Startbit)
*   7 bit biểu diễn một chữ số hex của byte cần gửi dưới dạng ký tự ASCII (0-9 và A-F), trong đó bit thấp nhất được gửi đi trước
*   1 bit parity chẵn/lẻ, nếu sử dụng parity
*   1 bit kết thúc (Stopbit) nếu sử dụng parity hoặc 2 bit kết thúc nếu không sử dụng parity

## Chế độ RTU

Khi các thiết bị trong một mạng Modbus chuẩn được đặt chế độ RTU (Remote Terminal Unit), mỗi byte trong thông báo được gửi thành một ký tự 8 bit. Ưu điểm chính của chế độ truyền này so với chế độ ASCII là hiệu suất cao hơn. Tuy nhiên, mỗi thông báo phải được truyền thành một dòng liên tục. Cấu trúc một ký tự khung gửi đi được thể hiện như sau:

| Start | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | P | Stop |
| :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :---: |
| *start bit* | | | | | | | | | *parity* | *stop bit* |

Mỗi ký tự khung bao gồm

*   1 bit khởi đầu (*start bit*)
*   8 bit của byte thông báo cần gửi, trong đó bit thấp nhất được gửi đi trước
*   1 bit parity chẵn/lẻ nếu sử dụng parity và
*   1 bit kết thúc (*stop bit*) nếu sử dụng parity hoặc 2 bit kết thúc nếu không sử dụng parity.
