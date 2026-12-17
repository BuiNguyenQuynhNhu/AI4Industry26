<!-- PAGE 47 | SOURCE page_047.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

nó có thể đảm đương nhiệm vụ kiểm soát toàn bộ việc truyền thông của mạng, còn nếu không sẽ chỉ như một bộ chuyển mạch.

Một nhược điểm của cấu trúc hình sao là sự cố ở trạm trung tâm sẽ làm tê liệt toàn bộ các hoạt động truyền thông trong mạng. Vì vậy, trạm trung tâm thường phải có độ tin cậy rất cao. Người ta phân biệt giữa hai loại trạm trung tâm: trạm tích cực và trạm thụ động. Một trạm thụ động chỉ có vai trò trung chuyển thông tin, trong khi một trạm tích cực kiểm soát toàn bộ các hoạt động giao tiếp trong mạng.

Một nhược điểm tiếp theo của cấu trúc hình sao là tốn dây dẫn, nếu như khoảng trung bình giữa các trạm nhỏ hơn khoảng cách từ chúng tới trạm trung tâm. đương nhiên, trong các hệ thống viễn thông không thể tránh khỏi phải dùng cấu trúc này. Đối với mạng truyền thông công nghiệp, cấu trúc hình sao tìm thấy trong các phạm vi nhỏ, ví dụ các bộ chia, thường dùng vào mục đích mở rộng các cấu trúc khác. Lưu ý rằng, trong nhiều trường hợp một mạng cấu trúc hình sao về mặt vật lý lại có cấu trúc logic như một hệ bus, bởi các trạm vẫn có thể tự do liên lạc như không có sự tồn tại của trạm trung tâm. Chính các hệ thống mạng Ethernet công nghiệp ngày nay sử dụng phổ biến cấu trúc này kết hợp với kỹ thuật chuyển mạch và phương pháp truyền dẫn tốc độ cao.

![Hình 2.12: Cấu trúc hình sao](img/page_047.png)

## 2.3.4 Cấu trúc cây

Cấu trúc cây thực chất không phải là một cấu trúc cơ bản. Một mạng có cấu trúc cây chính là sự liên kết của nhiều mạng con có cấu trúc đường thẳng, mạch vòng hoặc hình sao như Hình 2.13 minh họa. Đặc trưng của cấu trúc cây là sự phân cấp đường dẫn. Để chia từ đường trục ra các đường nhánh, có thể dùng các bộ nối tích cực (active coupler), hoặc nếu
