<!-- PAGE 174 | SOURCE page_174.png | ENGINE qwen_vl -->
# 4.1 PROFIBUS

Mỗi trạm tiêu thụ một dòng cơ sở cố định ($\ge 10mA$) ở trạng thái xác lập.

Mỗi trạm được coi như một tải tiêu thụ dòng thụ động, điện cảm và điện dung nội bộ qua được.

Mỗi trạm khi phát tín hiệu đi không được phép nạp thêm nguồn vào đường bus.

## PA-Profile

PA-Profile hỗ trợ khả năng tương tác và thay thế lẫn nhau giữa các thiết bị của nhiều nhà sản xuất khác nhau. Các thiết bị trường PA được chia thành hai loại, dựa theo các profile như sau:

*   **Profile cấp A:** Quy định đặc tính và chức năng cho các thiết bị đơn giản như cảm biến nhiệt độ, áp suất, đo mức hoặc lưu lượng và các cơ cấu truyền động. Các giá trị cũng như tham số có thể truy nhập là giá trị và trạng thái biến quá trình, đơn vị đo, phạm vi làm việc, giới hạn trễ (*hysteresis*) và ngưỡng cảnh báo.

*   **Profile cấp B:** Quy định đặc tính và chức năng cho các thiết bị có chức năng phức hợp, hay còn gọi là các thiết bị trường thông minh. Bên cạnh các chức năng của cấp A, các chức năng này bao hàm khả năng gắn địa chỉ tự động, đồng bộ hóa thời gian, cơ sở dữ liệu phân tán, tự mô tả thiết bị qua ngôn ngữ DDL (*Device Description Language*) và lập lịch khối chức năng.

### Các khối PA

PA-Profile sử dụng mô hình khối để mô tả các chức năng và tham số thiết bị. Mỗi khối đại diện cho một chức năng sử dụng, ví dụ vào hoặc ra tương tự. Các khối chức năng có thể được liên kết logic với nhau qua các đầu vào và đầu ra, tạo ra một chương trình ứng dụng. Trên thực tế, một mối liên kết logic giữa hai khối chức năng thuộc hai trạm thiết bị sẽ được thực hiện bằng một mối liên kết truyền thông của hệ thống bus.

Ba loại khối đặc thù cho các thiết bị PA là:

*   **Khối vật lý (physical block)** chứa các thông tin chung của một thiết bị như tên thiết bị, nhà sản xuất, chủng loại, mã số serie.

*   **Khối biến đổi (transducer block)** chứa các tham số cần thiết cho việc ghép nối một thiết bị trường với quá trình kỹ thuật, ví dụ các thông tin phục vụ chỉnh định (*calibration*) và chắn đoạn vào/ra.
