<!-- PAGE 10 | SOURCE page_010.png | ENGINE qwen_vl -->
# Chương 4.5 INTERBUS

## 4.5.1 Kiến trúc giao thức

INTERBUS là một hệ thống truyền thông công nghiệp được phát triển bởi công ty Siemens AG. Hệ thống này sử dụng kiến trúc giao thức dựa trên mô hình Client/Server, trong đó các thiết bị được chia thành hai vai trò chính: Master (chủ) và Slave (tụ).

**Mô hình hoạt động:**
*   **Master:** Là thiết bị điều khiển, thường là PLC hoặc PC, chịu trách nhiệm khởi tạo giao tiếp, đọc/giữ dữ liệu từ các Slave và thực hiện các tác vụ xử lý logic.
*   **Slave:** Là các thiết bị cảm biến, chấp hành, bộ chuyển đổi tín hiệu, v.v., chờ lệnh từ Master để thực hiện nhiệm vụ của mình. Giao tiếp giữa Master và Slave diễn ra theo chu kỳ thời gian xác định.

**Các thành phần chính trong kiến trúc:**
1.  **Giao diện người dùng (User Interface):** Cho phép lập trình viên cấu hình và giám sát hệ thống.
2.  **Lớp ứng dụng (Application Layer):** Xử lý các yêu cầu từ người dùng, bao gồm việc quản lý cấu hình mạng, định danh thiết bị và phân bổ tài nguyên.
3.  **Lớp giao tiếp (Communication Layer):** Quản lý việc thiết lập kết nối, trao đổi dữ liệu và đảm bảo tính liên tục của luồng dữ liệu.
4.  **Lớp vật lý (Physical Layer):** Định nghĩa các đặc tính điện của đường truyền, bao gồm loại cáp, mức điện áp và tốc độ truyền dẫn.

**Ưu điểm của kiến trúc INTERBUS:**
*   **Tính tương thích cao:** Có thể kết nối với nhiều loại thiết bị khác nhau chỉ cần tuân thủ chuẩn giao thức.
*   **Khả năng mở rộng:** Dễ dàng thêm các thiết bị mới vào hệ thống mà không làm ảnh hưởng đến các thiết bị đã tồn tại.
*   **Độ tin cậy cao:** Sử dụng cơ chế kiểm soát lỗi và sửa chữa dữ liệu, đảm bảo tính chính xác của thông tin truyền tải.
*   **Hỗ trợ đa dạng:** Hỗ trợ cả truyền dẫn dây đôi và không dây, phù hợp cho nhiều môi trường ứng dụng khác nhau.

## 4.5.2 Cấu trúc mạng và kỹ thuật truyền dẫn

### 4.5.2.1 Các loại đường truyền

INTERBUS hỗ trợ ba loại đường truyền chính:
1.  **Dây đôi xoắn (Twisted Pair):** Sử dụng cặp dây xoắn đôi, thường là loại CAT3 hoặc CAT5. Đây là loại phổ biến nhất do chi phí thấp và dễ lắp đặt.
2.  **Cáp đồng trục (Coaxial Cable):** Sử dụng cáp đồng trục, có khả năng chống nhiễu tốt hơn so với dây xoắn đôi. Thường được sử dụng trong các môi trường công nghiệp khắc nghiệt.
3.  **Sợi quang (Fiber Optic):** Sử dụng sợi quang học, có băng thông lớn và khả năng chống nhiễu điện từ rất tốt. Phù hợp cho các hệ thống yêu cầu tốc độ truyền dẫn cao và khoảng cách xa.

### 4.5.2.2 Kỹ thuật truyền dẫn

INTERBUS sử dụng kỹ thuật truyền dẫn bán song phương (Half-duplex), tức là tại một thời điểm chỉ có một hướng truyền dẫn duy nhất. Điều này giúp giảm thiểu xung đột và tăng độ ổn định của hệ thống.

**Cơ chế truyền dẫn:**
*   Khi Master muốn gửi dữ liệu, nó sẽ kích hoạt tín hiệu "Request" để yêu cầu quyền truy cập đường truyền.
*   Nếu đường truyền đang trống, Master sẽ bắt đầu truyền dữ liệu.
*   Sau khi hoàn tất việc truyền dữ liệu, Master sẽ gửi tín hiệu "Release" để giải phóng đường truyền.
*   Trong quá trình truyền, nếu có lỗi xảy ra, hệ thống sẽ tự động phát hiện và yêu cầu lại việc truyền dữ liệu.

**Tốc độ truyền dẫn:**
*   Tốc độ truyền dẫn của INTERBUS phụ thuộc vào loại đường truyền được sử dụng.
*   Với dây xoắn đôi, tốc độ truyền dẫn tối đa là 1 Mbps.
*   Với cáp đồng trục, tốc độ truyền dẫn tối đa là 2 Mbps.
*   Với sợi quang, tốc độ truyền dẫn có thể đạt đến 10 Mbps.

## 4.5.2.3 Cấu trúc mạng

INTERBUS hỗ trợ các cấu trúc mạng linh hoạt, bao gồm:
*   **Mạng điểm-to-mạch (Point-to-Line):** Một Master kết nối với nhiều Slave qua một đường truyền chung.
*   **Mạng điểm-to-mạch (Point-to-Point):** Một Master kết nối trực tiếp với một Slave.
*   **Mạng sao (Star):** Nhiều Master và Slave kết nối vào một trung tâm phân phối (Hub).
*   **Mạng vòng (Ring):** Các thiết bị được kết nối theo dạng vòng kín, mỗi thiết bị đều có thể truyền dữ liệu theo hai chiều.

**Yêu cầu về cấu trúc mạng:**
*   Số lượng Master và Slave trong một mạng không vượt quá giới hạn được quy định bởi nhà sản xuất.
*   Khoảng cách giữa các thiết bị phải nằm trong phạm vi cho phép của loại đường truyền được sử dụng.
*   Hệ thống phải đảm bảo tính đồng bộ giữa các thiết bị để tránh xung đột và sai lệch dữ liệu.

## 4.5.2.4 Các tham số cấu hình

Để tối ưu hóa hiệu suất của hệ thống, người dùng cần cấu hình các tham số sau:
*   **ID thiết bị:** Mỗi thiết bị phải có một ID duy nhất để nhận diện.
*   **Tần số quét:** Thời gian giữa hai lần quét liên tiếp của các Slave.
*   **Thời gian chết (Dead Time):** Thời gian chờ trước khi bắt đầu quá trình truyền dữ liệu.
*   **Kích thước khung dữ liệu:** Độ dài của từng khung dữ liệu được truyền đi.
*   **Loại đường truyền:** Chọn loại đường truyền phù hợp với môi trường sử dụng.

**Lưu ý:** Việc cấu hình chính xác các tham số này là rất quan trọng để đảm bảo hệ thống hoạt động ổn định và hiệu quả.

## 4.5.2.5 Bảo vệ đường truyền

INTERBUS cung cấp các cơ chế bảo vệ đường truyền để đảm bảo tính an toàn và độ tin cậy của hệ thống:
*   **Kiểm tra lỗi (Error Checking):** Sử dụng các thuật toán như CRC (Cyclic Redundancy Check) để phát hiện và sửa lỗi trong quá trình truyền dữ liệu.
*   **Bảo vệ khỏi nhiễu (Noise Protection):** Sử dụng các biện pháp như lọc nhiễu, cách ly điện từ và sử dụng cáp chất lượng cao để giảm thiểu ảnh hưởng của nhiễu.
*   **Giám sát trạng thái (Status Monitoring):** Theo dõi liên tục trạng thái của đường truyền và báo cáo ngay lập tức khi có sự cố.

## 4.5.2.6 Kết nối với các hệ thống khác

INTERBUS có khả năng kết nối với các hệ thống truyền thông công nghiệp khác thông qua các giao diện chuẩn:
*   **Modbus:** Có thể kết nối với các thiết bị Modbus thông qua cổng RS-4
