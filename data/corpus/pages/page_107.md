<!-- PAGE 107 | SOURCE page_107.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Đặc tính khác nhau cơ bản của RS-485 so với RS-422 là khả năng ghép nối nhiều điểm, vì thế được dùng phổ biến trong các hệ thống bus trường. Cụ thể, 32 trạm có thể tham gia ghép nối, được định địa chỉ và giao tiếp đồng thời trong một đoạn RS-485 mà không cần bộ lặp.

Để đạt được điều này, trong một thời điểm chỉ một trạm được phép kiểm soát đường dẫn và phát tín hiệu, vì thế một bộ kích thích đều phải dựa về chế độ trở kháng cao mỗi khi rời, tạo điều kiện cho các bộ kích thích ở các trạm khác tham gia. Chế độ này được gọi là *tri-state*. Một số vi mạch RS-485 tự động xử lý tình huống này, trong nhiều trường hợp khác việc đó thuộc về trách nhiệm của phần mềm điều khiển truyền thông. Trong mạch của bộ kích thích RS-485 có một tín hiệu vào "Enable" được dùng cho mục đích chuyển bộ kích thích về trạng thái phát tín hiệu hoặc tri-state. Sơ đồ mạch cho bộ kích thích và bộ thu RS-485 được biểu diễn trên Hình 2.39.

![Sơ đồ bộ kích thích (driver) và bộ thu (receiver) RS-485](img/page_107.png)

Mặc dù phạm vi làm việc tối đa là từ -6V đến 6V (trong trường hợp hở mạch), trạng thái logic của tín hiệu chỉ được định nghĩa trong khoảng từ $\pm 1,5\text{V}$ đến $\pm 5\text{V}$ đối với đầu ra (bên phát) và từ $\pm 0,2\text{V}$ đến $\pm 5\text{V}$ đối với đầu vào (bên thu), như được minh họa trên Hình 2.40.

## Số trạm tham gia

RS-485 cho phép nối mạng 32 tải đơn vị (*unit load*, UL), ứng với 32 bộ thu phát hoặc nhiều hơn, tùy theo cách chọn tải cho mỗi thiết bị thành viên. Định nghĩa một tải đơn vị được minh họa trên Hình 2.41. Thông thường, mỗi bộ thu phát được thiết kế tương đương với một tải đơn vị. Gắn đây cũng có những cố gắng giảm tải xuống còn $1/2\text{UL}$ hoặc $1/4\text{UL}$, tức là tăng trở kháng đầu vào lên hai hoặc bốn lần, với mục đích tăng số trạm lên 64 hoặc 128. Tuy nhiên, tăng số trạm theo cách này sẽ gắn với việc

### Hình 2.39: Sơ đồ bộ kích thích (driver) và bộ thu (receiver) RS-485

| Tên ký hiệu | Mô tả |
| :--- | :--- |
| **D** | Driver (Bộ kích thích) |
| **R** | Receiver (Bộ thu) |
| **A** | Pin (+) |
| **B** | Pin (-) |
| **C** | Enable |
| **Enable** | Tín hiệu điều khiển trạng thái |
| **Vcc** | Nguồn điện dương |
| **GND** | Chốt đất |

### Hình 2.40: Trạng thái logic của tín hiệu RS-485

| Ký hiệu | Giá trị Logic |
| :--- | :--- |
| **Logic 0** | $\leq \pm 0,2\text{V}$ |
| **Logic 1** | $\geq \pm 1,5\text{V}$ |
| **Hở mạch** | $\approx 0\text{V}$ |

### Hình 2.41: Tải đơn vị (Unit Load)

| Thành phần | Giá trị |
| :--- | :--- |
| **Điện trở ($R_L$)** | $120\Omega$ |
| **Tải dòng (I)** | $25\text{mA}$ |
| **Công suất ($P$)** | $7,5\text{mW}$ |
| **Điện áp ($V$)** | $3\text{V}$ |
