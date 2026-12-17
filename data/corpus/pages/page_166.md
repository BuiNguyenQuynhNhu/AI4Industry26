<!-- PAGE 166 | SOURCE page_166.png | ENGINE qwen_vl -->
# 4.1 PROFIBUS

PROFIBUS. Giao thức PROFIBUS-DP được chia thành ba phiên bản với các ký hiệu DP-V0, DP-V1 và DP-V2.

**Phiên bản DP-V0** qui định các chức năng DP cơ sở, bao gồm:

*   Trao đổi dữ liệu tuần hoàn
*   Chẩn đoán trạm, module và kênh
*   Hỗ trợ đặt cấu hình với tập tin GSD.

**Phiên bản DP-V1** bao gồm các chức năng của DP-V0 và các chức năng DP mở rộng, trong đó có:

*   Trao đổi dữ liệu không tuần hoàn giữa PC hoặc PLC với các trạm tớ
*   Tích hợp khả năng cấu hình với các kỹ thuật hiện đại EDD (Electronic Device Description) và FDT (Field Device Tool)
*   Các khối chức năng theo chuẩn IEC 61131-3
*   Giao tiếp an toàn (PROFIsafe)
*   Hỗ trợ cảnh báo và báo động.

**Phiên bản DP-V2** mở rộng DP-V1 với các chức năng sau đây:

*   Trao đổi dữ liệu giữa các trạm tới theo cơ chế chào hàng/dặt hàng (publisher/subscriber)
*   Chế độ giao tiếp đồng thời
*   Đồng bộ hóa đồng hồ và đóng dấu thời gian
*   Hỗ trợ giao tiếp qua giao thức HART
*   Truyền nạp các vùng nhớ lên và xuống
*   Khả năng dự phòng.

Các phiên bản DP được mô tả chi tiết trong chuẩn IEC 61158. Phần dưới đây chỉ giới thiệu một cách sơ lược các điểm quan trọng.

## Cấu hình hệ thống và kiểu thiết bị

PROFIBUS-DP cho phép sử dụng cấu hình một trạm chủ (Mono-Master) hoặc nhiều trạm chủ (Multi-Master). Cấu hình hệ thống định nghĩa số trạm, gán các địa chỉ trạm cho các địa chỉ vào/ra, tính nhất quán dữ liệu vào/ra, khuôn dạng các thông báo chẩn đoán và các tham số bus sử dụng. Trong cấu hình nhiều chủ, tất cả các trạm chủ đều có thể đọc ảnh dữ liệu đầu vào/ra của các trạm tớ. Tuy nhiên, duy nhất một trạm chủ được quyền ghi dữ liệu đầu ra.
