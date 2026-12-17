<!-- PAGE 13 | SOURCE page_013.png | ENGINE qwen_vl -->
# Chương 2: Các phương tiện truyền dẫn

## Mục 2.1: Mã hóa tín hiệu số

### Tiểu mục 2.1.1: Nguyên lý mã hóa NRZ và RZ

Hình 2.27 minh họa so sánh giữa mã hóa bit NRZ (Non-Return-to-Zero) và RZ (Return-to-Zero). Trong đó, NRZ giữ mức điện áp trong cả chu kỳ bit, còn RZ quay về mức 0 giữa hai nửa chu kỳ của mỗi bit.

[FIGURE:p2_1_1 | img:page_013.png]
**Mô tả:** Hình vẽ so sánh sóng hình vuông của tín hiệu NRZ và RZ.
*   **Nhãn chữ:** "NRZ" (mức cao duy nhất), "RZ" (mức cao rồi xuống thấp giữa bit).
*   **Thứ tự:** So sánh trực quan sự khác biệt về độ rộng xung.

### Tiểu mục 2.1.2: Mã hóa Manchester và AFP

Hình 2.28 trình bày mã hóa Manchester-II (chuyển đổi biên độ) và AFP (Amplitude Phase Frequency - chuyển đổi pha/tần số). Manchester-II sử dụng sự chuyển đổi biên độ để biểu thị bit 0 và 1. AFP sử dụng sự thay đổi tần số hoặc pha.

[FIGURE:p2_1_2 | img:page_013.png]
**Mô tả:** So sánh cấu trúc sóng của Manchester-II và AFP.
*   **Nhãn chữ:** "Manchester-II", "AFP".
*   **Cấu trúc:** Hiển thị các đỉnh sóng và sự chuyển mức.

### Tiểu mục 2.1.3: Mã hóa dịch tần số FSK

Hình 2.29 mô tả mã hóa dịch tần số FSK (Frequency Shift Keying). Tín hiệu được điều chế bằng cách thay đổi tần số của sóng mang dựa trên giá trị bit (0 hoặc 1).

[FIGURE:p2_1_3 | img:page_013.png]
**Mô tả:** Biểu đồ FSK với hai tần số khác nhau tương ứng cho bit 0 và 1.
*   **Nhãn chữ:** "FSK", "Tần số f1", "Tần số f2".
*   **Thứ tự:** Chu kỳ lặp lại của các xung ở hai tần số.

## Mục 2.2: Truyền dẫn không đối xứng

### Tiểu mục 2.2.1: Cấu hình 3 kênh, 4 dây dẫn

Hình 2.30 mô tả cấu hình truyền dẫn không đối xứng gồm 3 kênh và 4 dây dẫn. Đây là một dạng kết nối thường gặp trong các hệ thống truyền dẫn chuyên dụng.

[FIGURE:p2_2_1 | img:page_013.png]
**Mô tả:** Sơ đồ khối kết nối 3 kênh và 4 dây dẫn.
*   **Nhãn chữ:** "3 kênh", "4 dây dẫn".
*   **Cấu trúc:** Phân chia các đường truyền riêng biệt.

### Tiểu mục 2.2.2: Cấu hình 3 kênh, 7 dây dẫn

Hình 2.31 trình bày cấu hình truyền dẫn chèn lệch đối xứng với 3 kênh và 7 dây dẫn. Cấu hình này cung cấp nhiều hơn các đường truyền so với phiên bản 4 dây dẫn.

[FIGURE:p2_2_2 | img:page_013.png]
**Mô tả:** Sơ đồ khối kết nối 3 kênh và 7 dây dẫn.
*   **Nhãn chữ:** "3 kênh", "7 dây dẫn".
*   **Cấu trúc:** Phân chia chi tiết các đường truyền.

## Mục 2.3: Điện áp chênh lệch đầu ra và điện áp lệch

### Tiểu mục 2.3.1: Điện áp chênh lệch đầu ra $V_{OD}$ và điện áp lệch $V_{OS}$

Hình 2.32 minh họa mối quan hệ giữa điện áp chênh lệch đầu ra ($V_{OD}$) và điện áp lệch ($V_{OS}$). Đây là các thông số quan trọng để đánh giá chất lượng tín hiệu truyền dẫn.

[FIGURE:p2_3_1 | img:page_013.png]
**Mô tả:** Đồ thị biểu diễn mối tương quan giữa $V_{OD}$ và $V_{OS}$.
*   **Nhãn chữ:** "$V_{OD}$", "$V_{OS}$".
*   **Cấu trúc:** Đường cong hoặc điểm dữ liệu biểu thị sự biến thiên.

### Tiểu mục 2.3.2: Điện áp chế độ chung $V_{CM}$ và điện áp lệch đất $V_{GPD}$

Hình 2.33 mô tả điện áp chế độ chung ($V_{CM}$) và điện áp lệch đất ($V_{GPD}$). Các tham số này giúp đảm bảo tính tương thích điện từ và an toàn cho thiết bị.

[FIGURE:p2_3_2 | img:page_013.png]
**Mô tả:** Đồ thị biểu diễn điện áp chế độ chung và điện áp lệch đất.
*   **Nhãn chữ:** "$V_{CM}$", "$V_{GPD}$".
*   **Cấu trúc:** Phân tích các mức điện áp trong hệ thống.

## Mục 2.4: Giao tiếp giữa hai máy tính qua Modem và RS-232

### Tiểu mục 2.4.1: Quy định trạng thái logic của tín hiệu RS-232

Hình 2.34 và 2.35 trình bày quy định trạng thái logic của tín hiệu RS-232. Trạng thái logic quyết định việc nhận biết dữ liệu và kiểm soát dòng truyền.

[FIGURE:p2_4_1 | img:page_013.png]
**Mô tả:** Sơ đồ giao tiếp giữa hai máy tính thông qua Modem và RS-232.
*   **Nhãn chữ:** "Modem", "RS-232".
*   **Cấu trúc:** Kết nối vật lý và logic giữa hai thiết bị.

[FIGURE:p2_4_2 | img:page_013.png]
**Mô tả:** Bảng quy định trạng thái logic của tín hiệu RS-232.
*   **Nhãn chữ:** "Logic High", "Logic Low".
*   **Cấu trúc:** Bảng so sánh trạng thái logic.

### Tiểu mục 2.4.2: Sơ đồ giác cắm và chiều tín hiệu RS-232 loại DB-9

Hình 2.36 mô tả sơ đồ giác cắm và chiều tín hiệu của cổng RS-232 loại DB-9. Đây là chuẩn phổ biến cho các thiết bị ngoại vi.

[FIGURE:p2_4_3 | img:page_013.png]
**Mô tả:** Sơ đồ giác cắm RS-232 loại DB-9.
*   **Nhãn chữ:** "Pin", "GND", "TXD", "RXD", "RTS
