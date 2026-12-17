<!-- PAGE 68 | SOURCE page_068.png | ENGINE qwen_vl -->
# Chương 2.5 Kiến trúc giao thức MMS

## Mục 2.5.1 Tổng quan các dịch vụ MMS cơ bản

Các loại dịch vụ tương ứng với các đối tượng cơ bản được giới thiệu tóm tắt trong Bảng 2.1.

**Bảng 2.1:** Tổng quan các dịch vụ MMS cơ bản

| Nhóm dịch vụ | Mô tả tóm tắt các dịch vụ | Ví dụ |
| :--- | :--- | :--- |
| Environment and General Management Services | Khởi tạo/Kết thúc các quản hệ truyền thông | - Initiate<br>- Abort |
| VMD Support Services | Thông tin về trạng thái của một thiết bị ảo, về các đặc tính, thông số và đối tượng của nó | - Status<br>- UnsolicitedStatus<br>- Identity |
| Domain Management Services | Tạo lập, nạp lên/nạp xuống và xóa Domain | - InitiateDownloadSequence<br>- DownloadSegment<br>- InitiateUploadSequence<br>- UploadSegment<br>- RequestDomainDownload<br>- RequestDomainUpload |
| Program Invocation Management Services | Tạo lập, xóa và kiểm soát Program Invocation | - CreateProgramInvocation<br>- Start<br>- Stop<br>- Resume<br>- Reset |
| Variable Access Services | Truy nhập các biến của một VMD | - Read<br>- Write |
| Semaphore Management Services | Đồng bộ hóa việc truy nhập cạnh tranh tài nguyên của VMD | - DefineSemaphore<br>- DeleteSemaphore<br>- ReportSemaphoreStatus |
| Operator Communication Services | Hỗ trợ việc giao tiếp với một trạm thao tác | - Input<br>- Output |
| Event Management Services | Xử lý sự kiện, sự cố | - AlterEventCondition Monitoring<br>- EventNotification<br>- AcknowledgeEvent Notification |
| Journal Management Services | Ghi biên bản các sự kiện và thông tin | - InitiateJournal<br>- ReportJournalStatus |

[TABLE:p2_1_t1 | img:page_068.png]

### Tiểu mục 2.5.1.1 Các nhóm dịch vụ cơ bản

Các nhóm dịch vụ cơ bản được liệt kê trong Bảng 2.1 bao gồm:

*   **Environment and General Management Services:** Quản lý môi trường và các chức năng tổng quát như khởi tạo/kết thúc kết nối.
*   **VMD Support Services:** Cung cấp thông tin trạng thái, đặc tính và thông số của Thiết bị ảo (Virtual Memory Device - VMD).
*   **Domain Management Services:** Quản lý vòng đời của Domain (tạo, nạp/xuất, xóa).
*   **Program Invocation Management Services:** Quản lý việc gọi và điều khiển chương trình (Start, Stop, Resume...).
*   **Variable Access Services:** Truy cập đọc/giữ các biến trong VMD.
*   **Semaphore Management Services:** Cơ chế đồng bộ hóa và kiểm soát truy cập tài nguyên.
*   **Operator Communication Services:** Giao tiếp giữa hệ thống và người vận hành (Input/Output).
*   **Event Management Services:** Xử lý các sự kiện và báo cáo lỗi.
*   **Journal Management Services:** Ghi nhật ký các hoạt động và trạng thái.

[FIGURE:p1_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ khối minh họa luồng dữ liệu từ Client đến Server qua các lớp dịch vụ MMS. Các khối được đánh số từ 1 đến 9 tương ứng với các nhóm dịch vụ trong Bảng 2.1. Các mũi tên chỉ hướng truyền tín hiệu (Request/Response) và các tham số liên quan (ví dụ: `Initiate`, `Status`, `Read`, `Write`).

[FIGURE:p2_f1 | img:page_068.png]
*Mô tả sơ đồ:* Biểu đồ thời gian (Timeline) minh họa quá trình thực thi một lệnh "CreateProgramInvocation". Các mốc thời gian được đánh dấu là `T_start` (khởi tạo), `T_exec` (thực thi), `T_stop` (dừng) và `T_reset` (đặt lại). Các trạng thái chuyển đổi được ghi chú rõ ràng bên dưới trục thời gian.

[FIGURE:p3_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ cấu trúc của một VMD (Thiết bị ảo). Các thành phần chính bao gồm: `Memory Pool` (Hồ chứa bộ nhớ), `Variable List` (Danh sách biến), `Control Block` (Khối điều khiển) và `I/O Interface` (Giao diện I/O). Các đường nét đứt thể hiện mối quan hệ logic và phụ thuộc giữa các thành phần này.

[FIGURE:p4_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ luồng xử lý cho lệnh "DownloadSegment". Các bước bao gồm: Nhận yêu cầu từ Client -> Kiểm tra trạng thái Domain -> Phân đoạn dữ liệu -> Truyền dữ liệu -> Cập nhật trạng thái -> Trả về phản hồi. Các nút quyết định (Decision Nodes) được đánh dấu bằng hình thoi.

[FIGURE:p5_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ luồng xử lý cho lệnh "UploadSegment". Các bước bao gồm: Nhận yêu cầu từ Client -> Đọc dữ liệu từ nguồn -> Phân đoạn dữ liệu -> Truyền dữ liệu -> Cập nhật trạng thái -> Trả về phản hồi. Các nút quyết định (Decision Nodes) được đánh dấu bằng hình thoi.

[FIGURE:p6_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ luồng xử lý cho lệnh "Terminate". Các bước bao gồm: Nhận yêu cầu -> Kiểm tra trạng thái hiện tại -> Thực hiện lệnh dừng -> Giải phóng tài nguyên -> Cập nhật trạng thái -> Trả về phản hồi. Các nút quyết định (Decision Nodes) được đánh dấu bằng hình thoi.

[FIGURE:p7_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ luồng xử lý cho lệnh "Reset". Các bước bao gồm: Nhận yêu cầu -> Kiểm tra trạng thái hiện tại -> Thực hiện lệnh đặt lại -> Giải phóng tài nguyên (nếu cần) -> Cập nhật trạng thái -> Trả về phản hồi. Các nút quyết định (Decision Nodes) được đánh dấu bằng hình thoi.

[FIGURE:p8_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ luồng xử lý cho lệnh "Start". Các bước bao gồm: Nhận yêu cầu -> Kiểm tra trạng thái hiện tại -> Thực hiện lệnh bắt đầu -> Cập nhật trạng thái -> Trả về phản hồi. Các nút quyết định (Decision Nodes) được đánh dấu bằng hình thoi.

[FIGURE:p9_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ luồng xử lý cho lệnh "Stop". Các bước bao gồm: Nhận yêu cầu -> Kiểm tra trạng thái hiện tại -> Thực hiện lệnh dừng -> Cập nhật trạng thái -> Trả về phản hồi. Các nút quyết định (Decision Nodes) được đánh dấu bằng hình thoi.

[FIGURE:p10_f1 | img:page_068.png]
*Mô tả sơ đồ:* Sơ đồ luồng xử lý cho lệnh "Resume". Các bước bao gồm: Nhận yêu cầu -> Kiểm
