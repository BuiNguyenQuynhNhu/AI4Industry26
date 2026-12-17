<!-- PAGE 167 | SOURCE page_167.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

Tùy theo phạm vi chức năng, kiểu dịch vụ thực hiện, người ta phân biệt các kiểu thiết bị DP như sau:

*   **Trạm chủ DP cấp 1 (DP-Master Class 1, DPM1):** Các thiết bị thuộc kiểu này trao đổi dữ liệu với các trạm tớ theo một chu trình được qui định. Thông thường, đó là các bộ điều khiển trung tâm, ví dụ PLC hoặc PC, hoặc các module thuộc bộ điều khiển trung tâm.
*   **Trạm chủ DP cấp 2 (DP-Master Class 2, DPM2):** Các máy lập trình, công cụ cấu hình và vận hành, chẩn đoán hệ thống bus. Bên cạnh các dịch vụ của cấp 1, các thiết bị này còn cung cấp các hàm đặc biệt phục vụ đặt cấu hình hệ thống, chẩn đoán trạng thái, truyền nạp chương trình,v.v...
*   **Trạm tớ DP (DP-Slave):** Các thiết bị tớ không có vai trò kiểm soát truy nhập bus, vì vậy chỉ cần thực hiện một phần nhỏ các dịch vụ so với một trạm chủ. Thông thường, đó là các thiết bị vào/ra hoặc các thiết bị trường (truyền động, HMI, van, cảm biến) hoặc các bộ điều khiển phân tán. Một bộ điều khiển PLC (với các vào/ra tập trung) cũng có thể đóng vai trò là một trạm tớ thông minh.

Trong thực tế, một thiết bị có thể thuộc một kiểu riêng biệt nói trên, hoặc phối hợp chức năng của hai kiểu. Ví dụ, một thiết bị có thể phối hợp chức năng của DPM1 với DPM2, hoặc trạm tớ với DPM1.

Việc đặt cấu hình hệ thống được thực hiện bằng các công cụ (phần mềm). Thông thường, một công cụ cấu hình cho phép người sử dụng bổ sung và tham số hóa nhiều loại thiết bị của cùng một nhà sản xuất một cách tương đối đơn giản, bởi các thông tin tính năng cần thiết của các thiết bị này đã được đưa vào cơ sở dữ liệu của công cụ cấu hình. Còn với thiết bị của các hãng khác, công cụ cấu hình đòi hỏi tập tin mô tả đi kèm, gọi là tập tin GSD (*Geräte-stammmdaten*).

## Đặc tính vận hành hệ thống

Chuẩn DP mô tả chi tiết đặc tính vận hành hệ thống để đảm bảo tính tương thích và khả năng thay thế lẫn nhau của các thiết bị. Trước hết, đặc tính vận hành của hệ thống được xác định qua các trạng thái hoạt động của các thiết bị chủ:

*   **STOP:** Không truyền dữ liệu sử dụng giữa trạm chủ và trạm tớ, chỉ có thể chẩn đoán và tham số hóa.
