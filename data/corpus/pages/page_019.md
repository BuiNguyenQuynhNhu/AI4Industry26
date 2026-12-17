<!-- PAGE 19 | SOURCE page_019.png | ENGINE qwen_vl -->
# Chương 1: MẠNG TRUYỀN THÔNG CÔNG NGHIỆP

## 1.1 Khái niệm và vai trò của mạng truyền thông công nghiệp

Mạng truyền thông công nghiệp là hệ thống thiết bị và phần mềm được kết nối với nhau để thực hiện các chức năng như giám sát, điều khiển, thu thập dữ liệu từ các thiết bị trong nhà máy. Hệ thống này giúp tăng cường khả năng tương tác giữa các thành phần cứng và phần mềm, nâng cao hiệu quả hoạt động của toàn bộ dây chuyền sản xuất.

### Các chức năng chính của mạng truyền thông công nghiệp:

*   **Đơn giản hóa/quản lý hóa việc tham số hóa, chẩn đoán, định vị lỗi:** Với một đường truyền duy nhất, không những các thiết bị có thể trao đổi dữ liệu quá trình mà còn có thể gửi cho nhau các dữ liệu tham số, dữ liệu trạng thái, dữ liệu cảnh báo và dữ liệu chẩn đoán. Các thiết bị có thể tích hợp khả năng tự chẩn đoán, các trạm trong mạng cũng có thể có khả năng cảnh giới lẫn nhau. Việc cấu hình hệ thống, lập trình, tham số hóa, chỉnh định thiết bị và đưa vào vận hành có thể thực hiện từ xa qua một trạm kỹ thuật trung tâm.

*   **Mở ra nhiều năng và khả năng ứng dụng mới của hệ thống:** Sử dụng mạng truyền thông công nghiệp cho phép áp dụng các kiến trúc điều khiển mới như điều khiển phân tán, điều khiển phân tán với các thiết bị trường, điều khiển giám sát hoặc chẩn đoán lỗi từ xa qua Internet, tích hợp thông tin của hệ thống điều khiển và giám sát với thông tin điều hành sản xuất và quản lý công ty.

### Vai trò của mạng truyền thông công nghiệp:

Có thể nói, mạng truyền thông công nghiệp đã làm thay đổi hẳn tư duy về thiết kế và tích hợp hệ thống. Ưu thế của giải pháp dùng mạng công nghiệp không những nằm ở phương diện kỹ thuật, mà còn ở khía cạnh hiệu quả kinh tế. Chính vì vậy, ứng dụng của nó rộng rãi trong hầu hết các lĩnh vực công nghiệp, như điều khiển quá trình, tự động hóa xí nghiệp, tự động hóa tòa nhà, điều khiển giao thông, v.v... Trong điều khiển quá trình, các hệ thống bus truyền thông đã dần thay thế các mạch dòng tương tự (current loop) 4-20mA. Trong các hệ thống tự động hóa hoặc tự động hóa tòa nhà, một số lượng lớn các phần tử trung gian được bỏ qua nhờ các hệ bus ghép nối trực tiếp các thiết bị cảm biến và chấp hành. Nói tóm lại, sử dụng mạng truyền thông công nghiệp là không thể thiếu được trong việc tích hợp các hệ thống tự động hóa hiện đại.

## 1.2 Phân loại và đặc trưng các hệ thống MCN

Để sắp xếp, phân loại và phân tích đặc trưng các hệ thống mạng truyền thông công nghiệp, ta dựa vào mô hình phân cấp quyền thuộc cho các công ty, xí nghiệp sản xuất. Với loại mô hình này, các chức năng được phân thành nhiều cấp khác nhau, như được minh họa trên Hình 1.2.

**Hình 1.2: Mô hình phân cấp quyền thuộc trong hệ thống MCN**

```mermaid
graph TD
    A[Quản lý Công ty] --> B[Cấp Quản lý Xí nghiệp]
    B --> C[Cấp Điều khiển Quá trình]
    C --> D[Cấp Thiết bị Trường]
    
    subgraph Cấp Quản lý Xí nghiệp
        B1[Hệ thống SCADA]
        B2[Hệ thống ERP/MES]
    end
    
    subgraph Cấp Điều khiển Quá trình
        C1[PLC/DCS]
        C2[Hệ thống HMI]
    end
    
    subgraph Cấp Thiết bị Trường
        D1[Cảm biến]
        D2[Actuator]
    end
    
    A -.->|Dữ liệu|B
    B -.->|Dữ liệu|C
    C -.->|Dữ liệu|D
```

**Bảng 1.1: So sánh các cấp độ trong hệ thống MCN**

| Cấp độ | Chức năng chính | Thiết bị điển hình | Giao thức phổ biến |
| :--- | :--- | :--- | :--- |
| Quản lý Công ty | Quản lý doanh nghiệp, kế hoạch, tài chính | Server, PC, Database | HTTP, FTP, Modbus TCP/IP |
| Quản lý Xí nghiệp | Giám sát, điều khiển tổng quát, tối ưu hóa | PLC, HMI, SCADA | Modbus, Profibus, EtherNet/IP |
| Điều khiển Quá trình | Điều khiển các quá trình sản xuất cụ thể | PLC, DCS, Robot | Modbus, Profibus, EtherCAT |
| Thiết bị Trường | Thu thập dữ liệu, chấp hành lệnh | Cảm biến, Actuator, Motor | RS-485, CANopen, AS-i |

**Hình 1.3: Sơ đồ khối hệ thống MCN theo mô hình phân cấp**

```mermaid
flowchart LR
    subgraph Cấp Cao
        A[Quản lý Công ty]
    end
    
    subgraph Cấp Trung
        B[Cấp Quản lý Xí nghiệp]
    end
    
    subgraph Cấp Thấp
        C[Cấp Điều khiển Quá trình]
        D[Cấp Thiết bị Trường]
    end
    
    A <-->|Giao tiếp|B
    B <-->|Giao tiếp|C
    C <-->|Giao tiếp|D
    
    style A fill:#f9f,stroke:#333
    style B fill:#ff9,stroke:#333
    style C fill:#9ff,stroke:#333
    style D fill:#9f9,stroke:#333
```
