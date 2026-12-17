<!-- PAGE 229 | SOURCE page_229.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.1. Giới thiệu về Foundation Fieldbus

Foundation Fieldbus hỗ trợ các cấu trúc mạng khác nhau như đường trục/dường nhánh, daisy-chain và hình sao (Hình 4.33). Trong nhiều trường hợp cũng có thể sử dụng cách ghép nối điểm-điểm, tuy nhiên cách này không mang nhiều lợi ích của một hệ bus trường.

### Hình 4.33: Các cấu trúc mạng Foundation Fieldbus

Trong cấu trúc đường trục/dường nhánh, đường nhánh (được gọi là spur) có thể có chiều dài từ 1-120 mét, tùy theo số lượng thiết bị tham gia. Ví dụ, với số trạm từ 1-12 thì chiều dài đường nhánh có thể là 120 mét,

| Loại cáp | Mô tả | Kích cỡ | Chiều dài tối đa |
| :--- | :--- | :--- | :--- |
| A | Đôi dây xoắn STP | #18 AWG (0,8 mm²) | 1900 m |
| B | Đôi dây xoắn nhiều lõi có bọc lót | #22 AWG (0,32 mm²) | 1200 m |
| C | Đôi dây xoắn nhiều lõi không bọc lót | #26 AWG (0,13 mm²) | 400 m |
| D | Cáp tròn nhiều lõi, một lớp bọc lót | #16 AWG (1,25 mm²) | 200 m |

```mermaid
graph TD
    subgraph "Bus điều khiển/ Bus hệ thống"
        A[Bus điều khiển/ Bus hệ thống] --> B(Fieldbus I/O hoặc PLC)
    end
    
    subgraph "Cấu trúc mạng"
        B --> C{Hộp chia}
        
        C --> D[Điểm-điểm]
        C --> E[Đường trục/dường nhánh]
        C --> F[Daisy-chain]
        C --> G[Hình sao]
    end
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#bfb,stroke:#333,stroke-width:2px
    style D fill:#fbb,stroke:#333,stroke-width:2px
    style E fill:#fbf,stroke:#333,stroke-width:2px
    style F fill:#fff,stroke:#333,stroke-width:2px
    style G fill:#ff0,stroke:#333,stroke-width:2px
```

```
