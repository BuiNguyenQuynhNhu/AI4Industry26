<!-- PAGE 55 | SOURCE page_055.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Có thể thấy, chuẩn này không đưa ra bất kỳ một qui định nào về cấu trúc một bức điện, cũng như không định nghĩa bất cứ một chuẩn dịch vụ cụ thể nào. OSI chỉ là một mô hình kiến trúc phân lớp với mục đích phục vụ việc sắp xếp và đổi chiều các hệ thống truyền thông có sẵn, trong đó có cả việc so sánh, đổi chiều các giao thức và dịch vụ truyền thông, cũng như cơ sở cho việc phát triển các hệ thống mới.

Theo mô hình OSI, chức năng hay dịch vụ của một hệ thống truyền thông được chia thành bảy lớp, tương ứng với mỗi lớp dịch vụ là một lớp giao thức. Các lớp này có thể do phần cứng hoặc phần mềm thực hiện, tuy nhiên chuẩn này không đề cập tới chi tiết một đối tác truyền thông phải thực hiện từng lớp đó như thế nào. Một lớp trên thực hiện dịch vụ của mình trên cơ sở sử dụng các dịch vụ ở một lớp phía dưới và theo đúng giao thức qui định tương ứng. Thông thường, các dịch vụ cấp thấp do phần cứng (các vi mạch điện tử) thực hiện, trong khi các dịch vụ cao cấp do phần mềm (hệ điều hành, phần mềm điều khiển, phần mềm ứng dụng) đảm nhiệm.

Việc phân lớp không những có ý nghĩa trong việc mô tả, đổi chiều các hệ thống truyền thông, mà còn giúp ích cho việc thiết kế các thành phần điện diện mạng. Một lớp bất kỳ trong bảy lớp có thể thay đổi trong cách thực hiện mà không ảnh hưởng tới các lớp khác, chừng nào nó giữ nguyên giao diện với lớp trên và lớp dưới nó. Vì đây là một mô hình qui chiếu có tính chất dùng để tham khảo, không phải hệ thống truyền thông nào cũng thực hiện đầy đủ cả bảy lớp đó. Ví dụ, vì lý do hiệu suất trao đổi thông tin và giá thành hiện tại, đối với các hệ thống bus truyền thông thường chỉ thực hiện các lớp 1, 2 và 7. Trong các trường hợp này, có thể một số lớp không thực sự cần thiết hoặc chức năng của chúng được gộp với một lớp khác (ví dụ với lớp ứng dụng).

Một mô hình qui chiếu tạo ra cơ sở, nhưng không đảm bảo khả năng tương tác giữa các hệ thống truyền thông, các thiết bị truyền thông khác nhau. Với việc định nghĩa bảy lớp, OSI đưa ra một mô hình trừu tượng cho các quá trình giao tiếp phân cấp. Nếu hai hệ thống thực hiện cùng các dịch vụ và trên cơ sở một giao thức giống nhau ở một lớp, thì có nghĩa là hai hệ thống đó có khả năng tương tác ở lớp đó. Mô hình OSI có thể coi như một công trình khung, hỗ trợ việc phát triển và đặc tả các chuẩn giao thức.

Các lớp trong mô hình qui chiếu OSI và quan hệ giữa chúng với nhau được minh họa trên Hình 2.16. Tương ứng với mỗi lớp là một (nhóm) chức năng đặc trưng cho các dịch vụ và giao thức.

[FIGURE:p2_16_f1 | img:page_055.png]
**Hình 2.16:** Các lớp trong mô hình qui chiếu OSI và quan hệ giữa chúng với nhau.

| Lớp | Chức năng đặc trưng | Dịch vụ | Giao thức |
| :--- | :--- | :--- | :--- |
| 7 | Ứng dụng | Dịch vụ ứng dụng | Giao thức ứng dụng |
| 6 | Trình diễn | Dịch vụ trình diễn | Giao thức trình diễn |
| 5 | Phiên dịch | Dịch vụ phiên dịch | Giao thức phiên dịch |
| 4 | Hội nghị | Dịch vụ hội nghị | Giao thức hội nghị |
| 3 | Mạng | Dịch vụ mạng | Giao thức mạng |
| 2 | Kết nối dữ liệu | Dịch vụ kết nối dữ liệu | Giao thức kết nối dữ liệu |
| 1 | Truyền dẫn vật lý | Dịch vụ truyền dẫn vật lý | Giao thức truyền dẫn vật lý |
