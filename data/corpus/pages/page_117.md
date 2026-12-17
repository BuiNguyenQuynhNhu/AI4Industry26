<!-- PAGE 117 | SOURCE page_117.png | ENGINE qwen_vl -->
# Chương 3: Các thành phần hệ thống mạng

Chương này giới thiệu các thành phần cơ bản trong một hệ thống mạng truyền thông công nghiệp như phương tiện truyền dẫn, phần cứng và phần mềm giao diện mạng, thiết bị liên kết mạng và các linh kiện mạng khác.

## 3.1 Phương tiện truyền dẫn

Môi trường truyền dẫn hay phương tiện truyền dẫn ảnh hưởng lớn tới chất lượng tín hiệu, tới độ bền vững của tín hiệu với nhiều bên ngoài và tính tương thích điện tử của hệ thống truyền thông. Tốc độ truyền dẫn và khoảng cách truyền dẫn tùy đa cho phép cũng phụ thuộc vào sự lựa chọn phương tiện truyền dẫn. Ngoài các đặc tính kỹ thuật, các phương tiện truyền dẫn còn khác nhau ở mức độ tiện lợi sử dụng (lắp đặt, đầu dây) và giá thành. Bên cạnh chuẩn truyền dẫn, mỗi hệ thống bus đều có qui định chặt chẽ về chủng loại và các chỉ tiêu chất lượng của môi trường truyền dẫn được phép sử dụng. Tuy nhiên, trong khi qui định về chuẩn truyền dẫn thuộc lớp vật lý thì môi trường truyền dẫn lại nằm ngoài phạm vi đề cập của mô hình qui chiếu OSI.

Nếu không xét tới các đặc điểm riêng biệt của từng hệ thống mạng cụ thể (ví dụ phương pháp truy nhập bus), tốc độ truyền tối đa của một kênh truyền dẫn phụ thuộc vào (độ rộng) băng thông của kênh truyền. Đối với môi trường không có nhiễu, theo thuyết Nyquist thì:

Tốc độ bit tối đa (bits/s) = $2H \log_{2} X$,

trong đó $H$ là băng thông của kênh truyền và $X$ là số mức trạng thái tín hiệu được sử dụng trong mã hóa bit. Đối với các hệ thống mạng truyền thông công nghiệp sử dụng tín hiệu nhị phân, ta có $X = 2$ và tốc độ bit (tính bằng bit/s) sẽ không bao giờ vượt quá hai lần độ rộng băng thông.

Bên cạnh sự hạn chế bởi băng thông của kênh truyền dẫn, tốc độ truyền tối đa thực tế còn bị giảm đáng kể bởi tác động của nhiễu. Shannon
