<!-- PAGE 243 | SOURCE page_243.png | ENGINE qwen_vl -->
bên gửi và bên nhận trong một bức điện của lớp phía trên (vì dù lớp mang) sẽ được dịch sang địa chỉ Ethernet trước khi được chuyển xuống lớp MAC.

Bên cạnh cơ chế giao tiếp tay đôi, Ethernet còn hỗ trợ phương pháp gửi thông báo đồng loạt (multicast và broadcast). Một thông báo multicast gửi tới một nhóm các trạm, trong khi một thông báo broadcast gửi tới tất cả các trạm. Các loại thông báo này được phân biệt bởi kiểu địa chỉ, như được trình bày sau.

## 4.8.4 Câu trích bức điện

IEEE 802.3/Ethernet chỉ quy định lớp MAC và lớp vật lý, vì vậy một bức điện còn gọi là không MAC. Câu trích một không MAC được minh họa trên Hình 4.43.

![HÌNH 4.43: Câu trích không MAC theo IEEE 802.3/Ethernet](img/page_243.png)

Mở đầu một không MAC là 56 bit 0 và 1 luân phiên, tức 7 byte gồm nhau có giá trị 55H. Với mà Manchester, tín hiệu tương ứng sẽ có dạng tuần hoàn, được bên nhận sử dụng để đồng bộ nhịp với bên gửi. Như vậy, việc đồng bộ hóa chỉ được thực hiện một lần cho cả bức điện. Ở tốc độ truyền 10 Mbit/s, khoảng thời gian đồng bộ hóa là 5,6us. Tiếp sau là một byte SFD (Start of Frame Delimiter) chứa dãy bit 10101011, đánh dấu khởi đầu không MAC. Đồng ra, đây bit mở đầu và byte SFD không thực sự thuộc vào không MAC. Theo 802.3, địa chỉ đích và địa chỉ nguồn có thể là 2 hoặc 6 byte, nhưng chuẩn quy định cho truyền dài cơ sở 10 Mbit/s (tức 10BASEx) chỉ sử dụng địa chỉ 6 byte. Bit cao nhất ở địa chỉ đích có giá trị 0 cho các địa chỉ thông thường và giá trị 1 cho các địa chỉ nhỏ hơn. Đối với các thông báo gửi cho tất cả các trạm (broadcast), tất cả các bit ở địa chỉ đích sẽ là 1. Có hai loại địa chỉ Ethernet là các địa chỉ cục bộ và các địa chỉ toàn cầu, được phân biệt bởi bit 46 (bit gần cao nhất). Các địa chỉ cục bộ có thể được cứng hoặc đặt bằng phần mềm và không có ý nghĩa ngoài mạng cục bộ. Nếu lại, một địa chỉ toàn cầu được IEEE cấp phát, luôn được cố gắng.
