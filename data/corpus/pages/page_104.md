<!-- PAGE 104 | SOURCE page_104.png | ENGINE qwen_vl -->
# 2.8 Kỹ thuật truyền dẫn

## 89

### Hình 2.37: Sơ đồ giắc cắm RS-232 loại DB-25

**Chế độ làm việc**

Chế độ làm việc của hệ thống RS-232 là hai chiều toàn phần (*full-duplex*), tức là hai thiết bị tham gia cùng có thể thu và phát tín hiệu cùng một lúc. Như vậy, việc thực hiện truyền thông cần tối thiểu 3 dây dẫn - trong đó hai dây tín hiệu nối chéo các đầu thu phát của hai trạm và một dây đất, như a minh họa. Với cấu hình tối thiểu này, việc đảm bảo độ an toàn truyền dẫn tín hiệu thuộc về trách nhiệm của phần mềm.

Hình 2.38b minh họa một ví dụ ghép nối trực tiếp giữa hai thiết bị thực hiện chế độ bắt tay (*handshake mode*) không thông qua modem. Qua việc sử dụng các dây dẫn DTR và DSR, độ an toàn giao tiếp sẽ được đảm bảo. Trong trường hợp này, các chân RTS và CTS được nối ngắn. Lưu ý rằng, trong trường hợp truyền thông qua modem, cấu hình ghép nối sẽ khác một chút.

| Số chân | Chức năng |
| :--- | :--- |
| 1 | Shield |
| 2 | TxD |
| 3 | RxD |
| 4 | RTS |
| 5 | CTS |
| 6 | DSR |
| 7 | GND |
| 8 | DCD |
| 9 | Dự trữ |
| 10 | Dự trữ |
| 11 | Không sử dụng |
| 12 | DCD thứ cấp |
| 13 | CTS thứ cấp |
| 14 | TxD thứ cấp |
| 15 | Định thời phản từ tín hiệu phát |
| 16 | RxD thứ cấp |
| 17 | Định thời phản từ tín hiệu thu |
| 18 | Loopback cực bộ |
| 19 | RTS thứ cấp |
| 20 | DTR |
| 21 | Loopback xa/ Phát hiện c. lượng tin hiệu |
| 22 | RI |
| 23 | Chọn tốc độ truyền |
| 24 | Định thời phản từ tín hiệu thu |
| 25 | Chế độ thủ |

[FIGURE:p104_f1 | img:page_104.png]
Sơ đồ giắc cắm RS-232 loại DB-25. Các chân được đánh số từ 1 đến 25. Các chân chính bao gồm TxD (chân 2), RxD (chân 3), RTS (chân 4), CTS (chân 5), DSR (chân 6), GND (chân 7), DCD (chân 8) và RI (chân 22). Các chân còn lại phục vụ cho các chức năng phụ trợ như định thời phản từ, loopback, chọn tốc độ truyền và dự trữ.

[FIGURE:p104_f2 | img:page_104.png]
Sơ đồ kết nối trực tiếp giữa hai thiết bị sử dụng chế độ bắt tay (handshake mode). Các đường dây dẫn bao gồm TxD, RxD, DTR, DSR, RTS và CTS được nối chéo để thiết lập giao tiếp hai chiều toàn phần.
