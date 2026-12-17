<!-- PAGE 127 | SOURCE page_127.png | ENGINE qwen_vl -->
# Chương 3: Các thành phần hệ thống mạng

## 3.2 Giao diện mạng

Giao diện mạng là một thành phần ghép nối phần chính của một thiết bị với môi trường truyền thông, trong đó cả phần cứng và phần mềm đều có vai trò nhất định. Thực chất, các thành phần giao diện mạng chính là cốt lõi của một hệ thống truyền thông. Một thành phần giao diện mạng có thể được thực hiện độc lập, hoặc tích hợp với thiết bị. Card giao diện mạng cho máy tính cá nhân, module xử lý truyền thông cho PLC hoặc module giao diện mạng cho các thiết bị vào/ra phân tán là một vài ví dụ cho các thành phần giao diện mạng độc lập. Không kể máy tính cá nhân thì đa số các nhà sản xuất cũng cung cấp các họ thiết bị có tích hợp giao diện mạng. Ví dụ, để hỗ trợ cấu trúc ghép nối vào ra phân tán, rất nhiều loại PLC được tích hợp giao diện bus trường (PROFIBUS-DP, DeviceNet,...) sẵn trong CPU. Các hình thức thực hiện phần cứng giao diện mạng của các thiết bị cụ thể (PC, PLC, I/O,...) được giới thiệu chi tiết dưới đây. Chi tiết về các thành phần phần mềm giao diện mạng sẽ được trình bày trong mục 3.3.

### 3.2.1 Cấu trúc giao diện mạng

Một giao diện mạng bao gồm các thành phần xử lý giao thức truyền thông (phần cứng và phần mềm) và các thành phần thích ứng cho thiết bị được nối mạng. Hình 3.10 mô tả phạm vi thực hiện chức năng có thể thực hiện được do các thành phần giao diện mạng đối chiếu với mô hình OSI.

Lưu ý rằng, nhiều khi ta không thể định nghĩa ranh giới rõ ràng giữa phần cứng và phần mềm. Phạm vi chức năng của các thành phần này có thể giao nhau. Phần cứng thực hiện chức năng của lớp vật lý và có thể một phần hoặc toàn bộ chức năng của các lớp liên kết dữ liệu và lớp mạng. Phạm vi chức năng của phần mềm là xử lý giao thức, có thể từ lớp liên kết dữ liệu cho tới lớp ứng dụng. Tuy nhiên, vì các lý do về tính năng thời gian trong vấn đề tạo xung nhịp, đồng bộ nhịp, trích mẫu tín hiệu và mã hóa bit, lớp vật lý bắt buộc phải do các vi mạch cứng đảm nhiệm. Phần mềm có thể thực hiện dưới dạng phần mềm (firmware) đổ cứng trong vi xử lý, phần mềm giao thức tích hợp trong hệ điều hành (hiểu với nghĩa rộng) hoặc dưới dạng các hàm thư viện được gọi trong chương trình ứng dụng.

[FIGURE:p3_10_f1 | img:page_127.png]
**Hình 3.10:** Phạm vi thực hiện chức năng của các thành phần giao diện mạng đối chiếu với mô hình OSI.

| Lớp OSI | Chức năng chính | Thành phần thực hiện | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Lớp Ứng dụng** | Cung cấp dịch vụ cho người dùng | Phần mềm | Xử lý giao thức cao cấp |
| **Lớp Biểu diễn** | Định dạng dữ liệu, mã hóa | Phần mềm | Có thể nằm trong firmware |
| **Lớp Mạng** | Định tuyến, chuyển mạch gói | Phần cứng/Phần mềm | Xử lý logic mạng |
| **Lớp Liên kết dữ liệu** | Điều khiển luồng, kiểm soát lỗi | Phần cứng/Phần mềm | Xử lý bit stream |
| **Lớp Vật lý** | Truyền dẫn tín hiệu điện/từ | Vi mạch cứng | Bắt buộc phải do phần cứng đảm nhiệm |

*   **Lớp Ứng dụng:** Tương tác trực tiếp với người dùng hoặc ứng dụng.
*   **Lớp Biểu diễn:** Xử lý mã hóa/giải mã, nén/bán nén.
*   **Lớp Mạng:** Xử lý địa chỉ mạng, định tuyến, chuyển mạch.
*   **Lớp Liên kết dữ liệu:** Quản lý khung dữ liệu (frame), kiểm soát lỗi, điều khiển luồng.
*   **Lớp Vật lý:** Xử lý tín hiệu nhị phân (bit), điều chế, giải điều chế, quản lý đường truyền vật lý.
