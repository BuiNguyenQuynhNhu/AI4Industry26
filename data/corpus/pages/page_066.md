<!-- PAGE 66 | SOURCE page_066.png | ENGINE qwen_vl -->
# Chương 2. Kiến trúc giao thức

## Mục 2.4. Các giao thức MMS

### Tiểu mục 2.4.1. Giới thiệu về MMS

Ứng dụng trong nhiều hệ thống bus trường. Một số ví dụ như FMS (Fieldbus Message Specification) của PROFIBUS, PMS (Peripheral Message Specification) của INTERBUS, MPS (Manufacturing Periodic/aperiodic Services) của WorldFIP và RAC (Remote Access Control) của Bitbus đều là các tập con các dịch vụ MMS.

Các dịch vụ được định nghĩa trong MMS có tính chất thông dụng và đa dạng, có thể thích hợp với rất nhiều loại thiết bị, nhiều ứng dụng và ngành công nghiệp khác nhau. Ví dụ, dịch vụ Read cho phép một chương trình ứng dụng hoặc một thiết bị đọc một hoặc nhiều biến một lúc từ một chương trình ứng dụng hoặc một thiết bị khác. Bắt kể một thiết bị là PLC hay robot, một chương trình điều khiển tự động hay chương trình điều khiển giám sát, các dịch vụ và thông báo MMS đều như nhau.

Về cơ bản, MMS định nghĩa:

*   Hơn 80 dịch vụ truyền thông thông dụng cho các hệ thống bus, trong đó có kiểm soát đường nối, truy nhập biến, điều khiển sự kiện, cài đặt và can thiệp chương trình
*   Một giao thức qui định cấu trúc dữ liệu cho việc chuyển giao tham số của các dịch vụ
*   Mô hình một số đối tượng "ảo", đại diện cho các đối tượng vật lý (máy móc, robot,..)
*   Một cơ chế Client/Server trong quan hệ giữa các đối tác truyền thông.

Chẩn ISO/IEC 9506 bao gồm hai phần cốt lõi sau:

*   **Phần 1:** Đặc tả dịch vụ, định nghĩa mô hình thiết bị sản xuất ảo (VMD - Virtual Manufacturing Device), các dịch vụ trao đổi giữa các nút mạng, các thuộc tính cũng như tham số tương ứng với VMD và các dịch vụ.
*   **Phần 2:** Đặc tả giao thức, định nghĩa trình tự các thông báo được gửi đi trong mạng, cấu trúc và kiểu mã hóa các thông báo, tương tác giữa MMS với các lớp khác trong mô hình OSI. MMS sử dụng chuẩn lớp biểu diễn dữ liệu ASN.1 (Abstract Notation Number One - ISO 8824) để đặc tả cấu trúc các thông báo.

Ngoài ra, bốn phần phụ tiếp theo - được gọi là các chuẩn đi kèm (Companion Standard) - mở rộng phần cốt lõi nhằm thích ứng cho các lĩnh vực ứng dụng điều khiển khác nhau như Robot Control (phần 3),
