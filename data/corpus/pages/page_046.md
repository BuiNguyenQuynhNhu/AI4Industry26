<!-- PAGE 46 | SOURCE page_046.png | ENGINE qwen_vl -->
# 2.3 Cấu trúc mạng

## 2.3.1 Cấu trúc vòng

### a) By-pass sự cố đường dây giữa 1 và 2
![Hình 2.10: Xử lý sự cố trong mạch vòng dúp](img/page_046.png)

### b) Dấu tắt do sự cố tại trạm 3
![Hình 2.10: Xử lý sự cố trong mạch vòng dúp](img/page_046.png)

Một kỹ thuật khác được áp dụng xử lý sự cố tại một trạm là dùng các bộ chuyển mạch by-pass tự động, như minh họa trên Hình 2.11. Mỗi trạm thiết bị sẽ được đầu với mạch vòng nhờ bộ chuyển mạch này. Trong trường hợp sự cố xảy ra, bộ chuyển mạch sẽ tự động phát hiện và ngắt mạch, bỏ qua thiết bị được nối mạng qua nó.

Cấu trúc mạch vòng được sử dụng trong một số hệ thống có độ tin cậy cao như INTERBUS, Token-Ring (IBM) và đặc biệt là FDDI.

![Hình 2.11: Sử dụng bộ chuyển mạch by-pass trong mạch vòng](img/page_046.png)

a) Trước khi xảy ra sự cố
b) Sau khi xảy ra sự cố

### 2.3.2 Cấu trúc hình sao

#### Cấu trúc hình sao
![Hình 2.12: Cấu trúc hình sao](img/page_046.png)

Cấu trúc hình sao là một cấu trúc mạng có một trạm trung tâm quan trọng hơn tất cả các nút khác, nút này sẽ điều khiển hoạt động truyền thông của toàn mạng. Các thành viên khác được kết nối gián tiếp với nhau qua trạm trung tâm. Tương tự như cấu trúc mạch vòng, có thể nhận thấy ở đây kiểu liên kết về mặt vật lý là điểm-điểm. Tuy nhiên, liên kết về mặt logic vẫn có thể là nhiều điểm. Nếu trạm trung tâm đóng vai trò tích cực,
