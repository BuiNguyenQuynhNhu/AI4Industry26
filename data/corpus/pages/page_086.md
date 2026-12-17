<!-- PAGE 86 | SOURCE page_086.png | ENGINE qwen_vl -->
# 2.6.3 Bit chẵn lẻ 2 chiều

Phương pháp dùng bit chẵn lẻ hai chiều còn được gọi là phương pháp bảo toàn khối. Đây bit mang thông tin nguồn được sắp xếp lại thành từng khối vuông (trong tưởng tượng), coi như có hai chiều. Trong thực tế người ta hay chọn 7 hàng và 7 cột. Việc tính bit chẵn lẻ được thực hiện theo cả hai chiều hàng và cột.

Dưới đây là ví dụ một bức điện sử dụng bit chẵn lẻ 2 chiều không bị lỗi, với cấu trúc $(7+1) \times (7+1)$ và parity chẵn. Một điểm đáng chú ý là số bit 1 hoặc 0 ở cột $p$ (tính parity theo hàng) cũng giống như ở hàng $p$ (tính parity theo cột), nên bit cuối cùng giao nhau giữa hàng $p$ và cột $p$ có thể tính parity theo hàng hoặc cột.

| | 1. | 2. | 3. | 4. | 5. | 6. | 7. | p |
|---|---|---|---|---|---|---|---|---|
| 1. | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 2. | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3. | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| 4. | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 5. | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| 6. | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| 7. | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| **p** | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

Trong trường hợp chỉ một bit bị đảo, ví dụ ở hàng thứ 3 và cột thứ 4 trong bảng sau đây, thì lỗi đó không những phát hiện được, mà ta còn có thể cho rằng lỗi định vị được và vì vậy sửa được.

| | 1. | 2. | 3. | 4. | 5. | 6. | 7. | p |
|---|---|---|---|---|---|---|---|---|
| 1. | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
| 2. | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 3. | 1 | 1 | 1 | **1** | 1 | 1 | 1 | 0 |
| 4. | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 5. | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| 6. | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
| 7. | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| **p** | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
