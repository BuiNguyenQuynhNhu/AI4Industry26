<!-- PAGE 194 | SOURCE page_194.png | ENGINE qwen_vl -->
# 4.3 DeviceNet

*   **Change of State (Thay đổi trạng thái):** Dữ liệu được gửi mỗi khi giá trị của chúng thay đổi hoặc đồng hồ cảnh giới nhíp tim (**Heartbeat-Timer**) báo timeout.

Trong cơ chế giao tiếp kiểu chủ/tử của DeviceNet, khái niệm "Predefined Master/Slave Connection Set" được dùng để chỉ một tập hợp các mối quan hệ chủ/tử được định nghĩa trước với các dịch vụ tương ứng. Hai nhóm thông báo đầu được sử dụng với cấu trúc mã căn cước được mô tả trong bảng 4.6.

## Bảng 4.6: Mã căn cước DeviceNet trong giao tiếp chủ/tử

| Các bit của mã căn cước | | | | | | | | | | | Thông báo |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| 0 | ID thông báo | MAC-ID nguồn | | | | | | | | Thông báo nhóm 1 |
| 0 | 1 | 1 | 0 | 1 | | | | | | MAC-ID nguồn | Thông báo thay đổi trạng thái I/O của trạm tới hoặc thông báo tuần hoàn |
| 0 | 1 | 1 | 1 | 0 | | | | | | MAC-ID nguồn | Thông báo đáp ứng quét bit I/O của trạm tới |
| 0 | 1 | 1 | 1 | 1 | | | | | | MAC-ID nguồn | Đáp ứng của trạm tới khi được hỏi tuần tự I/O hoặc thông báo xác nhận thay đổi trạng thái, thông báo xác nhận tuần hoàn |
| 1 | 0 | | | | | | | | | MAC-ID | ID thông báo | Thông báo nhóm 2 |
| 1 | 0 | MAC-ID nguồn | 0 | 0 | 0 | | | | | | Thông báo quét bit I/O của trạm chủ |
| 1 | 0 | MAC-ID nguồn | 0 | 0 | 1 | | | | | | Dự trữ sử dụng cho trạm chủ |
| 1 | 0 | MAC-ID đích | 0 | 1 | 0 | | | | | | Đáp ứng của trạm chủ với thông báo thay đổi trạng thái hoặc thông báo xác nhận tuần hoàn |
| 1 | 0 | MAC-ID nguồn | 0 | 1 | 1 | | | | | | Thông báo đáp ứng rõ ràng (đọc hoặc ghi một số thuộc tính nhất định), hoặc đáp ứng không nói I/O của trạm tới (có thể dùng để gửi thông báo nhíp tim, thông báo shutdown thiết bị) |
| 1 | 0 | MAC-ID đích | 1 | 0 | 0 | | | | | | Thông báo yêu cầu rõ ràng của trạm chủ để đọc hoặc ghi một số thuộc tính nhất định |
| 1 | 0 | MAC-ID đích | 1 | 0 | 1 | | | | | | Lệnh hỏi tuần tự I/O, thay đổi trạng thái hoặc thông báo tuần hoàn của trạm chủ |
| 1 | 0 | MAC-ID đích | 1 | 1 | 0 | | | | | | Thông báo yêu cầu rõ ràng, không nói I/O của trạm chủ để cấp phát hoặc giải phóng một đường nối (dự trữ) |
| 1 | 0 | MAC-ID đích | 1 | 1 | 1 | | | | | | Thông báo kiểm tra sự trùng lặp địa chi MAC-ID |
