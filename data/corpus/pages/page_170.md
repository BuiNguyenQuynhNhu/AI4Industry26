<!-- PAGE 170 | SOURCE page_170.png | ENGINE qwen_vl -->
# 4.1 PROFIBUS

(broadcast, multicast) lệnh điều khiển để đặt chế độ đồng bộ cho một nhóm trạm tổ như sau:

*   **Lệnh SYNC:** Đưa một nhóm trạm tổ về chế độ đồng bộ hóa đầu ra. Ở chế độ này, đầu ra của tất cả các trạm tổ trong nhóm được giữ nguyên ở trạng thái hiện tại cho tới khi nhận được lệnh SYNC tiếp theo. Trong thời gian đó, dữ liệu đầu ra được lưu trong vùng nhớ đệm và chỉ được đưa ra sau khi (đồng loạt) nhận được lệnh SYNC tiếp theo. Lệnh UNSYNC sẽ đưa các trạm tổ về chế độ bình thường (đưa đầu ra tức thì).

*   **Lệnh FREEZE:** Đưa một nhóm các trạm tổ về chế độ đồng bộ hóa đầu vào. Ở chế độ này, tất cả các trạm tổ trong nhóm được chỉ định không được phép cập nhật vùng nhớ đệm dữ liệu đầu vào, cho tới khi (đồng loạt) nhận được lệnh FREEZE tiếp theo. Trong thời gian đó trạm chủ vẫn có thể đọc giá trị đầu vào (không thay đổi) từ vùng nhớ đệm của các trạm tổ. Lệnh UNFREEZE sẽ đưa các trạm tổ về chế độ bình thường (đọc đầu vào tức thì).

## Tham số hóa và chẩn đoán hệ thống

Trong trường hợp có thông tin chẩn đoán, ví dụ báo cáo trạng thái vượt ngưỡng hay các báo động khác, một DP-Slave có thể thông báo cho trạm chủ của nó qua bức điện trả lời. Nhận được thông báo, trạm chủ sẽ có trách nhiệm tra hỏi trạm tổ liên quan về các chi tiết thông tin chẩn đoán.

Để thực hiện truyền nạp các bộ tham số hoặc đọc các tập dữ liệu tương đối lớn, PROFIBUS-DP cung cấp các dịch vụ không tuần hoàn là DDLM_Read và DDLM_Write. Trong mỗi chu kỳ bus, trạm chủ chỉ cho phép thực hiện được một dịch vụ. Tốc độ trao đổi dữ liệu tuần hoàn vì thế không bị ảnh hưởng đáng kể. Dữ liệu không tuần hoàn được định nghĩa chỉ qua số thứ tự của khe cắm và chỉ số của tập dữ liệu thuộc khe cắm đó. Mỗi khe cắm cho phép truy nhập tối đa là 256 tập dữ liệu.

Các hàm chẩn đoán của DP cho phép định vị lỗi một cách nhanh chóng. Các thông tin chẩn đoán được truyền qua bus và thu thập tại trạm chủ. Các thông báo này được phân chia thành ba cấp:

*   Chẩn đoán trạm: Các thông báo liên quan tới trạng thái hoạt động chung của cả trạm, ví dụ tình trạng quá nhiệt hoặc sụt áp
*   Chẩn đoán module: Các thông báo này chỉ thị lỗi nằm ở một khoảng vào/ra nào đó của một module
