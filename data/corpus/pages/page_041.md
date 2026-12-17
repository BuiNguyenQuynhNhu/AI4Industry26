<!-- PAGE 41 | SOURCE page_041.png | ENGINE qwen_vl -->
# Chương 2. Cơ sở kỹ thuật

## 2.3 Cấu trúc mạng - Topology

Cấu trúc mạng liên quan tới tổ chức và phương thức phối hợp hoạt động giữa các thành phần trong một hệ thống mạng. Cấu trúc mạng ảnh hưởng tới nhiều tính năng kỹ thuật, trong đó có độ tin cậy của hệ thống. Trước khi tìm hiểu về các cấu trúc thông dụng trong mạng truyền thông công nghiệp, một số định nghĩa cơ bản được đưa ra dưới đây.

### Liên kết

Liên kết (link) là mối quan hệ vật lý hoặc logic giữa hai hoặc nhiều đối tác truyền thông. Đối với liên kết vật lý, các đối tác chính là các trạm truyền thông được liên kết với nhau qua một môi trường vật lý. Ví dụ các thể nối mạng trong máy tính điều khiển, các bộ xử lý truyền thông của PLC hoặc các bộ lập đều là các đối tác vật lý. Trong trường hợp này, tương ứng với một nút mạng chỉ có một đối tác duy nhất.

Khái niệm liên kết logic có thể được hiểu theo hai nghĩa. Thứ nhất, một đối tác truyền thông không nhất thiết phải là một thiết bị phần cứng, mà có thể là một chương trình hệ thống hay một chương trình ứng dụng trên một trạm, nên quan hệ giữa các đối tác này chỉ mang tính chất logic. Như vậy, tương ứng với một đối tác vật lý thường có nhiều đối tác logic, cũng như nhiều đối tác vật lý thì logic được xây dựng trên các sở một môi liên kết vật lý. Theo nghĩa thứ hai, mặc dù bản thân các cố vẫn là các thiết bị phần cứng, nhưng quan hệ của chúng về mặt logic hoàn toàn khác với quan hệ về mặt vật lý.

Có thể phân biệt các kiểu liên kết sau đây:

*   **Liên kết điểm–điểm (point-to-point):** Một môi liên kết chỉ có hai đối tác tham gia. Nếu xét về mặt vật lý thì với một đường truyền chỉ nối được hai trạm với nhau. Để xây dựng một mạng truyền thông trên cơ sở này sẽ cần nhiều đường truyền riêng biệt.
*   **Liên kết điểm-nhiều điểm (multi-drop):** Trong một môi liên kết có nhiều đối tác tham gia, tuy nhiên chỉ một đối tác có định duy nhất (trạm chủ) có khả năng phát trong khi nhiều đối tác còn lại (các trạm tớ) thu nhận thông tin cùng một lúc. Việc giao tiếp theo chiều ngược lại từ trạm tớ tới trạm chủ chỉ được thực hiện theo kiểu điểm–điểm. Xét về mặt vật lý, nhiều đối tác có thể được nối với nhau qua một cáp chung duy nhất.
