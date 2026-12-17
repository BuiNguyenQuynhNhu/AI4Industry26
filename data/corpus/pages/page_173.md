<!-- PAGE 173 | SOURCE page_173.png | ENGINE qwen_vl -->
158 Chương 4: Các hệ thống bus tiêu biểu

hại, dễ cháy nổ thuộc kiểu bảo vệ "an toàn riêng" (EEx ia/ib) hoặc "đóng kín" (EEx d).

## Kiến trúc giao thức

Xét theo mô hình qui chiếu OSI, PROFIBUS-PA giống hoàn toàn PROFIBUS-DP từ lớp liên kết dữ liệu (FDL) trở lên. Vì vậy việc ghép nối giữa hai hệ thống có thể thực hiện đơn giản qua các bộ chuyển đổi (DP/PA-Link hoặc DP/PA-Coupler), như được minh họa trên Hình 4.9. Mỗi thiết bị trường PA cũng được coi như một DP-Slave. Các giá trị đo, giá trị điều khiển và trạng thái của các thiết bị trường PA trao đổi tuần hoàn với DP-Master (DPM1) qua các chức năng DP cơ sở (DP-V0). Mặt khác, các dữ liệu không tuần hoàn như tham số thiết bị, chế độ vận hành, thông tin báo đường và chẩn đoán được trao đổi với các công cụ phát triển (DPM2) qua các chức năng DP mở rộng (DP-V1). Bên cạnh các chức năng DP chuẩn, PA còn bổ sung một hàm quản trị hệ thống có đồng bộ hóa thời gian.

<!-- Image (120, 438, 952, 686) -->

Hình 4.9: Cấu hình ghép nối PROFIBUS-DP/PA

### Giao diện bus an toàn riêng (EEx ia/ib)

Các yêu cầu cụ thể đặt ra cho một giao diện bus PROFIBUS-PA an toàn riêng bao gồm:

* Một đoạn mạng chỉ được phép có một nguồn nuôi tích cực.

7 "intrinsically safe"
8 "encapsulation"
