<!-- PAGE 5 | SOURCE page_005.png | ENGINE qwen_vl -->
# Chương 1: Tổng quan về hệ thống Bus

## 1.1. Khái niệm cơ bản

Hệ thống Bus là một phương thức truyền thông giữa các thiết bị ngoại vi và bộ xử lý trung tâm trong máy tính, cũng như giữa các thiết bị ngoại vi với nhau. Trong hệ thống này, tất cả các thiết bị đều chia sẻ chung một đường truyền dữ liệu duy nhất.

### 1.1.1. Cấu trúc của hệ thống Bus

Hệ thống Bus bao gồm ba thành phần chính:
*   **Bus dữ liệu (Data Bus):** Là đường truyền dùng để truyền dữ liệu từ bộ nhớ hoặc bộ xử lý đến thiết bị ngoại vi và ngược lại.
*   **Bus địa chỉ (Address Bus):** Là đường truyền dùng để truyền địa chỉ của ô nhớ hoặc thiết bị ngoại vi mà bộ xử lý muốn truy cập.
*   **Bus điều khiển (Control Bus):** Là đường truyền dùng để truyền các tín hiệu điều khiển như Read (Đọc), Write (Viết), Interrupt (Phá vỡ), Acknowledge (Xác nhận), v.v.

Các bus này thường được kết nối vào một bộ điều khiển chung gọi là **Bus Controller** hoặc **System Bus**.

```markdown
| Thành phần | Chức năng chính |
| :--- | :--- |
| Bus Dữ liệu | Truyền dữ liệu (D) |
| Bus Địa chỉ | Truyền địa chỉ (A) |
| Bus Điều khiển | Truyền tín hiệu điều khiển (R, W, INT, ACK...) |
| Bus Controller | Quản lý giao tiếp giữa các bus và thiết bị |
```

## 1.1.2. Các loại Bus phổ biến

Có nhiều loại Bus khác nhau tùy thuộc vào yêu cầu về tốc độ, khoảng cách và ứng dụng cụ thể. Một số loại Bus phổ biến bao gồm:

*   **Bus hệ thống máy tính:** Như ISA, EISA, PCI, VESA Local Bus, AGP, USB, FireWire, PCIe.
*   **Bus công nghiệp:** Như RS-232, RS-485, CAN, Profibus, Modbus, AS-i.
*   **Bus mạng:** Như Ethernet (IEEE 802.3), Token Ring, FDDI, Wi-Fi (IEEE 802.11).

## 1.1.3. Nguyên lý hoạt động

Nguyên lý hoạt động cơ bản của hệ thống Bus dựa trên việc chia sẻ đường truyền. Khi một thiết bị muốn gửi dữ liệu, nó sẽ:
1.  Gửi địa chỉ của ô nhớ hoặc thiết bị đích qua Bus địa chỉ.
2.  Gửi tín hiệu điều khiển (ví dụ: Read) qua Bus điều khiển.
3.  Thiết bị đích nhận tín hiệu, kiểm tra địa chỉ và nếu khớp thì sẽ trả dữ liệu về qua Bus dữ liệu.

Quá trình này diễn ra tuần tự và cần sự phối hợp chặt chẽ giữa các thành phần trong hệ thống Bus.

## 1.1.4. Ưu điểm và hạn chế

**Ưu điểm:**
*   Đơn giản về mặt kiến trúc, dễ triển khai và bảo trì.
*   Chi phí thấp so với các giải pháp truyền thông độc lập.
*   Phù hợp cho các ứng dụng yêu cầu tốc độ cao trong phạm vi hẹp (như trong máy tính).

**Hạn chế:**
*   Tốc độ giảm khi số lượng thiết bị kết nối tăng lên do phải chia sẻ đường truyền.
*   Khó mở rộng phạm vi truyền dẫn xa.
*   Dễ bị nhiễu điện từ ảnh hưởng đến chất lượng truyền thông.

## 1.1.5. So sánh các loại Bus

Để hiểu rõ hơn về sự khác biệt giữa các loại Bus, ta có thể tham khảo bảng sau:

```markdown
| Tiêu chí | Bus Hệ thống Máy tính | Bus Công nghiệp | Bus Mạng |
| :--- | :--- | :--- | :--- |
| Môi trường sử dụng | Trong máy tính | Trong nhà máy, xí nghiệp | Trên đường truyền dài, mạng lưới |
| Tốc độ truyền | Cao (MHz - GHz) | Thấp đến Trung bình (kbit/s - Mbps) | Đa dạng (từ kbit/s đến Gbps) |
| Khoảng cách | Ngắn (cm - m) | Trung bình đến Dài (m - km) | Rất dài (km - toàn cầu) |
| Bảo vệ chống nhiễu | Yếu | Mạnh (dùng cặp xoắn đôi, đồng trục) | Mạnh (dùng cáp đặc biệt, repeater) |
| Chi phí | Cao | Thấp đến Trung bình | Trung bình đến Cao |
```

## 1.1.6. Kết luận chương

Chương này đã giới thiệu khái niệm cơ bản về hệ thống Bus, cấu trúc của nó, các loại Bus phổ biến, nguyên lý hoạt động, ưu nhược điểm và so sánh giữa các loại Bus. Những kiến thức nền tảng này là cơ sở để hiểu sâu hơn về các hệ thống Bus chuyên dụng trong các lĩnh vực khác nhau như công nghiệp, y tế, hàng không vũ trụ, v.v.
