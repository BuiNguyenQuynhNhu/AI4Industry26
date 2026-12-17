<!-- PAGE 57 | SOURCE page_057.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

chuyên môn ở các nước trong khu vực không nói tiếng Anh². Trong một số tài liệu tiếng Việt, các tác giả chọn từ “Phiên” bởi nó ngắn gọn và sát với từ nguyên bản tiếng Anh.

## Lớp ứng dụng (application layer)

Lớp ứng dụng là lớp trên cùng trong mô hình OSI, có chức năng cung cấp các dịch vụ cao cấp (trên cơ sở các giao thức cao cấp) cho người sử dụng và các chương trình ứng dụng. Ví dụ, có thể sắp xếp các dịch vụ và giao thức theo chuẩn MMS cũng như các dẫn xuất của nó sử dụng trong một số hệ thống bus trường thuộc lớp ứng dụng.

Các dịch vụ thuộc lớp ứng dụng hầu hết được thực hiện bằng phần mềm. Thành phần phần mềm này có thể được nhúng sẵn trong các linh kiện giao diện mạng, hoặc dạng động phần mềm điều khiển (drivers) có thể nạp lên khi cần thiết, và/hoặc một thư viện cho ngôn ngữ lập trình chuyên dụng hoặc ngôn ngữ lập trình phổ thông. Để có khả năng sử dụng dễ dàng trong một chương trình ứng dụng (ví dụ điều khiển cơ sở hoặc điều khiển giám sát), nhiều hệ thống cung cấp các dịch vụ này thông qua các khối chức năng (function block). Đối với các thiết bị trường thông minh, các khối chức năng này không chỉ đơn thuần mang tính chất của dịch vụ truyền thông, mà còn tích hợp cả một số chức năng xử lý thông tin, thậm chí cả điều khiển tại chỗ. Đây cũng chính là xu hướng mới trong việc chuẩn hóa lớp ứng dụng cho các hệ thống bus trường, hướng tới kiến trúc điều khiển phân tán triệt để.

## Lớp biểu diễn dữ liệu (presentation layer)

Trong một mạng truyền thông, ví dụ mạng máy tính, các trạm máy tính có thể có kiến trúc rất khác nhau, sử dụng các hệ điều hành khác nhau và vì vậy cách biểu diễn dữ liệu của chúng cũng có thể rất khác nhau. Sự khác nhau trong cách biểu diễn dữ liệu có thể là độ dài khác nhau cho một kiểu dữ liệu, hoặc cách sắp xếp các byte khác nhau trong một kiểu nhiều byte, hoặc sử dụng bảng mã ký tự khác nhau. Ví dụ, một số nguyên có kiểu integer có thể biểu diễn bằng 2 byte, 4 byte hoặc 8 byte, tùy theo thế hệ CPU, hệ điều hành và mô hình lập trình. Ngay cả một kiểu integer có chiều dài 2 byte cũng có hai cách sắp xếp thứ tự byte giá trị cao đứng trước hay đứng sau byte giá trị thấp. Một ví dụ khác là sự khác nhau trong

---
2 Ví dụ, một số tài liệu tiếng Đức sử dụng từ “Verbindungsschicht”, tức “Lớp nối”, mặc dù hoàn toàn có thể dịch từ-sang-từ là “Sitzungsschicht”.
