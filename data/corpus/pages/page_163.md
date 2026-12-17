<!-- PAGE 163 | SOURCE page_163.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.1. Quan hệ giao tiếp

### Hình 4.6: Các kiểu quan hệ giao tiếp PROFIBUS

![Quan hệ giao tiếp](page_148.png)

Mỗi CR phải được người sử dụng định nghĩa trong quá trình thực hiện dự án, trước khi mạng đưa vào hoạt động. Tất cả các CR của một thành viên cần được đưa vào một danh sách quan hệ giao tiếp (communication relationship list, CRL). Trước khi hai đối tác thực hiện truyền thông chúng phải tạo một kênh tương ứng. Khi đó các thông số định nghĩa trong CR sẽ được hai bên kiểm tra để khẳng định tính tương thích.

### Dịch vụ truyền thông

Với mục đích hỗ trợ nhiều thể loại ứng dụng mạng khác nhau, PROFIBUS-FMS chuẩn hóa một loạt các dịch vụ, có thể chia thành hai phạm trù là các dịch vụ ứng dụng và các dịch vụ quản trị. Các hàm dịch vụ được mô tả tóm tắt trong bảng 4.4.

Các dịch vụ ứng dụng bao gồm:

*   **Variable Access:** Truy nhập dữ liệu
*   **Program Invocation:** Đối tượng chương trình, liên kết các domain thành một chương trình và kiểm soát các hoạt động của chương trình
*   **Domain Management:** Quản lý miền nhớ, truyền nạp và quản lý các vùng nhớ có liên kết logic
*   **Event Management:** Hỗ trợ xử lý sự kiện (kiểm soát bởi các chương trình ứng dụng).
