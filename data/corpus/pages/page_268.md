<!-- PAGE 268 | SOURCE page_268.png | ENGINE qwen_vl -->
# 5.3 Một số chuẩn phần mềm tích hợp hệ thống

điều khiển. Thay đổi một chi tiết nhỏ (tên máy tính điều khiển, số lượng biến vào/ra,...) cũng đòi hỏi phải biên dịch lại toàn bộ cinturong trình ứng dụng. Rõ ràng, để khắc phục hai vấn đề nêu trên, tức là giảm nhẹ độ phức tạp cho người lập trình và nâng cao tính năng sử dụng lại, cần phải tạo ra một lớp phần mềm dưới dạng một thư viện đối tượng nằm trên OPC. OPC Automation Interface chính là một thư viện đối tượng như vậy.

## OPC Automation Interface

Giống như đối với các đối tượng OLE-Automation khác, việc sử dụng các đối tượng của OPC Automation Interface được đơn giản hóa nhiều. Cụ thể, nhiều thủ tục phức tạp trong lập trình với COM được loại bỏ. Người lập trình không cần hiểu biết sâu sắc về COM cũng như C++, mà chỉ cần sử dụng thành thạo một công cụ tạo dựng ứng dụng RAD (rapid application development) như Visual Basic.

Mặt trái của vấn đề lại là, sự đơn giản hóa của phương pháp này phải trả giá bằng sự hạn chế trong phạm vi chức năng, hiệu suất sử dụng và tốc độ trao đổi dữ liệu. Nhất là trong một giải pháp tự động hóa phân tán, có sự tham gia của các mạng truyền thông công nghiệp, thì hai điểm yếu nói sau trở nên rất đáng quan tâm. Tốc độ trao đổi dữ liệu có thể giảm tới 3-4 lần so với dùng Custom Interfaces. Đối với các ứng dụng có yêu cầu cao về thời gian, phương pháp sử dụng OPC Automation Interface rõ ràng không thích hợp.

### OPC và các công cụ phần mềm chuyên dụng

Trong thực tế, có một cách sử dụng thứ ba, đơn giản và thuận tiện hơn nhiều so với hai cách trên là thông qua các công cụ phần mềm chuyên dụng. Có thể nói, bất cứ một công cụ SCADA hiện đại nào, bất cứ một hệ DCS hiện đại nào cũng hỗ trợ giao diện OPC. Sử dụng các công cụ này, người tích hợp hệ thống chỉ cần đăng ký các OPC -Server đi kèm thiết bị với hệ điều hành, sau đó khai báo bằng cách dò tìm trong mạng hoặc trên một trạm máy tính tên của Server với công cụ phần mềm. Việc còn lại là sử dụng các nhãn (tag name) giống như các nhãn khác quen thuộc trong hệ SCADA hoặc DCS.

## 5.4 Ghi chú và tài liệu tham khảo

Về các chuẩn giao tiếp công nghiệp liên quan đến vấn đề tích hợp hệ thống sử dụng mạng truyền thông công nghiệp cũng có rất nhiều tài liệu
