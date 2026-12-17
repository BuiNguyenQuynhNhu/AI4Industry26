<!-- PAGE 20 | SOURCE page_020.png | ENGINE qwen_vl -->
# Chương 1: Mô đầu

## Mục 1.1: Cấu trúc phân cấp chức năng

### Tiểu mục 1.1.1: Sơ đồ phân cấp

Hình 1.2: Mô hình phân cấp chức năng công ty sản xuất công nghiệp

```mermaid
graph TD
    A[Quản lý công ty] --> B[Mạng công ty]
    B --> C[Điều hành sản xuất]
    C --> D[Mạng xí nghiệp]
    D --> E[Điều khiển giám sát]
    E --> F[Bus hệ thống]
    F --> G[Bus quá trình]
    G --> H[Bus điều khiển]
    H --> I[Điều khiển]
    I --> J[Bus trường]
    J --> K[Bus thiết bị]
    K --> L[Bus cảm biến/chấp hành]
    L --> M[Chấp hành]
```

### Tiểu mục 1.1.2: Giải thích mô hình

Càng ở những cấp dưới thì các chức năng càng mang tính chất cơ bản hơn và đòi hỏi yêu cầu cao hơn về độ nhanh nhạy, thời gian phản ứng. Một chức năng ở cấp trên được thực hiện dựa trên các chức năng cấp dưới, tuy không đòi hỏi thời gian phản ứng nhanh như ở cấp dưới, nhưng ngược lại lượng thông tin cần trao đổi và xử lý lại lớn hơn nhiều. Có thể coi đây là một mô hình phân cấp chức năng cho cả hệ thống tự động hóa nói chung cũng như cho hệ thống truyền thông nói riêng của một công ty.

### Tiểu mục 1.1.3: Hệ thống truyền thông

Tương ứng với năm cấp chức năng là bốn cấp của hệ thống truyền thông. Từ cấp điều khiển giám sát trở xuống thuật ngữ "bus" thường được dùng thay cho "mạng", với lý do phần lớn các hệ thống mạng phía dưới đều có cấu trúc vật lý hoặc logic kiểu bus (xem phần 2.5).

### Tiểu mục 1.1.4: Ứng dụng thực tế

Như ta sẽ thấy, mô hình phân cấp chức năng sẽ tiện lợi cho việc thiết kế hệ thống và lựa chọn thiết bị. Trong thực tế ứng dụng, sự phân cấp chức năng có thể khác một chút so với trình bày ở đây, tùy thuộc vào mức độ tự động hóa và cấu trúc hệ thống cụ thể. Trong những trường hợp ứng dụng đơn giản như điều khiển trang thiết bị dân dụng (máy giặt, máy lạnh, điều hòa độ ẩm,...), sự phân chia nhiều cấp có thể hoàn toàn không cần thiết. Ngược lại, trong tự động hóa một nhà máy lớn hiện đại như điện nguyên tử, sản xuất xi măng, lọc dầu, ta có thể chia nhỏ hơn nữa các cấp chức năng để tiện theo dõi.
