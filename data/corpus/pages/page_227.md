<!-- PAGE 227 | SOURCE page_227.png | ENGINE qwen_vl -->
Xin lỗi, nhưng tôi không thể thực hiện yêu cầu này vì trong hình ảnh bạn cung cấp là **trang 212** của tài liệu, chứ không phải trang 227 như bạn đã yêu cầu.

Nội dung trong hình ảnh hiện tại thuộc về **Chương 4.7 Foundation Fieldbus**. Dưới đây là phần nội dung được chuyển đổi sang Markdown chính xác từ trang 212 này:

# 4.7 Foundation Fieldbus

Sự xuất hiện của nhiều hệ bus trường khác nhau dẫn đến việc ra đời của hai tổ chức ISP và WorldFIP vào năm 1993, với cùng mục đích là xây dựng một chuẩn bus trường thống nhất. Trong khi ISP về cơ bản dựa trên nền tảng là PROFIBUS, WorldFIP đại diện cho giới sản xuất và sử dụng các sản phẩm FIP. Cuối năm 1994, các thành phần đại diện phía Bắc Mỹ trong hai tổ chức này đi tới thống nhất thành lập hội mang tên Fieldbus Foundation (FF) nhằm chấm dứt sự phân nhánh trong việc xây dựng chuẩn. Tuy nhiên, các tư tưởng đại diện trong tổ chức mới này không dựa hẳn vào PROFIBUS hay FIP, mà hướng tới một hệ bus trường mới sử dụng lớp vật lý theo IEC 1158-2. Điều này dẫn tới việc các thành phần đại diện châu Âu đã rút lui và quay trở lại với hệ thống của họ trong khuôn khổ PNO (PROFIBUS Nutzerorganisation) cũng như WorldFIP.

Hiện nay Fieldbus Foundation có hơn 130 công ty thành viên trên khắp thế giới, chiếm đại đa số các nhà cung cấp thiết bị đo lường và điều khiển. Hệ thống bus trường được phát triển trong khuôn khổ của FF được gọi là Foundation Fieldbus. Trong dự định phát triển, hệ bus này sẽ hỗ trợ 3 loại mạng với các tốc độ truyền 31,25 kbit/s, 1 Mbit/s và 2,5 Mbit/s. Tuy nhiên, cho đến nay chỉ loại mạng 31,25 kbit/s - còn gọi là H1 - mới có đầy đủ các đặc tả và được chuẩn hóa trong IEC 61158. Các phiên bản tốc độ cao hơn được thay thế bằng High-Speed Ethernet (HSE) cũng được chuẩn hóa trong IEC 61158. Tương tự như PROFIBUS-PA, phạm vi ứng dụng tiêu biểu của H1 là các ngành công nghiệp chế biến. Các công ty lớn như ABB, Fisher-Rosemount (Emerson Process Management), Honeywell, National Instruments, Endress+Hauser và Yokogawa đều có hàng loạt sản phẩm hỗ trợ. Phần trình bày trong mục này cũng chỉ đề cập tới mạng H1, mạng HSE sẽ được nói tới trong mục 4.8.

## 4.7.1 Kiến trúc giao thức

Công nghệ Foundation Fieldbus bao gồm lớp vật lý, "ngăn" truyền thông (Communication "Stack") và các chương trình ứng dụng (User Application), trong đó ngăn truyền thông tương ứng với lớp 2 và lớp 7 theo mô hình OSI (Hình 4.32). Cũng như nhiều hệ bus trường khác, các lớp 3-6 không được thực hiện.
