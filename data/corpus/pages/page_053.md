<!-- PAGE 53 | SOURCE page_053.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## 2.4.3 Mô hình lớp

Để trao đổi dữ liệu giữa hai thiết bị, các thủ tục, giao thức cần thiết có thể tương đối phức tạp. Rõ ràng điều cần ở đây là sự cộng tác của hai đối tác truyền thông trên một mức trừ tượng cao. Thay vì phải thực hiện tất cả các bước cần thiết trong một module duy nhất, có thể chia nhỏ thành các phần việc có thể thực hiện độc lập. Trong mô hình lớp, các phần việc được sắp xếp theo chiều dọc thành từng lớp, tương ứng với các lớp dịch vụ và các lớp giao thức khác nhau. Mỗi lớp giải quyết một nhiệm vụ rõ ràng phục vụ việc truyền thông. Một dịch vụ ở lớp trên sử dụng dịch vụ của lớp dưới ngay kề nó.

Để thực hiện một dịch vụ truyền thông, mỗi bức điện được xử lý qua nhiều lớp trên cơ sở các giao thức qui định, gọi là xử lý giao thức theo mô hình lớp. Mỗi lớp ở đây có thể thuộc chức năng của phần cứng hoặc phần mềm. Càng ở lớp cao hơn thì phần mềm càng chiếm vai trò quan trọng, trong khi việc xử lý giao thức ở các lớp dưới thường được các vi mạch điện tử trực tiếp thực hiện.

Hình 2.15 minh họa nguyên tắc xử lý giao thức theo mô hình lớp. Đúng từ bên gửi thông tin, qua mỗi lớp từ trên xuống dưới, một số thông tin bổ trợ lại được gắn thêm vào phần dữ liệu do lớp trên đưa xuống, gọi là đầu giao thức (protocol header). Bên cạnh đó, thông tin cần truyền đi có thể được chia thành nhiều bức điện có đánh số thứ tự, hoặc một bức điện có thể tổng hợp nhiều nguồn thông tin khác nhau. Người ta cũng dùng các khái niệm như "đồng gói dữ liệu" hoặc "tạo khung" để chỉ các thao tác này.

Một quá trình ngược lại sẽ diễn ra bên nhận thông tin. Các phần header sẽ được các lớp tương ứng đọc, phân tích và tách ra trước khi gửi tiếp lên lớp trên. Các bức điện mang một nguồn thông tin sẽ được tổng hợp lại, hoặc một bức điện mang nhiều nguồn thông tin khác nhau sẽ được phân chia tương ứng. Đến lớp trên cùng, thông tin nguồn được tái tạo.

Với mô hình phân lớp, ý nghĩa của giao thức một lần nữa thể hiện rõ. đương nhiên, để thực hiện truyền thông cần có hai đối tác tham gia, vậy phải tồn tại cùng một tập hợp các hàm phân lớp cả trong hai thiết bị. Quan hệ giao tiếp ở đây chính là quan hệ giữa các lớp tương đương của hai trạm. Chỉ khi các đối tác truyền thông trong các lớp tương đương đều sử dụng chung một ngôn ngữ, tức chung một giao thức mới có thể trao đổi thông tin. Trong trường hợp khác, cần có một phần tử trung gian hiểu cả hai giao thức, gọi chung là bộ chuyển đổi, có thể là bridge hay gateway -

[FIGURE:p053_f1 | img:page_053.png]
**Hình 2.15:** Nguyên tắc xử lý giao thức theo mô hình lớp.
*Cấu trúc:* Minh họa luồng dữ liệu từ bên gửi đến bên nhận qua các lớp.
*Tham chiếu:* Hình 2.15.
*Thứ tự:* Từ trên xuống dưới (gửi) và từ dưới lên trên (nhận).

[FIGURE:p053_f2 | img:page_053.png]
**Hình 2.16:** Sơ đồ mô hình OSI.
*Cấu trúc:* Sơ đồ khối hiển thị 7 lớp từ thấp đến cao.
*Tham chiếu:* Hình 2.16.
*Thứ tự:* Lớp vật lý (Layer 1) ở dưới cùng, Lớp ứng dụng (Layer 7) ở trên cùng.

[FIGURE:p053_f3 | img:page_053.png]
**Hình 2.17:** Mô hình TCP/IP.
*Cấu trúc:* So sánh mô hình OSI và TCP/IP.
*Tham chiếu:* Hình 2.17.
*Thứ tự:* Lớp mạng (Network Layer) và Giao diện mạng (Network Interface Layer) tương ứng.

[FIGURE:p053_f4 | img:page_053.png]
**Hình 2.18:** Mô hình OSI.
*Cấu trúc:* Chi tiết các lớp và chức năng của chúng.
*Tham chiếu:* Hình 2.18.
*Thứ tự:* Lớp vật lý, Lớp liên kết dữ liệu, Lớp mạng, Lớp giao diện mạng, Lớp vận chuyển, Lớp hội nghị, Lớp ứng dụng.

[FIGURE:p053_f5 | img:page_053.png]
**Hình 2.19:** Mô hình TCP/IP.
*Cấu trúc:* Chi tiết các lớp và chức năng của chúng.
*Tham chiếu:* Hình 2.19.
*Thứ tự:* Lớp mạng, Lớp giao diện mạng, Lớp vận chuyển, Lớp ứng dụng.

[FIGURE:p053_f6 | img:page_053.png]
**Hình 2.20:** Mô hình OSI.
*Cấu trúc:* Chi tiết các lớp và chức năng của chúng.
*Tham chiếu:* Hình 2.20.
*Thứ tự:* Lớp vật lý, Lớp liên kết dữ liệu, Lớp mạng, Lớp giao diện mạng, Lớp vận chuyển, Lớp hội nghị, Lớp ứng dụng.

[FIGURE:p053_f7 | img:page_053.png]
**Hình 2.21:** Mô hình TCP/IP.
*Cấu trúc:* Chi tiết các lớp và chức năng của chúng.
*Tham chiếu:* Hình 2.21.
*Thứ tự:* Lớp mạng, Lớp giao diện mạng, Lớp vận chuyển, Lớp ứng dụng.

[FIGURE:p053_f8 | img:page_053.png]
**Hình 2.22:** Mô hình OSI.
*Cấu trúc:* Chi tiết các lớp và chức năng của chúng.
*Tham chiếu:* Hình 2.22.
*Thứ tự:* Lớp vật lý, Lớp liên kết dữ liệu, Lớp mạng, Lớp giao diện mạng, Lớp vận chuyển, Lớp hội nghị, Lớp ứng dụng.

[FIGURE:p053_f9 | img:page_053.png]
**Hình 2.23:** Mô hình TCP/IP.
*Cấu trúc:* Chi tiết các lớp và chức năng của chúng.
*Tham chiếu:* Hình 2.23.
*Thứ tự:* Lớp mạng, Lớp giao diện mạng, Lớp vận chuyển, Lớp ứng dụng.

[FIGURE:p053_f10 | img:page_053.png]
**Hình 2.24:** Mô hình OSI.
*Cấu trúc:* Chi tiết các lớp và chức năng của chúng.
*Tham chiếu:* Hình 2.24.
*Thứ tự:* Lớp vật lý, Lớp liên kết dữ liệu, Lớp mạng, Lớp giao diện mạng, Lớp vận chuyển, Lớp hội nghị, Lớp ứng dụng.

[FIGURE:p053_f11 | img:page
