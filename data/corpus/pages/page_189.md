<!-- PAGE 189 | SOURCE page_189.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì số trang được ghi trên hình ảnh là **174**, trong khi bạn yêu cầu số hóa trang **189**.

Dưới đây là nội dung đã được chuyển đổi từ trang 174 (hình ảnh cung cấp) sang Markdown theo đúng quy tắc của bạn:

```markdown
# Chương 4: Các hệ thống bus tiêu biểu

## 4.3 DeviceNet

DeviceNet là một hệ thống bus được hãng Allen-Bradley phát triển dựa trên cơ sở của CAN, dùng nối mạng cho các thiết bị đơn giản ở cấp chấp hành. Sau này, chuẩn DeviceNet đã được chuyển sang dạng mở dưới sự quản lý của hiệp hội ODVA (Open DeviceNet Vendor Association) và được dự thảo chuẩn hóa IEC 62026-3.

DeviceNet không chỉ thuần là chuẩn giao thức cho lớp ứng dụng của CAN, mà còn bổ sung một số chi tiết thực hiện lớp vật lý và đưa ra các phương thức giao tiếp kiểu tay đôi (Peer-to-Peer) hoặc chủ/tổ (Master/Slave). Cấu trúc mạng là đường trục/dường nhánh, trong đó chiều dài đường nhánh hạn chế dưới 6 m. Ba tốc độ truyền được qui định là 125 kbit/s, 250 kbit/s và 500 kbit/s, tương ứng với các chiều dài tối đa của đường trục là 500 m, 250 m và 100 m.

Một mạng DeviceNet cho phép ghép nối tối đa 64 trạm. Khác với CAN, mỗi thành viên trong một mạng DeviceNet được đặt một địa chỉ trong khoảng từ 0-63, được gọi là MAC-ID (Medium Access Control Identifier). Việc bổ sung hay bỏ đi một trạm có thể thực hiện ngay trong khi mạng còn đóng nguồn.

### 4.3.1 Cơ chế giao tiếp

Một mạng DeviceNet hoạt động dựa trên mô hình nhà sản xuất/người tiêu dùng (producer/consumer). Trong các bài toán điều khiển, mô hình này cho phép các hình thức giao tiếp như sau:

*   **Điều khiển theo sự kiện:** Một thiết bị chỉ gửi dữ liệu mỗi khi dữ liệu có thay đổi.
*   **Điều khiển theo thời gian:** Một thiết bị có thể gửi dữ liệu một cách tuần hoàn theo chu kỳ do người sử dụng đặt.
*   **Gửi đồng loạt:** Thông báo được gửi đồng thời tới tất cả hoặc một nhóm các thiết bị.
*   **Hỏi tuần tự:** Phương pháp cổ điển cho các hệ thống có cấu hình chủ/tổ (một trạm chủ).

Việc đặt cấu hình và tham số cho các thiết bị trong khi đưa vào hoạt động cũng như trong khi vận hành không gây ảnh hưởng đáng kể tới tính
```
