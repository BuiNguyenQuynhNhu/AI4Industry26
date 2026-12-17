<!-- PAGE 164 | SOURCE page_164.png | ENGINE qwen_vl -->
# 4.1 PROFIBUS

## Bảng 4.4: Tóm tắt các dịch vụ FMS

| Dịch vụ | Hàm dịch vụ | Mô tả tóm tắt |
| :--- | :--- | :--- |
| **Context Management** | Initiate | Khởi tạo nối giữa hai đối tác |
| | Abort | Ngắt nối giữa hai đối tác |
| | Reject | Bác bỏ một dịch vụ hoặc PDU không hợp lệ |
| **VFD-Support** | Status | Đọc trạng thái một thiết bị hoặc một ứng dụng |
| | UnsolicitedStatus | Báo cáo trạng thái một cách tự phát |
| | Identity | Đọc thông tin nhà sản xuất, kiểu và đời thiết bị |
| **Object List Management** | GetOD | Đọc một hoặc nhiều mô tả đối tượng từ OD |
| | InitiatePutOD | Chuẩn bị truyền nạp OD xuống server |
| | PutOD | Truyền nạp mô tả đối tượng xuống server |
| | TerminatePutOD | Kết thúc truyền nạp mô tả đối tượng |
| **Domain Management** | InitiateDownloadSequence | Chuẩn bị truyền nạp dữ liệu xuống domain |
| | DownloadSegment | Truyền nạp một khối dữ liệu xuống |
| | TerminateDownloadSequence | Kết thúc truyền nạp dữ liệu xuống |
| | RequestDomainDownload | Server yêu cầu truyền nạp dữ liệu xuống |
| | InitiateUploadSequence | Chuẩn bị truyền nạp dữ liệu từ domain lên |
| | UploadSegment | Truyền nạp một khối dữ liệu lên |
| | TerminateUploadSequence | Kết thúc truyền nạp dữ liệu lên |
| | RequestDomainUpload | Server yêu cầu truyền nạp dữ liệu lên |
| **Program Invocation** | CreateProgramInvocation | Phối hợp các domain thành một chương trình |
| | DeleteProgramInvocation | Xóa một đối tượng chương trình |
| | Start | Reset và khởi động một chương trình |
| | Stop | Dừng một chương trình |
| | Resume | Tiếp tục một chương trình bị dừng |
| | Reset | Reset một chương trình |
| | Kill | Kết thúc và đóng hẳn chương trình |
| **Variable Access** | Read | Đọc giá trị một biến |
| | Write | Ghi giá trị một biến |
| | ReadWithType | Đọc giá trị và kiểu một biến |
| | WriteWithType | Ghi giá trị và kiểu một biến |
| | PhysRead | Đọc một đối tượng truy nhập vật lý (vùng nhớ) |
| | PhysWrite | Ghi một đối tượng truy nhập vật lý (vùng nhớ) |
| | InformationReport | Gửi đồng loạt giá trị một biến |
| | InformationReportWithType | Gửi đồng loạt giá trị và kiểu một biến |
| | DefineVariableList | Phối hợp các biến thành một danh sách |
| | DeleteVariableList | Xóa bỏ một danh sách biến |

[FIGURE:p149_f1 | img:page_149.png]
