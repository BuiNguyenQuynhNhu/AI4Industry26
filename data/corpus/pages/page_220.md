<!-- PAGE 220 | SOURCE page_220.png | ENGINE qwen_vl -->
# 4.6 AS-I

## 4.6.2 Cấu trúc mạng và cáp truyền

Cấu trúc của một mạng AS-I có thể lựa chọn tùy ý theo yêu cầu kỹ thuật cũng như đặc điểm vị trí và phạm vi đi đây, vì thế việc thiết kế cấu hình và thực hiện dự án trở nên dễ dàng. Ví dụ, có thể chọn cấu trúc đường thẳng (daisy-chain hoặc trunk-line/drop-line), hoặc cấu trúc cây như một mạng cung cấp điện bình thường. Các thành viên tham gia có thể được phân bố đều trên đường truyền, hoặc có thể sắp xếp theo nhóm và ghép nối qua đường trục hoặc đường nhánh. Không giống như các hệ thống khác có cấu trúc bus, AS-I không yêu cầu sử dụng trở đầu cuối.

Trong một mạng AS-I có một trạm chủ duy nhất đóng vai trò kiểm soát toàn bộ hoạt động giao tiếp trong mạng, như được minh họa trên Hình 4.27. Trạm chủ này có thể là một máy tính điều khiển như PLC, PC hay CNC, hoặc có thể là một bộ nối bus trường (fieldbus coupler). Trong trường hợp trạm chủ là một bộ nối bus trường, nó có nhiệm vụ chuyển đổi giao thức giữa một đoạn bus trường (ví dụ PROFIBUS-DP) với mạng AS-I. Các trạm tổ còn lại có thể là một module tích cực ghép nối với tối đa 4 bộ cảm biến hoặc cơ cấu chấp hành thông thường, hoặc chính là một cảm biến/cơ cấu chấp hành có tích hợp giao diện AS-i (trạm tổ) được nối trực tiếp hay qua một bộ chia với đường truyền.

Hình 4.27: Nguyên tắc ghép nối thiết bị trong một hệ AS-i

![Hình 4.27: Nguyên tắc ghép nối thiết bị trong một hệ AS-i](page_220.png)
