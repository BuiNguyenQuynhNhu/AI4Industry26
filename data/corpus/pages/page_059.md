<!-- PAGE 59 | SOURCE page_059.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Lớp vận chuyển (transport layer)

Bắt đầu bản chất của các ứng dụng cần trao đổi dữ liệu, điều cần thiết là dữ liệu phải được trao đổi một cách tin cậy. Khi một khối dữ liệu được chuyển đi thành từng gói, cần phải đảm bảo tất cả các gói đều đến đích và theo đúng trình tự chúng được chuyển đi. Chức năng của lớp vận chuyển là cung cấp các dịch vụ cho việc thực hiện vận chuyển dữ liệu giữa các chương trình ứng dụng một cách tin cậy, bao gồm cả trách nhiệm khác phục lỗi và điều khiển lưu thông. Nhờ vậy mà các lớp trên có thể thực hiện được các chức năng cao cấp mà không cần quan tâm tới cơ chế vận chuyển dữ liệu cụ thể.

Các nhiệm vụ cụ thể của lớp vận chuyển bao gồm:

*   Quản lý về tên hình thức cho các trạm sử dụng
*   Định vị các đối tác truyền thông qua tên hình thức và/hoặc địa chỉ
*   Xử lý lỗi và kiểm soát dòng thông tin, trong đó có cả việc lập lại quan hệ liên kết và thực hiện các thủ tục gửi lại dữ liệu khi cần thiết
*   Điều kênh các nguồn dữ liệu khác nhau
*   Đồng bộ hóa giữa các trạm đối tác.

Để thực hiện việc vận chuyển một cách hiệu quả, tin cậy, một dữ liệu cần chuyển đi có thể được chia thành nhiều đơn vị vận chuyển (data segment unit) có đánh số thứ tự kiểm soát trước khi bổ sung các thông tin kiểm soát lưu thông.

Do các đặc điểm riêng của mạng truyền thông công nghiệp, một số nhiệm vụ cụ thể của lớp vận chuyển trở nên không cần thiết, ví dụ việc điều kênh hoặc kiểm soát lưu thông. Một số chức năng còn lại được dồn lên kết hợp với lớp ứng dụng để tiện việc thực hiện và tạo điều kiện cho người sử dụng tự chọn phương án tối ưu hóa và nâng cao hiệu suất truyền thông.

## Lớp mạng (network layer)

Một hệ thống mạng điện rộng (ví dụ Internet hay mạng viễn thông) là sự liên kết của nhiều mạng tồn tại độc lập. Mỗi mạng này đều có một không gian địa chỉ và có một cách định địa chỉ riêng biệt, sử dụng công nghệ truyền thông khác nhau. Một bức điện đi từ đối tác A sang một đối tác B ở
