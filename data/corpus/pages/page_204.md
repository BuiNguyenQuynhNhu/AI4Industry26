<!-- PAGE 204 | SOURCE page_204.png | ENGINE qwen_vl -->
# 4.4 Modbus

## Bảng 4.8: Các hàm Modbus được các bộ điều khiển Modicon hỗ trợ

| Mã | Tên hàm | 384 | 484 | 584 | 884 | M84 | 984 |
|---|---|---|---|---|---|---|---|
| 01 | Read Coil Status | X | X | X | X | X | X |
| 02 | Read Input Status | X | X | X | X | X | X |
| 03 | Read Holding Registers | X | X | X | X | X | X |
| 04 | Read Input Registers | X | X | X | X | X | X |
| 05 | Force Single Coil | X | X | X | X | X | X |
| 06 | Preset Single Register | X | X | X | X | X | X |
| 07 | Read Exception Status | X | X | X | X | X | X |
| 08 | Diagnostics | X | X | X | X | X | X |
| 09 | Program 484 | | X | | | | |
| 10 | Poll 484 | | X | | | | |
| 11 | Fetch Comm. Event Ctr. | X | | X | | | X |
| 12 | Fetch Comm. Event Log | X | | X | | | X |
| 13 | Program Controller | X | | X | | | X |
| 14 | Poll Controller | X | | X | | | X |
| 15 | Force Multiple Coils | X | X | X | X | X | X |
| 16 | Preset Multiple Registers | X | X | X | X | X | X |
| 17 | Report Slave ID | X | X | X | X | X | X |
| 18 | Program 884/M84 | | | | X | X | |
| 19 | Reset Comm. Link | | | | X | X | |
| 20 | Read General Reference | | | X | | | X |
| 21 | Write General Reference | | | X | | | X |
| 22 | Mask Write 4X Register | | | | | | (1) |
| 23 | Read/Write 4X Registers | | | | | | (1) |
| 24 | Read FIFO Queue | | | | | | (1) |

(1) Hàm chỉ được 984-785 hỗ trợ

### 4.4.4 Bảo toàn dữ liệu

Mạng Modbus chuẩn sử dụng hai biện pháp bảo toàn dữ liệu ở hai mức: kiểm soát khung thông báo và kiểm soát ký tự khung. Đối với hai chế độ truyền ASCII hay RTU, có thể lựa chọn kiểm tra bit chẵn/lẻ cho từng ký tự khung. Hơn thế nữa, cả khung thông báo lại được kiểm soát một lần nữa bằng mã LRC (chế độ ASCII) hoặc mã CRC (chế độ RTU).
