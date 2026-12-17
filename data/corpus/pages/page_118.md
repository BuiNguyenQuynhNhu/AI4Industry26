<!-- PAGE 118 | SOURCE page_118.png | ENGINE qwen_vl -->
# 3.1 Phương tiện truyền dẫn

đã chỉ ra rằng, tốc độ truyền bit tối đa của một kênh truyền dẫn có băng thông $H$ (Hz) và tỉ lệ tín hiệu-nhiễu $S/N$ (signal-to-noise ratio) được tính theo công thức:

$$ \text{Tốc độ bit tối đa (bits/s)} = H \log_{2} (1+S/N) $$

Từ các phân tích trên đây, ta có thể thấy rằng độ rộng băng thông và khả năng kháng nhiễu là hai yếu tố quyết định tới chất lượng của đường truyền. Bên cạnh đó, khoảng cách truyền tối đa phụ thuộc vào độ suy giảm của tín hiệu trên đường truyền.

Trong kỹ thuật truyền thông nói chung cũng như truyền thông công nghiệp nói riêng, người ta sử dụng các phương tiện truyền dẫn sau:

*   **Cáp điện:** Cáp đồng trục, đôi dây xoắn, cáp trộn
*   **Cáp quang:** Cáp sợi thủy tinh (đa chế độ, đơn chế độ), sợi chất dẻo
*   **Vô tuyến:** Sóng truyền thanh (radio AM, FM), sóng truyền hình (TV), vi sóng (microwave), tia hồng ngoại (UV).

Dải tần của một số phương tiện truyền dẫn tiêu biểu được mô tả trên Hình 3.1.

![Hình 3.1: Dải tần của các phương tiện truyền dẫn tiêu biểu](page_103.png)

**Hình 3.1:** Dải tần của các phương tiện truyền dẫn tiêu biểu

Loại cáp điện phổ biến nhất trong các hệ bus trường là đôi dây xoắn. Đối với các ứng dụng có yêu cầu cao về tốc độ truyền và độ bền với nhiều thì cáp đồng trục là sự lựa chọn tốt hơn. Cáp quang cũng được sử dụng rộng rãi trong các ứng dụng có phạm vi địa lý rộng, môi trường xung quanh nhiều mạnh hoặc dễ xâm thực, hoặc có yêu cầu cao về độ tin cậy cũng như tốc độ truyền dữ liệu.
