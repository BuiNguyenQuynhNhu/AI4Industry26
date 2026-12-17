<!-- PAGE 193 | SOURCE page_193.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## Bảng 4.5: Cấu trúc mã căn cước DeviceNet

| Các bit của mã căn cước | | | | | | | | | | | Khoảng giá trị | Nhóm thông báo |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **10** | **9** | **8** | **7** | **6** | **5** | **4** | **3** | **2** | **1** | **0** | | |
| 0 | ID thông báo | MAC ID nguồn | | | | | | | | 000 - 3FF | Nhóm 1 |
| 1 | 0 | MAC ID | | | | | | ID thông báo | | 400 - 5FF | Nhóm 2 |
| 1 | 1 | ID thông báo | MAC ID nguồn | | | | | | | 600 - 7BF | Nhóm 3 |
| 1 | 1 | 1 | 1 | 1 | 1 | | | ID thông báo | | 70C - 7EF | Nhóm 4 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | x | x | x | x | 7F0 - 7FF | Không hợp lệ |

### 4.3.5 Dịch vụ thông báo

DeviceNet phân biệt hai kiểu thông báo là thông báo rõ ràng (*Explicit Messaging*) và thông báo vào/ra (*I/O-Messaging*). Đối với kiểu thông báo rõ ràng, một thông báo mang địa chỉ đầy đủ của thuộc tính cần truy cập hoặc dịch vụ cần gọi (xem mô hình đối tượng và mô hình địa chỉ). Đây là kiểu giao tiếp có yêu cầu và đáp ứng. Còn các thông báo vào/ra chỉ mang dữ liệu, được tự động gửi đi chứ không nhất thiết phải có yêu cầu.

Vệc trao đổi các thông báo vào/ra thường được thực hiện trong cấu hình giao tiếp chủ/tớ, với các phương pháp như sau:

*   **Polling (Hỏi tuần tự):** Trạm chủ (còn được gọi với cái tên thông dụng là bộ quét, *scanner*) gửi dữ liệu đầu ra tới từng thiết bị riêng biệt chờ đáp ứng dữ liệu đầu vào từ thiết bị này. Phương pháp này tuy có hiệu suất không cao, nhưng dễ kiểm soát và tin cậy.
*   **Strobing (Quét đồng loạt):** Bộ quét (trạm chủ) gửi đồng loạt một thông báo lệnh ngắn (*Bit-Strobe*), các thiết bị liên quan cần đáp lại bằng dữ liệu đầu vào của chúng. Thứ tự các thông báo đáp ứng gửi lại bộ quét thuộc mức ưu tiên của thông báo hoặc của trạm. Phương pháp này có hiệu suất cao với các thiết bị không có đầu ra (ví dụ các cảm biến). Polling và Strobing là hai phương pháp được dùng nhiều nhất.
*   **Cyclic (Tuần hoàn):** Các thiết bị được đặt cấu hình để tự động gửi thông báo dữ liệu một cách định kỳ. Hình thức này đôi khi được gọi là "nhập tim" và được sử dụng kết hợp với cơ chế Change of State (xem dưới đây) để chỉ thị rằng một thiết bị vẫn hoạt động bình thường.
