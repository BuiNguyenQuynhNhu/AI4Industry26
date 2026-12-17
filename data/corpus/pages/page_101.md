<!-- PAGE 101 | SOURCE page_101.png | ENGINE qwen_vl -->
```markdown
# Chương 2: Cơ sở kỹ thuật

## 2.1. Các hệ thống truyền dẫn dữ liệu

### 2.1.1. Hệ thống truyền dẫn RS-232

**Đặc tính điện học**

RS-232 sử dụng phương thức truyền không đối xứng, tức là sử dụng tín hiệu điện áp chênh lệch giữa một dây dẫn và đất. Mức điện áp được sử dụng dao động trong khoảng từ -15V tới 15V. Khoảng từ 3V đến 15V ứng với giá trị logic 0, khoảng từ -15V đến -3V ứng với giá trị logic 1, như biểu diễn trên Hình 2.35.

Chín vì từ -3V tới 3V là phạm vi không được định nghĩa, trong trường hợp thay đổi giá trị logic từ 0 lên 1 hoặc từ 1 xuống 0 một tín hiệu phải vượt qua khoảng quá độ đó trong một thời gian ngắn hợp lý. Ví dụ, tiêu chuẩn DIN 66259 phần 2 qui định độ dốc tối thiểu của một tín hiệu phải là 6V/ms hoặc 3% nhịp xung, tùy theo giá trị nào nhỏ hơn. Điều này dẫn đến việc phải hạn chế về điện dung của các thiết bị tham gia và của cả đường truyền.

Hình 2.35: Qui định trạng thái logic của tín hiệu RS-232

Tốc độ truyền dẫn tối đa phụ thuộc vào chiều dài dây dẫn. Đa số các hệ thống hiện nay chỉ hỗ trợ tới tốc độ 19.2kBd (chiều dài cho phép 30-50m). Gần đây, sự tiến bộ trong vi mạch đã góp phần nâng cao tốc độ của các modem lên nhiều lần so với ngưỡng 19.2kBd. Hiện nay đã có những mạch thu phát đạt tốc độ 460kBd và hơn nữa, tuy nhiên tốc độ truyền dẫn thực tế lớn hơn 115.2 kBd theo chuẩn RS-232 trong một hệ thống làm việc dựa vào ngắt là một điều khó có thể thực hiện.

| Đặc điểm | Giá trị |
| :--- | :--- |
| **Mức điện áp Logic 0** | +3V đến +15V |
| **Mức điện áp Logic 1** | -15V đến -3V |
| **Phạm vi không định nghĩa** | -3V đến +3V |
| **Tốc độ truyền dẫn tối đa** | 19.2 kBd |
| **Chiều dài dây dẫn cho phép** | 30-50 m |
| **Tốc độ modem hiện đại** | 460 kBd và hơn nữa |

**[FIGURE:p101_f1 | img:page_101.png]**
*   **Cấu trúc:** Sơ đồ khối minh họa giao diện RS-232 bao gồm một bộ chuyển đổi (D) ở đầu nguồn và một bộ nhận (R) ở đầu đích. Tín hiệu đi qua hai dây dẫn song song nối giữa chúng.
*   **Nhãn chữ:** "Giao diện RS-232" được ghi chú ở giữa đoạn dây dẫn.
*   **Thứ tự trường bit/byte:** Không có thông tin chi tiết về thứ tự bit/byte trong hình vẽ này.

**[TABLE:p101_t1 | img:page_101.png]**
*   **Tiêu đề:** Bảng đặc tính điện học của tín hiệu RS-232.
*   **Cột 1:** Đặc điểm.
*   **Cột 2:** Giá trị.
*   **Hàng 1:** Mức điện áp Logic 0: +3V đến +15V.
*   **Hàng 2:** Mức điện áp Logic 1: -15V đến -3V.
*   **Hàng 3:** Phạm vi không định nghĩa: -3V đến +3V.
*   **Hàng 4:** Tốc độ truyền dẫn tối đa: 19.2 kBd.
*   **Hàng 5:** Chiều dài dây dẫn cho phép: 30-50 m.
*   **Hàng 6:** Tốc độ modem hiện đại: 460 kBd và hơn nữa.

**[FIGURE:p101_f2 | img:page_101.png]**
*   **Cấu trúc:** Biểu đồ sóng điện áp theo thời gian minh họa mức logic của tín hiệu RS-232.
*   **Nhãn chữ:**
    *   Trục tung (điện áp): Từ -25V đến +25V, với các mốc quan trọng là -15V, -
