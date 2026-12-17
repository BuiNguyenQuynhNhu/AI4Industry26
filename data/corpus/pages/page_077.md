<!-- PAGE 77 | SOURCE page_077.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Mục 2.5.5 CSMA/CD

### Tiểu mục: Nguyên tắc làm việc

Hình 2.24: Truy nhập bus kết hợp nhiều chủ (Multi-Master)

```mermaid
graph TD
    subgraph "Trạm tích cực"
        M1[Master] -->|Token passing| M2[Master]
        M2 --> M3[Master]
        M3 --> M4[Master]
        M4 --> M5[Master]
        M5 --> M1
    end
    
    subgraph "Trạm không tích cực"
        S1[Slave] <-->|Master/slave| N1
        S2[Slave] <-->|Master/slave| N2
        S3[Slave] <-->|Master/slave| N3
        S4[Slave] <-->|Master/slave| N4
    end
    
    N1 -.-> N2
    N2 -.-> N3
    N3 -.-> N4
    N4 -.-> N1
```

(1) Token passing giữa các trạm tích cực  
(2) Master/slave giữa một trạm tích cực và một số trạm không tích cực  

**Hinh 2.24:** Truy nhập bus kết hợp nhiều chủ (Multi-Master)

---

### Nội dung chính:

CSMA/CD (**Carrier Sense Multiple Access with Collision Detection**) là một phương pháp nổi tiếng cùng với mạng Ethernet (IEEE 802.3).

#### Nguyên tắc làm việc

Theo phương pháp CSMA/CD, mỗi trạm đều có quyền truy nhập bus mà không cần một sự kiểm soát nào. Phương pháp được tiến hành như sau:

*   Mỗi trạm đều phải **tự nghe đường dẫn (carrier sense)**, nếu đường dẫn rỗi (không có tín hiệu) thì mới được phát.
*   Do việc lan truyền tín hiệu cần một thời gian nào đó, nên vẫn có khả năng hai trạm cùng phát tín hiệu lên đường dẫn. Chính vì vậy, trong khi phát thì mỗi trạm vẫn phải nghe đường dẫn để so sánh tín hiệu phát đi với tín hiệu nhận được xem có xảy ra xung đột hay không (**collision detection**).
*   Trong trường hợp xảy ra xung đột, mỗi trạm đều phải hủy bỏ bức điện của mình, chờ một thời gian **ngẫu nhiên** và thủ gửi lại.
