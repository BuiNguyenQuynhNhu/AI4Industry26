<!-- PAGE 150 | SOURCE page_150.png | ENGINE qwen_vl -->
Xin lỗi, nhưng trong hình ảnh bạn cung cấp là **trang 135** của tài liệu, chứ không phải trang 150 như yêu cầu.

Dưới đây là nội dung được số hóa từ **trang 135** (hình ảnh đã upload) theo đúng định dạng Markdown mà bạn yêu cầu:

```markdown
# 4.1 PROFIBUS

đó, phạm vi ứng dụng của PROFIBUS-DP ngày càng lan rộng sang nhiều lĩnh vực khác. PROFIBUS-PA là kiểu đặc biệt được sử dụng ghép nối trực tiếp các thiết bị trường trong các lĩnh vực tự động hóa các quá trình có môi trường đầy chầy nổ, đặc biệt trong công nghiệp chế biến. Thực chất, PROFIBUS-PA chính là sự mở rộng của PROFIBUS-DP xuống cấp trường cho lĩnh vực công nghiệp chế biến. Ngày nay, PROFIBUS là hệ bus trường hàng đầu thế giới với hơn 20% thị phần và với hơn 5 triệu thiết bị lắp đặt trong khoảng 500.000 ứng dụng. Có thể nói, PROFIBUS là giải pháp chuẩn, đáng tin cậy cho nhiều phạm vi ứng dụng khác nhau, đặc biệt là các ứng dụng có yêu cầu cao về tính năng thời gian.

## 4.1.1 Kiến trúc giao thức

PROFIBUS chỉ thực hiện các lớp 1, lớp 2 và lớp 7 theo mô hình qui chiếu OSI, như minh họa trên Hình 4.1. Tuy nhiên, PROFIBUS-DP và -PA bỏ qua cả lớp 7 nhằm tối ưu hóa việc trao đổi dữ liệu quá trình giữa cấp điều khiển với cấp chấp hành. Một số chức năng còn thiếu được bổ sung qua lớp giao diện sử dụng nằm trên lớp 7. Bên cạnh các hàm dịch vụ DP cơ sở ra một số qui định chuyên biệt (profiles) về đặc tính và chức năng đặc thù của thiết bị cho một số lĩnh vực ứng dụng tiêu biểu. Các đặc này nhằm mục đích tạo khả năng tương tác và thay thế lẫn nhau của thiết bị từ nhiều nhà sản xuất.

[TABLE:p135_t1 | img:page_135.png]

| | PROFIBUS-FMS | PROFIBUS-DP | PROFIBUS-PA |
| :--- | :--- | :--- | :--- |
| Giao diện sử dụng | FMS-Profiles | DP-Profiles | PA-Profiles |
| | | Các chức năng DP mở rộng | |
| | | Các chức năng DP cơ sở | |
| Lớp 7 | Fieldbus Message Specification (FMS) | | |
| Lớp 3-6 | K h ô n g t h ể h i ệ n | | |
| Lớp 2 | | Fieldbus Data Link (FDL) | |
| Lớp 1 | RS-485/RS-485IS/Cáp quang | MBP (IEC 1158-2) | |

Hình 4.1: Kiến trúc giao thức của PROFIBUS

Cả ba giao thức FMS, DP và PA đều có chung lớp liên kết dữ liệu (lớp FDL). PROFIBUS-PA có cùng giao diện sử dụng như DP, tuy nhiên tính
```
