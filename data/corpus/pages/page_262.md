<!-- PAGE 262 | SOURCE page_262.png | ENGINE qwen_vl -->
# Chương 5.3 Một số chuẩn phần mềm tích hợp hệ thống

## Mục 5.3.1 Mô hình giao tiếp mạng theo IEC 61131

thông tin cấu hình. Dữ liệu trạng thái cũng không cung cấp thông tin về quá trình được điều khiển cũng như chương trình ứng dụng trên PLC.

![Hình 5.1: Mô hình giao tiếp mạng theo IEC 61131](img/page_247.png)

Các dịch vụ được liệt kê trong Bảng 5.1 dưới đây. Tuy nhiên, một PLC không bắt buộc phải cung cấp tất cả các dịch vụ này. Tên các khối chức năng hoặc hàm tương ứng được liệt kê trong Bảng 5.2.

### Bảng 5.1: Các dịch vụ giao tiếp cho PLC

| STT | Các dịch vụ giao tiếp cho PLC | PLC yêu cầu | PLC đáp ứng | Khối chức năng có sẵn |
| :--- | :--- | :---: | :---: | :---: |
| 1 | Kiểm tra thiết bị | X | X | X |
| 2 | Thu thập dữ liệu | X | X | X |
| 3 | Điều khiển | X | X | X |
| 4 | Đồng bộ hóa giữa các chương trình ứng dụng | X | X | X |
| 5 | Báo động | X | 0 | X |
| 6 | Thực hiện chương trình và điều khiển vào/ra | 0 | X | 0 |
| 7 | Truyền nạp chương trình ứng dụng | 0 | X | 0 |
| 8 | Quản lý nối | X | X | X |

[FIGURE:p247_f1 | img/page_247.png]
**Mô tả:** Sơ đồ khối mô tả kiến trúc giao tiếp mạng dựa trên chuẩn IEC 61131.
*   **Cấu trúc:** Hệ thống bao gồm một máy tính DKGS (Client), một hệ thống mạng truyền thông trung tâm, và hai thiết bị PLC (PLC1, PLC2) kết nối với máy móc hoặc quá trình kỹ thuật.
*   **Vai trò:** Máy tính DKGS đóng vai trò Client. PLC1 và PLC2 cũng hoạt động như Client, đồng thời PLC2 còn đóng vai trò Server. Các thiết bị khác có giao tiếp với PLC cũng là Client.
*   **Kết nối:** Tất cả các thành phần đều liên kết qua "Hệ thống mạng truyền thông".

[FIGURE:p247_f2 | img/page_247.png]
**Mô tả:** Bảng liệt kê 8 dịch vụ giao tiếp tiêu chuẩn cho PLC.
*   **Cột STT:** Số thứ tự từ 1 đến 8.
*   **Dịch vụ:** Bao gồm kiểm tra thiết bị, thu thập dữ liệu, điều khiển, đồng bộ hóa, báo động, thực thi chương trình, truyền nạp chương trình và quản lý nối.
*   **Trạng thái:** Sử dụng ký hiệu 'X' để chỉ dịch vụ được yêu cầu/có sẵn và '0' để chỉ không cần/thiếu. Ví dụ, dịch vụ "Thực hiện chương trình" chỉ có ở PLC đáp ứng nhưng không yêu cầu từ bên ngoài.
