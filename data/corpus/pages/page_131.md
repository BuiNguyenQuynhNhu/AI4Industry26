<!-- PAGE 131 | SOURCE page_131.png | ENGINE qwen_vl -->
# Chương 3: Các thành phần hệ thống mạng

## 3.1. Giao diện bus cho PLC với module truyền thông

Bus hệ thống (VD: Ethernet)

PLC

| PS | CPU | IM | IM | DI | DO | AI | AO |
|----|-----|----|----|----|----|----|----|

Bus trường (VD: Profibus-DP)

**Hình 3.12:** Giao diện bus cho PLC với module truyền thông

### 3.1.1. Ví dụ sơ đồ bề mặt các module giao diện mạng

**SN 321** (Cáp đồng trục)

**SN322** (Cáp quang)

**SN 323** (Cáp đồng trục/cáp quang)

**Hình 3.13:** Ví dụ sơ đồ bề mặt các module giao diện mạng

## CPU tích hợp giao diện mạng

Bên cạnh phương pháp thực hiện thành phần giao diện mạng của một thiết bị dưới dạng một module tách rời, có một bộ vi xử lý riêng như giới thiệu trên đây thì một giải pháp kinh tế cho các thiết bị điều khiển khá trình là lợi dụng chính CPU cho việc xử lý truyền thông. Các vi mạch giao diện mạng cũng như phần mềm xử lý giao thức được tích hợp sẵn trong CPU. Phương pháp này thích hợp cho cả các PLC có cấu trúc module và cấu trúc gọn nhẹ. Hình 3.14 minh họa việc ghép nối bus trường cho PLC bằng giải pháp sử dụng một loại CPU thích hợp, ví dụ có sẵn một cổng PROFIBUS-DP.
