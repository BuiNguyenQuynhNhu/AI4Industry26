<!-- PAGE 223 | SOURCE page_223.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.6.4 Bus AS-i

### Hình 4.29: Cấu trúc bức điện AS-i

Giữa lời gọi của trạm chủ và trả lời của trạm tớ cần một khoảng thời gian nghỉ dài từ 3-8 thời gian bit. Bit điều khiển trong phần đầu lời gọi của trạm chủ ký hiệu loại thông báo dữ liệu, tham số, địa chỉ hoặc lệnh gọi. AS-i phân biệt 9 loại lệnh gọi, như được minh họa trên Hình 4.30.

| Thao tác | Bit điều khiển | Địa chỉ trạm tớ | Thông tin cho trạm tớ | Thông tin trả lời |
| :--- | :--- | :--- | :--- | :--- |
| Trao đổi dữ liệu | 0 0 | A4 A3 A2 A1 A0 | 0 D3 D2 D1 D0 P 1 | - |
| Đặt tham số | 0 0 | A4 A3 A2 A1 A0 | 0 P3 P2 P1 P0 P 1 | - |
| Đặt địa chỉ | 0 0 | 0 0 0 0 0 0 | A4 A3 A2 A1 A0 P 1 | - |
| Reset trạm tớ | 0 1 | A4 A3 A2 A1 A0 | 1 1 1 0 0 P 1 | - |
| Xóa địa chỉ mặc định | 0 1 | A4 A3 A2 A1 A0 | 0 0 0 0 0 P 1 | - |
| Đọc cấu hình vào/ra | 0 1 | A4 A3 A2 A1 A0 | 1 0 0 0 0 P 1 | - |
| Đọc mã căn cước | 0 1 | A4 A3 A2 A1 A0 | 1 0 0 0 1 P 1 | - |
| Đọc trạng thái | 0 1 | A4 A3 A2 A1 A0 | 1 1 1 0 0 P 1 | - |
| Đọc và xóa trạng thái | 0 1 | A4 A3 A2 A1 A0 | 1 1 1 1 1 P 1 | - |

**Hình 4.30:** Cấu trúc các lệnh gọi từ trạm chủ AS-i

### 4.6.5 Mã hóa bit

Như trong phần 2.7 đã đề cập, trong việc lựa chọn một phương pháp mã hóa bit cần chú ý một số yếu tố liên quan tới lĩnh vực ứng dụng cụ thể như khả năng đồng tài nguồn, dải tần tín hiệu mang, thông tin đồng bộ nhịp và khả năng phối hợp kiểm lỗi. Trong khi cáp hai dây sử dụng cho AS-1 có đặc tính suy giảm mạnh theo tần số tăng, cũng như độ bức xạ nhiều trong môi trường công nghiệp cần phải giảm thiểu thì việc hạn chế dải tần của tín hiệu đóng vai trò đặc biệt quan trọng. Bên cạnh đó, do yêu
