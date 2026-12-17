<!-- PAGE 80 | SOURCE page_080.png | ENGINE qwen_vl -->
# Chương 2.5.6 CSMA/CA

## Nguyên tắc làm việc

CSMA/CA là thuật ngữ viết tắt từ Carrier Sense Multiple Access with Collision Avoidance. Tương tự như CSMA/CD, mỗi trạm đều phải nghe đường dẫn trước khi gửi cũng như sau khi gửi thông tin. Tuy nhiên, một phương pháp mã hóa bit thích hợp được sử dụng ở đây để trong trường hợp xảy ra xung đột, một tín hiệu sẽ lấn át tín hiệu kia. Ví dụ tương ứng với bit 0 là mức điện áp cao sẽ lấn át mức điện áp thấp của bit 1.

**Hình 2.26:** Minh họa phương pháp CSMA/CA

Một tình huống tiêu biểu được minh họa trên Hình 2.26. T1 là thông tin do trạm 1 gửi đi và R1 là thông tin trạm 1 nghe được phản hồi từ đường dẫn, T2 là thông tin do trạm 2 phát đi và R2 là thông tin trạm 2 nghe được. Khi hai bức điện khác nhau ở một bit nào đó, trạm thứ hai sẽ phát hiện ra xung đột và ngừng phát, còn trạm thứ nhất có mức tín hiệu lấn át nên coi như không có chuyện gì xảy ra và tiếp tục phát. Trạm thứ hai có thể chờ một thời gian ngẫu nhiên, hoặc chờ khi nào đường dẫn rồi trở lại sẽ gửi.

## Điều kiện ràng buộc

Điều kiện để thực hiện theo cơ chế trên là mỗi trạm đều phải nhận được tín hiệu phản hồi tương ứng với bit vừa gửi, trước khi gửi một bit tiếp theo, như vậy mới có khả năng dùng lại kịp thời khi xảy ra xung đột cũng như để bit tiếp theo không bị ảnh hưởng. Như vậy, thời gian bit $T_B$ phải lớn hơn hai lần thời gian lan truyền tín hiệu $T_S$, hay là:

```markdown
| Ký hiệu | Ý nghĩa | Đơn vị |
| :--- | :--- | :--- |
| $T_B$ | Thời gian bit | ms |
| $T_S$ | Thời gian lan truyền tín hiệu | µs |
| $2 \times T_S$ | Hai lần thời gian lan truyền | µs |
```

[FIGURE:p080_f1 | img:page_080.png]
*Mô tả sơ đồ:* Minh họa quá trình phát hiện xung đột trong CSMA/CA.
*   **Trạm T1:** Gửi chuỗi bit `0 - 1 - 0* - 0 - 1`. Tại bit thứ ba ($0^*$), nó nhận được tín hiệu phản hồi `1` từ đường dẫn (R1) nhưng vẫn tiếp tục phát vì mức tín hiệu lấn át.
*   **Trạm T2:** Gửi chuỗi bit `0 - 1 - 1*`. Tại bit thứ ba ($1^*$), nó phát hiện ra xung đột (tín hiệu lấn át đến từ T1) và dừng phát ngay lập tức.
*   **Đường dẫn:** Hiển thị tín hiệu phản hồi R1 (`0 - 1 - 0`) và R2 (`0 - 1 - 0`).
*   **Ghi chú:** Bit đánh dấu `*` là điểm xảy ra xung đột. Mũi tên chỉ hướng lan truyền và hành động của trạm.
