<!-- PAGE 108 | SOURCE page_108.png | ENGINE qwen_vl -->
# 2.8 Kỹ thuật truyền dẫn

phải giảm tốc độ truyền thông, vì các trạm có trở kháng lớn sẽ hoạt động chậm hơn.

## Hình 2.40: Qui định trạng thái logic của tín hiệu RS-485

![Hình 2.40](page_108.png)

Giới hạn 32 tải đơn vị xuất phát từ đặc tính kỹ thuật của hệ thống truyền thông nhiều điểm. Các tải được mắc song song và vì thế việc tăng tải sẽ làm suy giảm tín hiệu vượt quá mức cho phép. Theo qui định chuẩn, một bộ kích thích tín hiệu phải đảm bảo dòng tổng cộng 60mA vừa đủ để cung cấp cho:

* Hai trở đầu cuối mắc song song tương ứng tải $60\Omega$ ($120\Omega$ tại mỗi đầu) với điện áp tối thiểu 1,5V, tạo dòng tương đương với 25mA
* 32 tải đơn vị mắc song song với dòng 1mA qua mỗi tải (trường hợp xấu nhất), tạo dòng tương đương với 32mA.

![Hình 2.41](page_108.png)

## Hình 2.41: Định nghĩa một tải đơn vị
