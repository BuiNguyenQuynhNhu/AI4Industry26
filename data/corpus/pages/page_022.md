<!-- PAGE 22 | SOURCE page_022.png | ENGINE qwen_vl -->
# Chương 1: Mở đầu

## 1. Bus hệ thống, bus điều khiển

Các hệ thống mạng công nghiệp được dùng để kết nối các máy tính điều khiển và các máy tính trên cấp điều khiển giám sát với nhau được gọi là **bus hệ thống** (*system bus*) hay **bus quá trình** (*process bus*). Khái niệm sau thường chỉ được dùng trong lĩnh vực điều khiển quá trình. Qua bus hệ thống mà các máy tính điều khiển có thể phối hợp hoạt động, cung cấp dữ liệu quá trình cho các trạm kỹ thuật và trạm quan sát (có thể gắn tiếp thông qua hệ thống quản lý có sở dữ liệu trên các trạm phía trên). Thông tin không những được trao đổi theo chiều dọc, mà còn theo chiều ngang. Các trạm kỹ thuật, trạm vận hành và các trạm chủ cũng trao đổi dữ liệu qua bus hệ thống¹. Ngoài ra các máy in báo cáo và lưu trữ dữ liệu cũng có thể được kết nối qua mạng này.

Chú ý sự phân biệt giữa các khái niệm bus trường và bus hệ thống không bắt buộc nằm ở sự khác nhau về kiểu bus được sử dụng, mà ở mục đích sử dụng - hay nói cách khác là ở các thiết bị được ghép nối. Trong một số giải pháp, một kiểu bus duy nhất được dùng cho cả ở hai cấp này.

Đối với bus hệ thống, tùy theo lĩnh vực ứng dụng mà đòi hỏi về tính năng thời gian thực có được đặt ra một cách ngặt nghèo hay không. Thời gian phản hồi tiêu biểu nằm trong khoảng một vài trăm miligây, trong khi lưu lượng thông tin cần trao đổi lớn hơn nhiều so với bus trường. Tốc độ truyền thông tiêu biểu của bus hệ thống nằm trong phạm vi từ vài trăm kbit/s đến vài Mbit/s.

Khi bus hệ thống được sử dụng chỉ để ghép nối theo chiều ngang giữa các máy tính điều khiển, người ta thường dùng khái niệm **bus điều khiển**. Vai trò của bus điều khiển là phục vụ trao đổi dữ liệu thời gian thực giữa các trạm điều khiển trong một hệ thống có cấu trúc phân tán. Bus điều khiển thông thường có tốc độ truyền không cao, nhưng yêu cầu về tính năng thời gian thực thường rất khắt khe.

Do các yêu cầu về tốc độ truyền thông và khả năng kết nối dễ dàng nhiều loại máy tính, hầu hết các kiểu bus hệ thống thông dụng đều dựa trên nền Ethernet, ví dụ Industrial Ethernet, Fieldbus Foundation's High

---

¹ Trong một số giải pháp hệ thống, một mạng riêng - gọi là *terminal bus* - được sử dụng nối máy chủ với các trạm kỹ thuật và trạm vận hành. Tuy nhiên đây là một vấn đề thiết kế giải pháp, thực ra *terminal bus* không có đặc trưng gì khác so với bus hệ thống.
