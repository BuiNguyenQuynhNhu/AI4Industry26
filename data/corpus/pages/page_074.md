<!-- PAGE 74 | SOURCE page_074.png | ENGINE qwen_vl -->
# Chương 2.5 Truy nhập bus

## 2.5.1 Giới thiệu

Một hạn chế nữa của phương pháp này là độ tin cậy của hệ thống truyền thông phụ thuộc hoàn toàn vào một trạm chủ duy nhất. Trong trường hợp có xảy ra sự cố trên trạm chủ thì toàn bộ hệ thống truyền thông ngừng làm việc. Một cách khắc phục là sử dụng một trạm tổ đóng vai trò giám sát trạm chủ và có khả năng thay thế trạm chủ khi cần thiết.

Chính vì hai lý do nêu trên, phương pháp chủ/tổ chỉ được dùng phổ biến trong các hệ thống bus cấp thấp, tức bus trường hay bus thiết bị, khi việc trao đổi thông tin hầu như chỉ diễn ra giữa trạm chủ là thiết bị điều khiển và các trạm tổ là thiết bị trường hoặc các module vào/ra phân tán. Trong trường hợp giữa các thiết bị tổ có nhu cầu trao đổi dữ liệu trực tiếp, trạm chủ chỉ có vai trò phân chia quyền truy nhập bus chứ không kiểm soát hoàn toàn hoạt động giao tiếp trong hệ thống.

### 2.5.2 Phương pháp chủ/tổ

Phương pháp chủ/tổ (Master/Slave) là một phương pháp truy nhập bus dựa trên nguyên lý tập trung. Trong đó, một trạm được chọn làm trạm chủ (master), còn các trạm khác được gọi là trạm tẻ (slave). Trạm chủ có nhiệm vụ khởi tạo giao tiếp và điều khiển luồng dữ liệu đi qua mạng. Các trạm tẻ chỉ phản hồi lại các yêu cầu từ trạm chủ hoặc gửi dữ liệu theo lịch trình đã định sẵn. Giao tiếp diễn ra theo hướng từ trạm chủ đến các trạm tẻ (đi xuống) và ngược lại (đi lên).

Trong phương pháp này, trạm chủ đóng vai trò quan trọng nhất, chịu trách nhiệm quản lý toàn bộ hoạt động của hệ thống. Nếu trạm chủ gặp sự cố, cả hệ thống sẽ tê liệt trừ khi có cơ chế dự phòng (như việc sử dụng trạm tổ làm trạm chủ dự phòng). Ngược lại, nếu một trạm tẻ gặp lỗi, chỉ ảnh hưởng đến kết nối của trạm đó mà không làm gián đoạn hoạt động của các trạm khác.

Phương pháp chủ/tổ thường được áp dụng trong các ứng dụng yêu cầu độ tin cậy cao và cấu trúc mạng đơn giản, ví dụ như hệ thống điều khiển công nghiệp, thiết bị y tế, hoặc các hệ thống cảm biến phân tán. Tuy nhiên, nó có thể gặp khó khăn khi mở rộng quy mô hoặc khi cần hỗ trợ nhiều trạm tẻ đồng thời.

#### Hình 2.21: Sơ đồ cấu trúc phương pháp chủ/tổ

```mermaid
graph TD
    A[Trạm Chủ Master] -->|Gửi lệnh/Gửi dữ liệu| B(Trạm Tẻ Slave 1)
    A -->|Gửi lệnh/Gửi dữ liệu| C(Trạm Tẻ Slave 2)
    A -->|Gửi lệnh/Gửi dữ liệu| D(Trạm Tẻ Slave N)
    B -->|Phản hồi/Xác nhận| A
    C -->|Phản hồi/Xác nhận| A
    D -->|Phản hồi/Xác nhận| A
```

**Hình 2.21 minh họa sơ đồ cấu trúc của phương pháp chủ/tổ.** Trong đó, trạm chủ (Master) nằm ở trung tâm, kết nối với nhiều trạm tẻ (Slaves). Các đường mũi tên hướng từ trạm chủ đến các trạm tẻ biểu thị việc trạm chủ phát lệnh hoặc dữ liệu. Các đường mũi tên hướng từ các trạm tẻ về trạm chủ biểu thị việc các trạm tẻ phản hồi trạng thái hoặc dữ liệu. Cấu trúc này cho thấy tính chất tập trung của phương pháp, nơi mọi hoạt động đều xoay quanh trạm chủ.

### 2.5.3 TDMA

Trong phương pháp kiểm soát truy nhập phân chia thời gian TDMA (Time Division Multiple Access), mỗi trạm được phân một thời gian truy nhập bus nhất định. Các trạm có thể lần lượt thay nhau gửi thông tin trong khoảng thời gian cho phép - gọi là khe thời gian hay lát thời gian (time slot, time slice) - theo một tuần tự qui định sẵn. Việc phân chia này được thực hiện trước khi hệ thống đi vào hoạt động (tiền định). Khác với phương pháp chủ/tổ, ở đây có thể có hoặc không có một trạm chủ. Trong trường hợp có một trạm chủ thì vai trò của nó chỉ hạn chế ở mức độ kiểm soát việc luân thủ đảm bảo giữ đúng lát thời gian của các trạm khác. Mỗi trạm đều có khả năng đảm nhiệm vai trò chủ động trong giao tiếp trực tiếp với các trạm khác.

#### Hình 2.22: Phương pháp TDMA

```mermaid
sequenceDiagram
    participant Bus as Chu kỳ Bus (Chu kỳ TDMA)
    participant Station1 as Trạm 1
    participant StationN as Trạm N
    participant Extra as Theo yêu cầu

    Bus->>Station1: Lát thời gian 1
    Station1-->>Bus: Gửi dữ liệu định kỳ
    Bus->>StationN: Lát thời gian N
    StationN-->>Bus: Gửi dữ liệu định kỳ
    Bus->>Extra: Lát thời gian "Theo yêu cầu"
    Extra-->>Bus: Gửi thông tin cảnh báo, mệnh lệnh đặt cấu hình, dữ liệu tham số, setpoint,...
```

**Hình 2.22 minh họa cách phân chia thời gian cho các trạm trong một chu kỳ bus.** Ngoài các lát thời gian phân chia cố định cho các trạm dùng để trao đổi dữ liệu định kỳ (đánh số từ 1 tới N), thường còn có một khoảng dư trữ dành cho việc trao đổi dữ liệu bất thường theo yêu cầu, ví dụ gửi thông tin cảnh báo, mệnh lệnh đặt cấu hình, dữ liệu tham số, setpoint,...

### 2.5.4 FDMA

Phương pháp truy nhập bus phân chia tần số FDMA (Frequency Division Multiple Access) là phương pháp truy nhập bus dựa trên nguyên lý phân chia tần số. Trong đó, mỗi trạm được phân một dải tần số riêng biệt để truyền thông tin. Các trạm có thể truyền thông tin song song với nhau mà không gây nhiễu lẫn nhau nhờ vào việc sử dụng các dải tần số khác nhau.

Phương pháp FDMA thường được áp dụng trong các hệ thống truyền thông vô tuyến, ví dụ như radio, television, satellite communication. Tuy nhiên, nó có hạn chế khi số lượng trạm tăng lên, vì việc phân chia tần số sẽ trở nên phức tạp và dễ gây nhiễu.

#### Hình 2.23: Phân bổ dải tần số trong FDMA

```mermaid
gantt
    title Phân bổ dải tần số trong FDMA
    dateFormat X
    axisFormat kHz
    
    section Dải tần số
    Trạm 1 : 1000, 1050
    Trạm 2 : 1100, 1150
    Trạm 3 : 1200, 1250
    Trạm N : 1900, 1950
```

**Hình 2.23 minh họa cách phân bổ dải tần số cho các trạm trong phương pháp FDMA.** Mỗi trạm được gán một dải tần số riêng biệt (ví dụ: Trạm 1 từ 1000-10
