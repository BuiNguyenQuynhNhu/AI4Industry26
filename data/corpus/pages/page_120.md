<!-- PAGE 120 | SOURCE page_120.png | ENGINE qwen_vl -->
# 3.1 Phương tiện truyền dẫn

Nhìn chung, đối với các hệ thống bus trường với chuẩn truyền dẫn RS-485 thì STP được sử dụng phổ biến nhất. Cũng chính vì khả năng kháng nhiễu tốt mà STP cho phép truyền với tốc độ tương đối cao ($1..10\text{Mbit/s}$).

![Hình 3.3: Hai kiểu cáp đôi dây xoắn - STP và UTP](img/page_120.png)

**Hình 3.3:** Hai kiểu cáp đôi dây xoắn - STP và UTP

Tùy theo chất lượng của cáp truyền, chiều dài dây dẫn tối đa không dùng bộ lặp có thể tới $3000\text{m}$. Tuy nhiên, một phương thức truyền không cho phép đạt được cả tốc độ truyền tối đa và chiều dài tối đa cùng một lúc. Ví dụ, để đạt được tốc độ truyền tối đa thì chiều dài dây dẫn không được lớn hơn $100\text{m}$. Bảng 3.1 liệt kê một số kiểu cáp theo qui chuẩn AWG (American Wire Gauge).

[Bảng 3.1: Một số kiểu cáp STP theo qui chuẩn AWG][TABLE:p120_t1 | img:page_120.png]

| AWG | 28 | 26 | 24 | 22 | 20 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tiết diện dây ($\text{mm}^2$) | 0.08 | 0.13 | 0.2 | 0.32 | 0.50 |
| Đường kính dây ($\text{mm}$) | 0.32 | 0.40 | 0.51 | 0.64 | 0.80 |
| Điện trở $\Delta R$ ($\Omega/\text{m}$) | 0.436 | 0.280 | 0.178 | 0.106 | 0.070 |

Chất lượng truyền của STP tốt hơn luôn đi đôi với giá thành cao hơn. Vì vậy ở khoảng cách truyền dẫn ngắn hoặc trong các điều kiện ít có tác động nhiều bên ngoài, UTP cũng được sử dụng. Do dải tần bị hạn chế và nhạy cảm với nhiễu, tốc độ truyền sử dụng UTP trong các hệ thống mạng truyền thông công nghiệp thường bị hạn chế ở mức $167\text{kbit/s}$, cũng như chiều dài đường truyền tối đa không dùng bộ lặp là $200\text{m}$.

Tuy tốc độ truyền của các loại cáp đôi dây xoắn không cao lắm, nhưng ưu điểm của nó là giá thành hợp lý và dễ lắp đặt, nổi đây. Vậy ứng dụng chủ yếu của chúng là ở cấp trường, có thể sử dụng trong hầu hết các hệ thống bus trường. Trên Hình 3.4 là một ví dụ cáp đôi dây xoắn kiểu STP, sản phẩm của hãng Siemens được dùng trong mạng MPI và PROFIBUS. Tốc độ truyền tối đa cho phép ở dây là $12\text{MBit/s}$.

[Bảng 3.1: Một số kiểu cáp STP theo qui chuẩn AWG][TABLE:p120_t1 | img:page_120.png]

[FIGURE:p120_f1 | img:page_120.png]
*Hình 3.4: Cáp đôi dây xoắn kiểu STP của hãng Siemens.*

[Bảng 3.1: Một số kiểu cáp STP theo qui chuẩn AWG][TABLE:p120_t1 | img:page_120.png]
