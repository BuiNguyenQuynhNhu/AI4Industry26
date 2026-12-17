<!-- PAGE 94 | SOURCE page_094.png | ENGINE qwen_vl -->
# Chương 2.7 Mã hóa bit

Phương pháp RZ (Return to Zero) cũng mã hóa bit 0 và 1 với hai mức tín hiệu khác nhau giống như ở NRZ. Tuy nhiên, như cái tên của nó hàm ý, mức tín hiệu cao chỉ tồn tại trong nửa đầu của chu kỳ bit T, sau đó quay trở lại 0. Tần số cao nhất của tín hiệu chính bằng tần số nhịp bus. Giống như NRZ, tín hiệu mã RZ không mang thông tin đồng bộ hóa, không có khả năng đồng tái nguồn.

## 2.7.3 Mã Manchester

Mã Manchester và các dạng dẫn xuất của nó không những được sử dụng rất rộng rãi trong truyền thông công nghiệp, mà còn phổ biến trong các hệ thống truyền dữ liệu khác. Thực chất, đây là một trong các phương pháp điều chế pha xung, tham số thông tin được thể hiện qua các sườn xung. Bit 1 được mã hóa bằng sườn lên, bit 0 bằng sườn xuống của xung ở giữa chu kỳ bit T, hoặc ngược lại (Manchester-II).

Như thấy rõ trên Hình 2.28, đặc điểm của tín hiệu là có tần số tương đương với tần số nhịp bus, các xung của nó có thể sử dụng trong việc đồng bộ hóa giữa bên gửi và bên nhận. Sử dụng tín hiệu lưỡng cực, dòng một chiều sẽ bị triệt tiêu. Do đó phương pháp này thích hợp với các ứng dụng đòi hỏi khả năng đồng tái nguồn. Một điểm đáng chú ý nữa là do sử dụng sườn xung, mã Manchester rất bền vững đối với nhiều bên ngoài. Nhưng ngược lại, nhiễu xạ của tín hiệu cũng tương đối lớn bởi tần số cao.

[FIGURE:p28_f1 | img:page_094.png]
**Hình 2.28:** Mã hóa bit Manchester-II và AFP

### Tiểu mục 2.7.3.1 Manchester-II

Manchester-II là một dạng dẫn xuất của mã Manchester, trong đó sự thay đổi trạng thái logic xảy ra ở giữa mỗi chu kỳ bit. Bit 1 được mã hóa bằng sườn lên, bit 0 bằng sườn xuống của xung ở giữa chu kỳ bit T.

[FIGURE:p28_f2 | img:page_094.png]

### Tiểu mục 2.7.3.2 AFP

AFP (Alternate Flanked Pulse - xung sườn xoay chiều) là một phương pháp điều chế vị trí xung. Trong phương pháp này, sự thay đổi trạng thái logic được đánh dấu bằng một xung có cực thay đổi luân phiên (xung sườn xoay chiều). Có thể sắp xếp AFP thuộc nhóm các phương pháp điều chế vị trí xung. Ví dụ, thay đổi từ bit 0 sang 1 được mã hóa bằng một xung sườn lên, từ 1 sang 0 bằng một xung sườn xuống (hoặc có thể ngược lại).

[FIGURE:p28_f3 | img:page_094.png]
