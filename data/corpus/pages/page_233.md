<!-- PAGE 233 | SOURCE page_233.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì hình ảnh bạn cung cấp là **trang 218** của tài liệu, chứ không phải **trang 233**.

Dựa trên hình ảnh đã tải lên, đây là nội dung của **trang 218**:

```markdown
# Chương 4: Các hệ thống bus tiêu biểu

ngăn cách đầu (Start Delimiter) và ngăn cách cuối (End Delimiter) được mã hóa theo một sơ đồ đặc biệt, như minh họa trên Hình 4.37. Lưu ý rằng các tín hiệu N+ và N- không thay đổi giữa một chu kỳ bit.

## Hình 4.36: Cấu trúc bức điện trong Foundation Fieldbus

### CHƯƠNG TRÌNH ỨNG DỤNG

| FMS | FAS | LIÊN KẾT DL | LỚP VẬT LÝ |
| :--- | :--- | :--- | :--- |
| USER DATA | FMS PCI | DLL PCI | PRE-AMBI E |
| USER ENCODED DATA | FAS PCI | FAS PDU | START-DELIMITER |
| 4 | 0..251 | 1 | 4..255 |
| 5 | 5..256 | 2 | FCS |
| 8..273 | FAS PDU | END-DELIMITER |
| 1 | | | |

PCI: Protocol Control Information  
PDU: Protocol Data Unit  
DLL: Data Link Layer  
FCS: Frame Check Sequence

### Hình 4.37: Mã hóa các ô khởi đầu và ngăn cách trong bức điện Foundation Fieldbus

```

*Lưu ý: Do không có hình vẽ sóng (Hình 4.37) trong phần văn bản này, tôi chỉ liệt kê tên hình để giữ nguyên cấu trúc tài liệu.*
