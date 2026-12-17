<!-- PAGE 192 | SOURCE page_192.png | ENGINE qwen_vl -->
# 4.3 DeviceNet

Nguyên tắc định địa chỉ thuộc tính và dịch vụ được minh họa trên Hình 4.15. Khoảng giá trị cho các thành phần địa chỉ được qui định như sau:

*   Địa chỉ MAC (MAC-ID): $0..63$
*   Cần ước lớp đối tượng (Object Class Identifier): $1..65535$
*   Số thứ tự thể nghiệm (Instance Number): $0..65535$
*   Số thứ tự thuộc tính (Attribute Number): $1..255$

Hình 4.15: Nguyên tắc định địa chỉ thuộc tính và dịch vụ DeviceNet

## 4.3.4 Cấu trúc bức điện

DeviceNet chỉ sử dụng dạng khung chuẩn (Standard Frames) của CAN. Mã cần ước dài 11 bit, được chia thành bốn lớp có cấu trúc khác nhau để phân biệt bốn nhóm thông báo, như được minh họa trong bảng 4.5.

| Lớp | Tên gọi | Mô tả |
| :--- | :--- | :--- |
| **Lớp 1** | Remote Request | Yêu cầu từ xa |
| **Lớp 2** | Data | Dữ liệu |
| **Lớp 3** | Error | Lỗi |
| **Lớp 4** | Overhead | Chồng thừa |

```mermaid
graph TD
    subgraph "MAC ID #1"
        direction TB
        A[MAC ID #1] --> B((MAC ID #3))
    end
    
    subgraph "MAC ID #2"
        direction TB
        C[MAC ID #2] --> D((MAC ID #4))
    end

    B --> E(Oval["Object Class #2"])
    E --> F(Oval["Instance #1"])
    E --> G(Oval["Instance #2"])

    D --> H(Oval["Object Class #3"])
    H --> I(Oval["Instance #1"])
    H --> J(Oval["Instance #2"])
    
    J --> K(Rect["Attribute #1"])
    J --> L(Rect["Attribute #2"])

    D --> M(Oval["Object Class #6"])
    M --> N(Oval["Service #1"])
    N --> O(Rect["Instance #1"])
```

Cấu trúc địa chỉ truy nhập thuộc tính:
`MAC ID#4:Object Class#3:Instance#2:Attribute#1`

Cấu trúc địa chỉ gọi dịch vụ:
`MAC ID#4:Object Class#6:Instance#1:Service#1`
