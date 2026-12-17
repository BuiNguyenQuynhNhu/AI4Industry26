<!-- PAGE 152 | SOURCE page_152.png | ENGINE qwen_vl -->
# 4.1 PROFIBUS

* Cấu trúc đường thẳng kiểu đường trục/dường nhánh (*trunk-line/drop-line*) hoặc *daisy-chain*, trong đó các tốc độ truyền từ 1,5 Mbit/s trở lên yêu cầu cấu trúc *daisy-chain*.
* Cấp truyền được sử dụng là đôi dây xoắn có bảo vệ (STP). Hiệp hội PI khuyến cáo dùng cấp loại A.
* Trở kết thúc có dạng tin cậy (*fail-safe biasing*) với các điện trở lần lượt là $390\Omega - 220\Omega - 390\Omega$.
* Chiều dài tối đa của một đoạn mạng từ 100 đến 1200m, phụ thuộc vào tốc độ truyền được lựa chọn. Quan hệ giữa tốc độ truyền và chiều dài tối đa của một đoạn mạng được tóm tắt trong bảng 4.1.
* Số lượng tối đa các trạm trong mỗi đoạn mạng là 32. Có thể dùng tối đa 9 bộ lặp tức 10 đoạn mạng. Tổng số trạm tối đa trong một mạng là 126.
* Chế độ truyền tải không đồng bộ và hai chiều không đồng thời.
* Phương pháp mã hóa bit NRZ.

## Bảng 4.1: Chiều dài tối đa của một đoạn mạng PROFIBUS (cấp STP loại A)

| Tốc độ (kbit/s) | 9,6/19,2/45,45/93,75 | 187.5 | 500 | 1500 | 3000/6000/12000 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Chiều dài (mét)** | **1200** | **1000** | **400** | **200** | **100** |

Về giao diện cơ học cho các bộ nối, loại D-Sub 9 chân được sử dụng phổ biến nhất với cấp bảo vệ IP20. Trong trường hợp yêu cầu cấp bảo vệ IP65/67, có thể sử dụng một trong các loại sau đây:

* Bộ nối tròn M12 theo chuẩn IEC 947-5-2
* Bộ nối Han-Brid theo khuyến cáo của DESINA
* Bộ nối kiểu lai của Siemens.

### Truyền dẫn với RS-485IS

Một trong những ưu điểm của RS-485 là cho phép truyền tốc độ cao, vì thế nó được phát triển để có thể phù hợp với môi trường đòi hỏi an toàn cháy nổ. Với RS-485IS (*IS: Intrinsicly Safe*), tổ chức PNO đã đưa ra các chỉ dẫn và các qui định ngặt nghèo về mức điện áp và mức dòng tiêu thụ của các thiết bị làm cơ sở cho các nhà cung cấp. Khác với mô hình FISCO chỉ cho phép một nguồn tích cực an toàn riêng, ở đây mỗi trạm đều là một nguồn tích cực. Khi ghép nối tất cả các nguồn tích cực, dòng tổng cộng của
