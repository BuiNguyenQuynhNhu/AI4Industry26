<!-- PAGE 267 | SOURCE page_267.png | ENGINE qwen_vl -->
# Chương 5: Một số vấn đề trong tích hợp hệ thống

## Mục 5.1: Kiến trúc giao diện OPC

### Tiểu mục 5.1.1: Các loại giao diện OPC hiện nay

Hiện nay, chuẩn OPC định nghĩa hai kiểu giao diện là **Custom Interfaces** (OPC Taskforce, 1998b) và **Automation Interface** (OPC Taskforce, 1998c)¹⁰. Kiểu thứ nhất bao gồm một số giao diện theo mô hình COM thuần túy, còn kiểu thứ hai dựa trên công nghệ mở rộng OLE-Automation. Sự khác nhau giữa hai kiểu giao diện này không những nằm ở mô hình đối tượng, ở các ngôn ngữ lập trình hỗ trợ mà cũng còn ở tính năng, hiệu suất sử dụng.

#### Hình 5.3: OPC Custom Interfaces

![Hình 5.3: OPC Custom Interfaces](img/page_267.png)

**Mô tả sơ đồ:**
Sơ đồ minh họa hai thành phần cốt lõi của kiến trúc OPC: **OPC Server** và **OPC Group**, tương tác qua các giao diện *OPC Custom Interfaces*.

*   **OPC Server:** Cung cấp các dịch vụ dữ liệu. Các giao diện liên quan bao gồm:
    *   `IUnknown`: Giao diện cơ bản cho tất cả các đối tượng COM.
    *   `IOPCCommon`: Giao diện chung.
    *   `IOPCServer`: Giao diện server.
    *   `IOPCItemProperties`: Quản lý thuộc tính của item.
    *   `[IOPCServerPublicGroups]`: Nhóm công khai của server.
    *   `[IOPCBrowseServerAddressSpace]`: Tìm kiếm địa chỉ không gian tên.
    *   `[IPersistFile]`: Lưu trữ file.
    *   `IConnectionPointContainer`: Chứa điểm kết nối.

*   **OPC Group:** Đối tượng nhóm dữ liệu. Các giao diện liên quan bao gồm:
    *   `IUnknown`.
    *   `IOPCItemMgt`: Quản lý item.
    *   `IOPCGroupStateMgt`: Quản lý trạng thái nhóm.
    *   `[IOCPublicGroupStateMgt]`: Quản lý trạng thái nhóm công khai.
    *   `IOPCSyncIO`: Giao diện đồng bộ.
    *   `IOPCAsyncIO2`: Giao diện bất đồng bộ.
    *   `IConnectionPointContainer`.

---

### Tiểu mục 5.1.2: Đặc điểm và hạn chế của OPC Custom Interfaces

Giống như các đối tượng COM khác, hai loại đối tượng thành phần quan trọng nhất của OPC là OPC-Server và OPC-Group cung cấp các dịch vụ qua các giao diện của chúng, được gọi là OPC Custom Interfaces, như được minh họa trên **Hình 5.3**. Tham khảo (OPC Taskforce, 1988b) để tìm hiểu ý nghĩa cụ thể của từng giao diện. Chính vì những giao diện này chỉ là các giao diện theo mô hình COM thuần túy, việc lập trình với chúng đòi hỏi một ngôn ngữ biến dịch. Trong thực tế, C++ là ngôn ngữ chiếm ưu thế tuyệt đối phục vụ mục đích này. Bên cạnh đó, các công cụ khác nhau cũng cung cấp một số phần mềm khung (*frameworks*) thích hợp để hỗ trợ người lập trình.

Sử dụng OPC Custom Interfaces cho phép truy nhập dữ liệu với hiệu suất cao nhất. Tuy nhiên, nhược điểm thứ nhất ở đây là đòi hỏi người sử dụng phải hiểu rõ về lập trình với COM/DCOM. Nhược điểm tiếp theo là sự cứng nhắc của mã chương trình, nếu ta dùng nó trực tiếp trong ứng dụng

---

### Footnote 10

¹⁰ Lưu ý khái niệm "Automation" được dùng ở đây hoàn toàn không có liên quan tới kỹ thuật tự động hóa.
