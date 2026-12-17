<!-- PAGE 48 | SOURCE page_048.png | ENGINE qwen_vl -->
# Chương 2 Cấu trúc mạng

## Mục 2.3 Cấu trúc mạng

Để tăng số trạm cũng như phạm vi của một mạng đồng nhất có thể dùng các bộ lặp (repeater). Trong trường hợp các mạng con này hoàn toàn khác loại thì phải dùng tới các bộ liên kết mạng khác như bridge, router và gateway. Một số hệ thống cho phép xây dựng cấu trúc cây cho một mạng đồng nhất là LonWorks, DeviceNet và AS-i.

[FIGURE:p23_f1 | img:page_048.png]

**Hình 2.13:** Cấu trúc cây

## Mục 2.4 Kiến trúc giao thức

Đối với mỗi hệ thống truyền thông, kiến trúc giao thức là cơ sở cho việc tìm hiểu các dịch vụ cũng như hình thức giao tiếp trong hệ thống. Kiến trúc giao thức là một vấn đề tương đối trừu tượng, vì vậy cần được trình bày kỹ lưỡng dưới đây.

### Tiểu mục 2.4.1 Dịch vụ truyền thông

Một hệ thống truyền thông cung cấp dịch vụ truyền thông cho các thành viên tham gia nối mạng. Các dịch vụ đó được dùng cho việc thực hiện các nhiệm vụ khác nhau như trao đổi dữ liệu, báo cáo trạng thái, tạo lập cấu hình và tham số hóa thiết bị trường, giám sát thiết bị và cài đặt chương trình. Các dịch vụ truyền thông từ nhà cung cấp hệ thống truyền thông thực hiện bằng phần cứng hoặc phần mềm. Việc khai thác các dịch vụ đó từ phía người sử dụng phải thông qua phần mềm giao diện mạng, để tạo lập các chương trình ứng phần mềm dùng, ví dụ chương trình điều khiển, giao diện người-máy (HMI) và điều khiển giám sát (SCADA). Các giao diện mạng này có thể được cài đặt sẵn trên các công cụ phần mềm chuyên dụng (ví dụ phần mềm lập trình PLC, phần mềm SCADA, phần
