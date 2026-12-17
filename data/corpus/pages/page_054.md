<!-- PAGE 54 | SOURCE page_054.png | ENGINE qwen_vl -->
# Chương 2 Kiến trúc giao thức

## 2.4.4 Kiến trúc giao thức OSI

Trên thực tế, khó có thể xây dựng được một mô hình chi tiết thống nhất về chuẩn giao thức và dịch vụ cho tất cả các hệ thống truyền thông, nhất là khi các hệ thống rất đa dạng và tồn tại độc lập. Chính vì vậy, năm 1983 tổ chức chuẩn hoá quốc tế ISO đã đưa ra chuẩn ISO 7498 với mô hình qui chiếu OSI (Open System Interconnection - Reference Model), nhằm hỗ trợ xây dựng các hệ thống truyền thông có khả năng tương tác.

Lưu ý rằng, ISO/OSI hoàn toàn không phải là một chuẩn thống nhất về giao thức, cũng không phải là một chuẩn chi tiết về dịch vụ truyền thông.

### Hình 2.15: Xử lý giao thức theo mô hình lớp

| Ký hiệu | Ý nghĩa |
| :--- | :--- |
| PDU | Protocol Data Unit - Khối dữ liệu giao thức |
| SDU | Service Data Unit - Khối dữ liệu dịch vụ |
| PCI | Protocol Control Information - Thông tin điều khiển giao thức |

[FIGURE:p215_f1 | img:page_054.png]
