<!-- PAGE 60 | SOURCE page_060.png | ENGINE qwen_vl -->
# Chương 2. Kiến trúc giao thức

## Mục 2.4. Lớp mạng

Một mạng khác có thể qua nhiều đường khác nhau, thời gian, quãng đường vận chuyển và chất lượng đường truyền vì thế cũng khác nhau. Lớp mạng có trách nhiệm tìm đường đi tối ưu (routing) cho việc vận chuyển dữ liệu, giải phóng sự phụ thuộc của các lớp bên trên vào phương thức chuyển giao dữ liệu và công nghệ chuyển mạch dùng để kết nối các hệ thống khác nhau. Tiêu chuẩn tối ưu ở đây hoàn toàn dựa trên yêu cầu của các đối tác, ví dụ yêu cầu về thời gian, quãng đường, về giá thành dịch vụ hay yêu cầu về chất lượng dịch vụ. Việc xây dựng và hủy bỏ các quan hệ liên kết giữa các nút mạng cũng thuộc trách nhiệm của lớp mạng.

Có thể nhận thấy, lớp mạng không có ý nghĩa đối với một hệ thống truyền thông công nghiệp, bởi ở đây hoặc không có nhu cầu trao đổi dữ liệu giữa hai trạm thuộc hai mạng khác nhau, hoặc việc trao đổi được thực hiện gián tiếp thông qua chương trình ứng dụng (không thuộc lớp nào trong mô hình OSI). Việc thực hiện trao đổi dữ liệu thông qua chương trình ứng dụng xuất phát từ lý do người sử dụng (lập trình) muốn có sự kiểm soát trực tiếp tới đường đi của một bức điện để đảm bảo tính năng thời gian thực, chứ không muốn phụ thuộc vào thuật toán tìm đường đi tối ưu của các bộ router. Cũng vì vậy, các bộ router thông dụng trong liên kết mạng hoàn toàn không có vai trò gì trong các hệ thống bus trường.

### Lớp liên kết dữ liệu (data link layer)

Lớp liên kết dữ liệu có trách nhiệm truyền dẫn dữ liệu một cách tin cậy trong qua môi liên kết vật lý, trong đó bao gồm việc điều khiển việc truy nhập môi trường truyền dẫn và bảo toàn dữ liệu. Lớp liên kết dữ liệu cũng thường được chia thành hai lớp con tương ứng với hai chức năng nói trên: Lớp điều khiển truy nhập môi trường (medium access control, MAC) và lớp điều khiển liên kết logic (logical link control, LLC). Trong một số hệ thống, lớp liên kết dữ liệu có thể đảm nhiệm thêm các chức năng khác như kiểm soát lưu thông và đồng bộ hóa việc chuyển giao các khung dữ liệu.

Để thực hiện chức năng bảo toàn dữ liệu, thông tin nhận được từ lớp phía trên được đóng gói thành các bức điện có chiều dài hợp lý (frame). Các khung dữ liệu này chứa các thông tin bổ sung phục vụ mục đích kiểm lỗi, kiểm soát lưu thông và đồng bộ hóa. Lớp liên kết dữ liệu bên phía nhận thông tin sẽ dựa vào các thông tin này để xác định tính chính xác của dữ liệu, sắp xếp các khung lại theo đúng trình tự và khôi phục lại thông tin để chuyển tiếp lên lớp trên nó.

[FIGURE:p24_1 | img:page_060.png]
**Hình 2.4.1:** Cấu trúc khung dữ liệu (Frame Structure)
*   **Cấu trúc:** Khung dữ liệu bao gồm: Preamble (Tiền tố), Start Frame Delimiter (SFD), Destination Address (Địa chỉ đích), Source Address (Địa chỉ nguồn), Length (Chiều dài), Data (Dữ liệu), FCS (Kiểm tra sai số), End Frame Delimiter (EFD).
*   **Nhãn chữ:** Các nhãn chữ bao gồm: Dest Addr, Src Addr, Length, Data, FCS, EFD.
*   **Thứ tự:** Theo thứ tự từ trái sang phải: Preamble -> SFD -> Dest Addr -> Src Addr -> Length -> Data -> FCS -> EFD.

[FIGURE:p24_2 | img:page_060.png]
**Hình 2.4.2:** Sơ đồ hoạt động của lớp liên kết dữ liệu
*   **Cấu trúc:** Sơ đồ hiển thị luồng dữ liệu từ lớp mạng (Network Layer) xuống lớp liên kết dữ liệu (Data Link Layer), sau đó xuống lớp vật lý (Physical Layer).
*   **Nhãn chữ:** Các nhãn chữ bao gồm: Network Layer, Data Link Layer, Physical Layer, Frame, Packet.
*   **Thứ tự:** Dữ liệu đi từ trên xuống dưới qua các lớp theo chiều dọc của sơ đồ.

[FIGURE:p24_3 | img:page_060.png]
**Hình 2.4.3:** Mô hình OSI và vị trí của lớp liên kết dữ liệu
*   **Cấu trúc:** Sơ đồ mô hình OSI gồm 7 lớp từ trên xuống dưới: Application, Presentation, Session, Transport, Network, Data Link, Physical.
*   **Nhãn chữ:** Các lớp được đánh số từ 7 đến 1. Lớp liên kết dữ liệu nằm ở vị trí thứ 2 từ dưới lên.
*   **Thứ tự:** Các lớp được liệt kê từ trên xuống dưới: 7, 6, 5, 4, 3, 2, 1.

[FIGURE:p24_4 | img:page_060.png]
**Hình 2.4.4:** So sánh MAC và LLC
*   **Cấu trúc:** Bảng so sánh hai lớp con của lớp liên kết dữ liệu.
*   **Nhãn chữ:** MAC (Medium Access Control), LLC (Logical Link Control).
*   **Thứ tự:** Hai cột so sánh song song.

| Đặc điểm | MAC (Medium Access Control) | LLC (Logical Link Control) |
| :--- | :--- | :--- |
| **Chức năng chính** | Điều khiển truy nhập môi trường truyền dẫn | Điều khiển liên kết logic, quản lý địa chỉ |
| **Phạm vi hoạt động** | Hoạt động tại mức vật lý, quản lý việc chia sẻ kênh truyền | Hoạt động tại mức liên kết dữ liệu, độc lập với phương thức truyền dẫn |
| **Định dạng khung** | Xác định định dạng khung cụ thể cho phương thức truyền dẫn (ví dụ: Ethernet, Token Ring) | Định dạng khung chung, độc lập với phương thức truyền dẫn |
| **Địa chỉ** | Sử dụng địa chỉ vật lý (MAC address) | Có thể sử dụng địa trị logic hoặc địa chỉ vật lý |
| **Kiểm tra sai số** | Không thực hiện kiểm tra sai số (FCS) | Có thể thực hiện kiểm tra sai số (FCS) |
| **Khả năng mở rộng** | Phụ thuộc vào phương thức truyền dẫn cụ thể | Có khả năng mở rộng, thích ứng với nhiều phương thức truyền dẫn khác nhau |
| **Ví dụ** | CSMA/CD (Ethernet), Slotted ALOHA (Token Ring) | IEEE 802.2 (LLC header) |

[FIGURE:p24_5 | img:page_060.png]
**Hình 2.4.5:** Quy trình trao đổi dữ liệu giữa hai trạm
*   **Cấu trúc:** Sơ đồ minh họa quy trình trao đổi dữ liệu giữa hai trạm (Station A và Station B) qua môi truyền dẫn.
*   **Nhãn chữ:** Station A, Station B, Medium, Frame, ACK (Acknowledgment).
*   **Thứ tự:** Station A gửi Frame -> Môi truyền dẫn -> Station B nhận
