<!-- PAGE 78 | SOURCE page_078.png | ENGINE qwen_vl -->
# Chương 2.5 Truy nhập bus

## Mục 2.5.1 Phương pháp CSMA/CD

### Tiểu mục 2.5.1.1 Nguyên lý hoạt động

Hình 2.25 minh họa phương pháp CSMA/CD.

```markdown
| Bước | Mô tả | Hình ảnh minh họa |
| :--- | :--- | :--- |
| 1. | Carrier sense | Các trạm A, B, C đang lắng nghe đường dẫn. |
| 2. | Multiple access | Trạm A và C cùng gửi dữ liệu. |
| 3. | Collision | Xung đột xảy ra giữa tín hiệu từ A và C. |
| 4. | Detection | Phát hiện xung đột, hủy bỏ bức điện và chờ thời gian ngẫu nhiên. |
```

[FIGURE:p25_1 | img:page_078.png]

**Hinh 2.25:** Minh hua phuong phap CSMA/CD

Một tình huống xảy ra xung đột tiêu biểu và cách khắc phục được minh họa trên Hình 2.25. Trạm A và C cùng nghe đường dẫn. Đường dẫn rỗi nên A có thể gửi trước. Trong khi tín hiệu từ trạm A gửi đi chưa kịp tới nên trạm C không hay biết và cũng gửi, gây ra xung đột tại một điểm gần C. A và C sẽ lần lượt nhận được tín hiệu phản hồi, so sánh với tín hiệu gửi đi và phát hiện xung đột. Cả hai trạm sẽ cùng phải hủy bức điện đã gửi đi bằng cách không phát tiếp, các trạm muốn nhận sẽ không nhận được cờ hiệu kết thúc bức điện và sẽ coi như bức điện không hợp lệ. A và C cũng có thể gửi đi một tín hiệu "jam" đặc biệt để báo cho các trạm cần nhận biết. Sau đó mỗi trạm sẽ chờ một thời gian chờ ngẫu nhiên, trước khi thử phát lại. Thời gian chờ ngẫu nhiên ở đây tuy nhiên phải được tính theo một thuật toán nào đó để sao cho thời gian chờ ngắn một cách hợp lý và không giống nhau giữa các trạm cùng chỗ. Thông thường thời gian chờ này là một bội số của hai lần thời gian lan truyền tín hiệu $T_S$.

Ưu điểm của CSMA/CD là tính chất đơn giản, linh hoạt. Khác với các phương pháp tiên định, việc ghép thêm hay bỏ đi một trạm trong mạng không ảnh hưởng gì tới hoạt động của hệ thống. Chính vì vậy, phương pháp này được áp dụng rộng rãi trong mạng Ethernet.
