<!-- PAGE 50 | SOURCE page_050.png | ENGINE qwen_vl -->
# 2.4 Kiến trúc giao thức

## 2.4.1 Các loại dịch vụ truyền thông

**Hình 2.14:** Dịch vụ có xác nhận và dịch vụ không xác nhận

```mermaid
sequenceDiagram
    participant Client as Bên cầu
    participant Server as Bên cung
    
    Note over Client,Server: a) Dịch vụ có xác nhận
    Client->>Server: 1: connect.req
    Server->>Client: 2: connect.ind
    Client-->>Server: 3: connect.res
    Client-->>Server: 4: connect.con

    Note over Client,Server: b) Dịch vụ không xác nhận
    Client->>Server: 1: disconnect.req
    Server->>Client: 2: disconnect.ind
```

### 2.4.2 Giao thức

Bất cứ sự giao tiếp nào cũng cần một ngôn ngữ chung cho các đối tác. Trong kỹ thuật truyền thông, bên cung cấp dịch vụ cũng như bên sử dụng dịch vụ đều phải tuân thủ theo các qui tắc, thủ tục cho việc giao tiếp, gọi là **giao thức**. Giao thức chính là cơ sở cho việc thực hiện và sử dụng các dịch vụ truyền thông.

Một qui chuẩn giao thức bao gồm các thành phần sau:

*   **Cú pháp (syntax):** Qui định về cấu trúc bức điện, gói dữ liệu dùng khi trao đổi, trong đó có phần thông tin hữu ích (dữ liệu) và các thông tin hỗ trợ như địa chỉ, thông tin điều khiển, thông tin kiểm lỗi,...
*   **Ngữ nghĩa (semantic):** Qui định ý nghĩa cụ thể của từng phần trong một bức điện, như phương pháp định địa chỉ, phương pháp bảo toàn dữ liệu, thủ tục điều khiển dòng thông tin, xử lý lỗi,...
*   **Định thời (timing):** Qui định về trình tự, thủ tục giao tiếp, chế độ truyền (đồng bộ hay không đồng bộ), tốc độ truyền thông,...

Việc thực hiện một dịch vụ truyền thông trên cơ sở các giao thức tương ứng được gọi là **xử lý giao thức**. Nói một cách khác, quá trình xử lý giao thức có thể là mã hóa (xử lý giao thức bên gửi) và giải mã (xử lý giao thức bên nhận). Tương tự như các dịch vụ truyền thông, có thể phân biệt các giao thức cấp thấp và giao thức cao cấp. Các giao thức cao cấp là cơ sở cho các dịch vụ cao cấp và các giao thức cấp thấp là cơ sở cho các dịch vụ cấp thấp.
