<!-- PAGE 40 | SOURCE page_040.png | ENGINE qwen_vl -->
# Chương 2.3 Truyền tải đại rộng

## Mục 2.3.1 Khái niệm truyền tải đại rộng

### Tiểu mục 2.3.1.1 Định nghĩa và bản chất

Một tín hiệu có thể chứa đựng nhiều nguồn thông tin khác nhau bằng cách sử dụng kết hợp một cách thông minh nhiều thông số thông tin. Ví dụ một tín hiệu phức tạp có thể là tổng hợp bằng phương pháp xếp chồng từ nhiều tín hiệu thành phần có tần số khác nhau mang các nguồn thông tin khác nhau.

Sau khi nhiều nguồn thông tin khác nhau đã được mã hóa bit, mỗi tín hiệu được tạo ra sẽ dùng để điều biến một tín hiệu khác, thường có tần số lớn hơn nhiều, gọi là **tín hiệu mang**. Các tín hiệu mang đã được điều biến có tần số khác nhau, nên có thể pha trộn, xếp chồng thành một tín hiệu duy nhất có phổ tần rất rộng. Tín hiệu này cuối cùng lại được dùng để điều biến một tín hiệu mang khác. Tín hiệu thu được từ khâu này mới được truyền đi. Đây chính là kỹ thuật dồn kênh phân tần trong truyền tải thông tin, nhằm mục đích sử dụng hiệu quả hơn đường truyền. Phía bên nhận sẽ thực hiện việc giải điều biến và phân kênh, hồi phục các tín hiệu mang các nguồn thông tin khác nhau.

Phương thức truyền tải đại rộng và kỹ thuật dồn kênh được dùng rộng rãi trong các mạng viễn thông bởi tốc độ cao và khả năng truyền song song nhiều nguồn thông tin. Tuy nhiên, vì đặc điểm phạm vi mạng, lý do giá thành thực hiện và tính năng thời gian, truyền tải bằng rộng cũng như kỹ thuật dồn kênh hầu như không đóng vai trò gì trong các hệ thống truyền thông công nghiệp.

### Tiểu mục 2.3.1.2 Phân loại kỹ thuật

Kỹ thuật truyền tải đại rộng được chia thành hai nhóm chính dựa vào phương pháp điều chế:

| Nhóm kỹ thuật | Phương pháp điều chế | Đặc điểm chính | Ứng dụng điển hình |
| :--- | :--- | :--- | :--- |
| **Điều chế góc** | Thay đổi tham số góc của sóng mang (Tần số, Pha) | - Hiệu suất phát xạ cao<br>- Ít bị ảnh hưởng bởi nhiễu biên độ<br>- Độ phức tạp mạch cao | - FM (Frequency Modulation)<br>- PM (Phase Modulation) |
| **Điều chế biên độ** | Thay đổi biên độ hoặc dạng sóng của tín hiệu | - Mạch đơn giản, rẻ tiền<br>- Dễ bị ảnh hưởng bởi nhiễu<br>- Hiệu suất phát xạ thấp hơn | - AM (Amplitude Modulation)<br>- PAM (Pulse Amplitude Modulation) |

### Tiểu mục 2.3.1.3 Nguyên lý hoạt động

Quá trình truyền tải đại rộng bao gồm các bước cơ bản sau:

1.  **Mã hóa:** Thông tin gốc được chuyển đổi thành chuỗi bit.
2.  **Điều chế:** Chuỗi bit điều khiển sự thay đổi của các tham số của sóng mang (tần số, pha, biên độ...).
3.  **Phân phối:** Các tín hiệu đã điều chế được cộng dồn (xếp chồng) lên nhau để tạo thành tín hiệu tổng hợp có băng thông rộng.
4.  **Truyền dẫn:** Tín hiệu tổng hợp được truyền qua môi trường vật lý.
5.  **Giải điều biến & Phân kênh:** Tại phía nhận, tín hiệu được tách ra thành các kênh riêng biệt và khôi phục lại thông tin gốc.

```mermaid
flowchart TD
    A[Thông tin gốc] --> B[Mã hóa -> Bit Stream]
    B --> C{Điều chế}
    
    subgraph Điều Chế
        C --> D1[Tín hiệu mang 1]
        C --> D2[Tín hiệu mang 2]
        C --> Dn[Tín hiệu mang n]
    end
    
    D1 --> E[Cộng dồn/Xếp chồng]
    D2 --> E
    Dn --> E
    
    E --> F[Tín hiệu tổng hợp rộng]
    F --> G[Truyền dẫn]
    G --> H[Tín hiệu tại đầu nhận]
    
    H --> I{Giải điều biến}
    I --> J1[Kênh 1]
    I --> J2[Kênh 2]
    I --> Jn[Kênh n]
    
    J1 --> K1[Tái tạo Thông tin 1]
    J2 --> K2[Tái tạo Thông tin 2]
    Jn --> Kn[Tái tạo Thông tin n]
```

### Tiểu mục 2.3.1.4 Ưu nhược điểm

**Ưu điểm:**
*   Tận dụng tối đa băng thông của đường truyền.
*   Có thể truyền đồng thời nhiều luồng thông tin độc lập.
*   Phù hợp cho các ứng dụng yêu cầu tốc độ cao.

**Nhược điểm:**
*   Thiết bị xử lý phức tạp, chi phí cao.
*   Dễ bị ảnh hưởng bởi nhiễu nếu không có biện pháp chống nhiễu phù hợp.
*   Không thích hợp cho các hệ thống công nghiệp đòi hỏi độ tin cậy cực cao và phản hồi tức thì.
