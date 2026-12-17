<!-- PAGE 49 | SOURCE page_049.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

mền quản lý mạng), hoặc qua các thư viện phần mềm phổ thông khác dưới dạng các hàm dịch vụ (ví dụ với C/C++, VisualBasic, Delphi, OLE/DDE).

Mỗi hệ thống truyền thông khác nhau có thể qui định một chuẩn riêng về tập hợp các dịch vụ truyền thông của mình. Ví dụ PROFIBUS định nghĩa các hàm dịch vụ khác so với INTERBUS hay ControlNet. Một phần mềm chuyên dụng không nhất thiết phải hỗ trợ toàn bộ các dịch vụ truyền thông của một hệ thống, nhưng cũng có thể cùng một lúc hỗ trợ nhiều hệ thống truyền thông khác nhau. Ví dụ với một công cụ phần mềm SCADA ta có thể đồng thời khai thác dữ liệu từ các đầu đo hay các PLC liên kết với các bus trường khác nhau, nhưng không cần tới dịch vụ hỗ trợ cài đặt chương trình điều khiển cho các PLC.

Có thể phân loại dịch vụ truyền thông dựa theo các cấp khác nhau: các dịch vụ sơ cấp (ví dụ tạo và ngắt nối), dịch vụ cấp thấp (ví dụ trao đổi dữ liệu) và các dịch vụ cao cấp (tạo lập cấu hình, báo cáo trạng thái). Một dịch vụ ở cấp cao hơn có thể sử dụng các dịch vụ cấp thấp để thực hiện chức năng của nó. Ví dụ dịch vụ tạo lập cấu hình hay báo cáo trạng thái cuối cùng cũng phải sử dụng dịch vụ trao đổi dữ liệu để thực hiện chức năng của mình. Mặt khác, trao đổi dữ liệu thường đòi hỏi phải tạo và ngắt nối. Phân cấp dịch vụ truyền thông còn có ý nghĩa là tạo sự linh hoạt cho phía người sử dụng. Tùy theo nhu cầu về độ tiện lợi hay hiệu suất trao đổi thông tin mà người ta có thể quyết định sử dụng một dịch vụ ở cấp nào.

Việc thực hiện tất cả các dịch vụ được dựa trên các nguyên hàm dịch vụ (service primitive), gồm có:

*   Yêu cầu (request) dịch vụ, ký hiệu là `.req`, ví dụ connect.req
*   Chỉ thị (indication): nhận lời phục vụ, ký hiệu là .ind, ví dụ connect.ind
*   Đáp ứng (response) dịch vụ, ký hiệu là .res, ví dụ connect.res
*   Xác nhận (confirmation) đã nhận được đáp ứng, ký hiệu là .con, ví dụ connect.con

Dựa trên quan hệ giữa bên cung cấp cấp dịch vụ và bên yêu cầu dịch vụ cũng có thể phân biệt giữa loại dịch vụ có xác nhận và dịch vụ không xác nhận. Dịch vụ có xác nhận đòi hỏi sử dụng cả bốn nguyên hàm, trong khi dịch vụ không xác nhận bỏ qua đáp ứng và xác nhận. Biểu đồ tuần tự trên Hình 2.14 minh họa hai ví dụ tiêu biểu cho hai trường hợp này là dịch vụ tạo nối (connect) và ngắt nối (disconnect).

[FIGURE:p049_f1 | img:page_049.png]
**Hình 2.14:** Biểu đồ tuần tự cho các dịch vụ tạo nối và ngắt nối.
*Cấu trúc:* Sơ đồ luồng điều khiển hiển thị các bước tương tác giữa Bên cung cấp (Provider) và Bên yêu cầu (Client) cho hai kịch bản: Tạo nối (Connect) và Ngắt nối (Disconnect).
*Thứ tự trường/bit:* Các khối được đánh dấu bằng các ký hiệu đặc trưng cho từng loại nguyên hàm (Request, Indication, Response, Confirmation) trong giao thức truyền thông.
