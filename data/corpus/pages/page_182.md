<!-- PAGE 182 | SOURCE page_182.png | ENGINE qwen_vl -->
# 4.2 CAN

## 167

### Hình 4.12: Cấu trúc khung lỗi ở CAN

Phân cách lỗi được đánh dấu bằng 8 bit lặn liên tục. Sau khi gửi xong một cờ lỗi, mỗi trạm phải gửi tiếp một số bit lặn và đồng thời quan sát bus. Cho đến khi phát hiện ra một bit lặn (tức là khi các trạm khác đã gửi xong cờ lỗi chủ động), chúng sẽ phát tiếp 7 bit lặn.

#### Khung quá tải

Một khung quá tải có cấu trúc tương tự như khung lỗi (Hình 4.12), bao gồm cờ quá tải (Overload Flag) và phân cách quá tải (Overload Delimiter).

Cờ quá tải bao gồm sáu bit trội, tương tự như cờ lỗi chủ động. Cờ quá tải phá bỏ dạng cố định của ô INTERMISSION ở khoảng trống giữa hai khung. Chính vì vậy, tất cả các trạm khác cũng phát hiện tình trạng quá tải và bắt đầu gửi cờ quá tải. Cuối cùng, đây bit trội quan sát được trên bus thực tế là kết quả của sự xếp chồng nhiều cờ lỗi khác nhau phát riêng từ các trạm.

Cũng giống như khung lỗi, phân cách quá tải được đánh dấu bằng tám bit lặn liên tục. Sau khi gửi xong một cờ , mỗi trạm phải quan sát bus cho đến khi phát hiện ra một bit lặn. Tại thời điểm đó tất cả các trạm khác đã gửi xong cờ quá tải, chúng sẽ phát tiếp 7 bit lặn. Tối đa là hai khung quá tải có thể sử dụng nhằm tạo thời gian trễ giữa hai khung dữ liệu hoặc khung yêu cầu dữ liệu.

<!-- Image (109, 42, 891, 330) -->
