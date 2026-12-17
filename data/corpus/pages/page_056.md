<!-- PAGE 56 | SOURCE page_056.png | ENGINE qwen_vl -->
# Chương 2. Kiến trúc giao thức

## Mục 2.1. Giới thiệu về các lớp trong mô hình OSI

### Tiểu mục 2.1.1. Mô hình OSI

Hình 2.16: Mô hình qui chiếu ISO/OSI

![Hình 2.16](page_056.png)

Cần phải nhấn mạnh rằng, bản thân môi trường truyền thông và các chương trình ứng dụng không thuộc phạm vi đề cập của chuẩn OSI. Như vậy, các lớp ở đây chính là các lớp chức năng trong các thành phần giao diện mạng của một trạm thiết bị, bao gồm cả phần cứng ghép nối và phần mềm cơ sở. Các mũi tên nét chấm biểu thị quan hệ logic giữa các đối tác thuộc các lớp tương ứng, trong khi các mũi tên liền chỉ đường đi thực của dữ liệu.

Chức năng của các lớp được mô tả sơ lược dưới đây. Lưu ý, ở đây tên lớp năm (Session) được dịch sang “Kiểm soát nối” mặc dù không hoàn toàn chính xác về mặt từ ngữ, nhưng thể hiện rõ hơn về ý nghĩa của lớp này. Cách dịch theo nghĩa mà không theo từ này cũng phổ biến trong giới chuyên môn.

| Lớp | Tên tiếng Anh | Chức năng chính |
| :--- | :--- | :--- |
| 7 | Application | Giao tiếp với người dùng cuối và các ứng dụng. |
| 6 | Presentation | Dịch chuyển, mã hóa/giải mã dữ liệu. |
| 5 | Session | Quản lý phiên kết nối và trạng thái. |
| 4 | Transport | Đảm bảo giao tiếp đáng tin cậy hoặc không đáng tin cậy. |
| 3 | Network | Định tuyến gói tin qua nhiều mạng. |
| 2 | Data Link | Xử lý khung dữ liệu trên liên kết vật lý. |
| 1 | Physical | Truyền tín hiệu điện từ/sáng qua dây dẫn. |

### Tiểu mục 2.1.2. Các lớp trong mô hình OSI

Mô hình OSI chia giao tiếp mạng thành bảy lớp, mỗi lớp có chức năng riêng biệt và tương tác với các lớp khác thông qua các giao thức.

**Lớp Ứng dụng (Application):**
Đây là lớp tiếp xúc trực tiếp với người dùng cuối. Nó cung cấp các dịch vụ cho các ứng dụng như email, web browsing, và file transfer. Ví dụ: HTTP, FTP, SMTP.

**Lớp Biểu diễn (Presentation):**
Chịu trách nhiệm cho việc định dạng, mã hóa và giải mã dữ liệu. Nó đảm bảo rằng dữ liệu được hiểu bởi các hệ thống khác nhau. Ví dụ: Mã hóa, nén dữ liệu.

**Lớp Kiểm soát Nối (Session):**
Quản lý các phiên kết nối giữa hai bên. Nó thiết lập, duy trì và kết thúc các hội thoại.

**Lớp Vận chuyển (Transport):**
Đảm bảo giao tiếp đáng tin cậy giữa các ứng dụng. Nó cung cấp các dịch vụ như phân đoạn, kiểm tra lỗi và tái truyền. Ví dụ: TCP, UDP.

**Lớp Mạng (Network):**
Xử lý định tuyến và chuyển mạch gói tin. Nó quyết định đường đi tốt nhất để gửi dữ liệu từ nguồn đến đích.

**Lớp Liên kết Dữ liệu (Data Link):**
Xử lý việc truyền dữ liệu trên liên kết vật lý. Nó quản lý địa chỉ MAC và phát hiện lỗi khung dữ liệu.

**Lớp Vật lý (Physical):**
Định nghĩa các đặc tính vật lý của liên kết truyền thông, như mức điện áp, tốc độ truyền, và loại cáp sử dụng. Ví dụ: Ethernet, Wi-Fi.

### Tiểu mục 2.1.3. Quan hệ giữa các lớp

Các lớp trong mô hình OSI tương tác với nhau theo một cách thức chặt chẽ. Mỗi lớp sử dụng các dịch vụ của lớp bên dưới nó để thực hiện chức năng của mình và cung cấp các dịch vụ cho lớp bên trên nó.

*   **Lớp Ứng dụng** sử dụng các dịch vụ của Lớp Biểu diễn để xử lý dữ liệu.
*   **Lớp Biểu diễn** sử dụng các dịch vụ của Lớp Kiểm soát Nối để duy trì phiên kết nối.
*   **Lớp Kiểm soát Nối** sử dụng các dịch vụ của Lớp Vận chuyển để đảm bảo giao tiếp đáng tin cậy.
*   **Lớp Vận chuyển** sử dụng các dịch vụ của Lớp Mạng để định tuyến gói tin.
*   **Lớp Mạng** sử dụng các dịch vụ của Lớp Liên kết Dữ liệu để truyền dữ liệu trên liên kết vật lý.
*   **Lớp Liên kết Dữ liệu** sử dụng các dịch vụ của Lớp Vật lý để truyền tín hiệu.

### Tiểu mục 2.1.4. So sánh các mô hình giao thức

Mô hình OSI là một mô hình lý thuyết, trong khi mô hình TCP/IP là một mô hình thực tế được sử dụng rộng rãi. Dưới đây là bảng so sánh giữa hai mô hình:

| Đặc điểm | Mô hình OSI | Mô hình TCP/IP |
| :--- | :--- | :--- |
| Số lượng lớp | 7 lớp | 4 lớp |
| Tính chất | Lý thuyết, chi tiết | Thực tế, đơn giản hóa |
| Lớp Ứng dụng | Kết hợp 3 lớp đầu tiên của TCP/IP | Chỉ có 1 lớp |
| Lớp Biểu diễn | Có, độc lập | Không có, nằm trong Lớp Ứng dụng |
| Lớp Kiểm soát Nối | Có, độc lập | Không có, nằm trong Lớp Vận chuyển |
| Lớp Vận chuyển | Độc lập | Kết hợp với Lớp Mạng |
| Lớp Mạng | Độc lập | Kết hợp với Lớp Vận chuyển |
| Lớp Liên kết Dữ liệu | Độc lập | Có, tương đương với Lớp Mạng trong TCP/IP |
| Lớp Vật lý | Độc lập | Có, tương đương với Lớp Mạng trong TCP/IP |

### Tiểu mục 2.1.5. Ưu điểm và hạn chế của mô hình OSI

**Ưu điểm:**
*   Cung cấp một khung khổ lý thuyết vững chắc cho việc thiết kế các giao thức mạng.
*   Chia nhỏ các chức năng phức tạp của giao tiếp mạng thành các lớp đơn giản hơn.
*   Cho phép các nhà phát triển tập trung vào việc phát triển các giao thức cho từng lớp cụ thể.
*   Là một tiêu chuẩn quốc tế, được chấp nhận rộng rãi trên toàn thế giới.

**Hạn chế:**
*   Là một mô hình lý thuyết, chưa được sử dụng trực tiếp trong thực tế.
*   Quá chi tiết và phức tạp so với nhu cầu thực tế của các hệ thống mạng.
*   Một số chức năng của các lớp có thể được kết hợp lại với nhau trong thực tế.
