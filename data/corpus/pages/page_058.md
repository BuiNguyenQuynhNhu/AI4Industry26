<!-- PAGE 58 | SOURCE page_058.png | ENGINE qwen_vl -->
# Chương 2 Kiến trúc giao thức

## Mục 2.1 Giới thiệu về các lớp trong mô hình OSI

### Tiểu mục 2.1.1 Chức năng của các lớp

Chức năng của lớp biểu diễn dữ liệu là chuyển đổi các dạng biểu diễn dữ liệu khác nhau về cú pháp thành một dạng chuẩn, nhằm tạo điều kiện cho các đối tác truyền thông có thể hiểu được nhau mặc dù chúng sử dụng các kiểu dữ liệu khác nhau. Nói một cách khác, lớp biểu diễn dữ liệu giải phóng sự phụ thuộc của lớp ứng dụng vào các phương pháp biểu diễn dữ liệu khác nhau. Ngoài ra, lớp này còn có thể cung cấp một số dịch vụ bảo mật dữ liệu, ví dụ qua phương pháp sử dụng mã khóa.

Nếu như cách biểu diễn dữ liệu được thống nhất, chuẩn hóa thì chức năng này không nhất thiết phải tách riêng thành một lớp độc lập, mà có thể kết hợp thực hiện trên lớp ứng dụng để đơn giản hóa và nâng cao hiệu suất của việc xử lý giao thức. Đây chính là một đặc trưng trong các hệ thống bus trường.

### Tiểu mục 2.1.2 Lớp kiểm soát nối (Session layer)

Một quá trình truyền thông, ví dụ trao đổi dữ liệu giữa hai chương trình ứng dụng thuộc hai nút mạng, thường được tiến hành thành nhiều giai đoạn. Cũng như việc giao tiếp giữa hai người cần có việc tổ chức mối quan hệ, giữa hai đối tác truyền thông cần có sự hỗ trợ tổ chức mối liên kết. Lớp kiểm soát nối có chức năng kiểm soát mối liên kết truyền thông giữa các chương trình ứng dụng, bao gồm các việc tạo lập, quản lý và kết thúc các đường nối giữa các ứng dụng đối tác. Cần phải nhắc lại rằng, mối liên kết giữa các chương trình ứng dụng mang tính chất logic; thông qua một môi liên kết vật lý (giữa hai trạm, giữa hai nút mạng) có thể tồn tại song song nhiều đường nối logic. Thông thường, kiểm soát nối thuộc chức năng của hệ điều hành. Để thực hiện các đường nối giữa hai ứng dụng đối tác, hệ điều hành có thể tạo các quá trình tính toán song song (cạnh tranh). Như vậy, nhiệm vụ đồng bộ hóa các quá trình tính toán này đối với việc sử dụng chung một giao diện mạng cũng thuộc chức năng của lớp kiểm soát nối. Chính vì thế, lớp này còn có tên là lớp đồng bộ hóa.

Trong các hệ thống bus trường, quan hệ nối giữa các chương trình ứng dụng được xác định sẵn (quan hệ tĩnh) nên lớp kiểm soát nối không đóng vai trò gì đáng kể. Đối với một số hệ thống khác, chức năng của lớp này
