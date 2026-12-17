<!-- PAGE 158 | SOURCE page_158.png | ENGINE qwen_vl -->
# 4.1 PROFIBUS

Byte điều khiển khung (FC) dùng để phân biệt các kiểu bức điện, ví dụ bức điện gửi hay yêu cầu dữ liệu (Send and/or Request) cũng như xác nhận hay đáp ứng (Acknowledgement/Response). Bên cạnh đó, byte FC còn chứa thông tin về việc thực hiện hàm truyền, kiểm soát lưu thông để tránh việc mất mát hoặc gửidup dữ liệu cũng như thông tin kiểu trạm, trạng thái FDL.

PROFIBUS-FMS và -DP sử dụng phương thức truyền không đồng bộ, vì vậy việc đồng bộ hóa giữa bên gửi và bên nhận phải thực hiện với từng ký tự. Cụ thể, mỗi byte trong bức điện từ lớp 2 khi chuyển xuống lớp vật lý được xây dựng thành một ký tự UART dài 11 bit, trong đó một bit khởi đầu (Start bit), một bit chẵn lẻ (parity chẵn) và một bit kết thúc (Stop bit).

Dãy bit truyền đi 1 2 3 4 5 6 7 8 9 10 11

**Hình 4.4:** Ký tự khung UART sử dụng trong PROFIBUS

Vị trí bit trong ký tự UART được minh họa ở Hình 4.4. Bit 0 là Start bit (ST), các bit từ 1 đến 8 là dữ liệu (b1-b8), bit 9 là Parity bit (chẵn) và bit 10 là Stop bit (SP).

| Vị trí | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Tên bit | ST | b1 | b2 | b3 | b4 | b5 | b6 | b7 | b8 | P | SP |
| Mô tả | Start bit | Dữ liệu | Dữ liệu | Dữ liệu | Dữ liệu | Dữ liệu | Dữ liệu | Dữ liệu | Dữ liệu | Parity bit (chẵn) | Stop bit |

Việc thực hiện truyền tuần thủ theo các nguyên tắc sau đây:

*   Trạng thái bus rỗi tương ứng với mức tín hiệu của bit 1, tức mức tín hiệu thấp theo phương pháp mã hóa bit NRZ (0 ứng với mức cao).
*   Trước một khung yêu cầu (request_frame) cần một thời gian rỗi tối thiểu là 33 bit phục vụ mục đích đồng bộ hóa giữa hai bên gửi và nhận.
*   Không cho phép thời gian rỗi giữa các ký tự UART của một khung.
*   Với mỗi ký tự UART, bên nhận kiểm tra các bit khởi đầu, bit cuối và bit chẵn lẻ (parity chẵn). Với mỗi khung, bên nhận kiểm tra các byte SD, DA, SA, FCS, ED, LE/LeR (nếu có) cũng như thời gian rỗi trước mỗi khung yêu cầu. Nếu có lỗi, toàn bộ khung phải hủy bỏ.

Trong trường hợp gửi dữ liệu với xác nhận (SDA), bên nhận có thể dùng một ký tự duy nhất SC=E5H để xác nhận. Ký tự duy nhất SC này cũng được sử dụng để trả lời yêu cầu dữ liệu (SRD) trong trường hợp bên được yêu cầu không có dữ liệu đáp ứng.
