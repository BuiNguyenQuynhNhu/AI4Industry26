<!-- PAGE 149 | SOURCE page_149.png | ENGINE qwen_vl -->
# Chương 4: Các hệ thống bus tiêu biểu

## 4.1 PROFIBUS

PROFIBUS (*Process Field Bus*) là một hệ thống bus trường được phát triển tại Đức từ năm 1987, do 21 công ty và cơ quan nghiên cứu hợp tác. Sau khi được chuẩn hóa quốc gia với DIN 19245, PROFIBUS đã trở thành chuẩn châu Âu EN 50 170 trong năm 1996 và chuẩn quốc tế IEC 61158 vào cuối năm 1999. Bên cạnh đó, PROFIBUS còn được đưa vào trong chuẩn IEC 61784 – một chuẩn mở rộng trên cơ sở IEC 61158 cho các hệ thống sản xuất công nghiệp. Với sự ra đời của các chuẩn mới IEC 61158 và IEC 61784 cũng như với các phát triển mới gần đây, PROFIBUS không chỉ dừng lại là một hệ thống truyền thông, mà còn được coi là một công nghệ tự động hóa.

Với mục đích quảng bá cũng như hỗ trợ việc phát triển và sử dụng các sản phẩm tương thích PROFIBUS, một tổ chức người sử dụng đã được thành lập, mang tên PROFIBUS Nutzerorganisation (PNO). Từ năm 1995, tổ chức này nằm trong một hiệp hội lớn mang tên PROFIBUS International (PI) với hơn 1.100 thành viên trên toàn thế giới.

PROFIBUS định nghĩa các đặc tính của một hệ thống bus cho phép kết nối nhiều thiết bị khác nhau, từ các các thiết bị trường cho tới vào/ra phân tán, các thiết bị điều khiển và giám sát. PROFIBUS định nghĩa ba loại giao thức là PROFIBUS-FMS, PROFIBUS-DP và PROFIBUS-PA. FMS là giao thức nguyên bản của PROFIBUS, được dùng chủ yếu cho việc giao tiếp giữa các máy tính điều khiển và điều khiển giám sát. Bước tiếp theo là sự ra đời của DP vào năm 1993 - một giao thức đơn giản và nhanh hơn nhiều so với FMS. PROFIBUS-DP được xây dựng tối ưu cho việc kết nối các thiết bị vào/ra phân tán và các thiết bị trường với các máy tính điều khiển. PROFIBUS-FMS và PROFIBUS-DP lúc đầu được sử dụng phổ biến trong các ngành công nghiệp chế tạo, lắp ráp. Tuy nhiên gần đây, vai trò của PROFIBUS-FMS ngày càng mờ nhạt bởi sự cạnh tranh của các hệ dựa trên nền Ethernet (Ethernet/IP, PROFINet, High-Speed Ethernet,...). Trong khi

[FIGURE:p149_f1 | img:page_149.png]
**Mô tả:** Hình vẽ sơ đồ cấu trúc hệ thống PROFIBUS.
**Cấu trúc:**
*   **Phần cứng:** Hiển thị các khối thiết bị trường (Thiết bị điều khiển, Thiết bị giám sát, Thiết bị vào/ra phân tán), các bộ chuyển đổi (Converter), và các thiết bị mạng (Gateway, Router).
*   **Giao thức:** Các đường kẻ đứt và mũi tên chỉ hướng dữ liệu thể hiện luồng thông tin giữa các thành phần.
*   **Nhãn chữ:** Các nhãn "PROFIBUS", "DP", "FMS" được gắn ở các vị trí tương ứng để chỉ rõ giao thức đang hoạt động.
*   **Thứ tự:** Dữ liệu di chuyển từ nguồn (máy tính điều khiển) qua các thiết bị trung gian đến điểm đích (thiết bị trường/giám sát).

[FIGURE:p149_f2 | img:page_149.png]
**Mô tả:** Biểu đồ thời gian minh họa tốc độ xử lý của PROFIBUS-DP so với FMS.
**Cấu trúc:**
*   **Trục X:** Thời gian (Time).
*   **Trục Y:** Tốc độ xử lý (Processing Speed).
*   **Dữ liệu:** Hai đường cong biểu diễn tốc độ của FMS và DP. Đường cong DP nằm cao hơn đáng kể so với FMS, cho thấy tốc độ nhanh hơn.
*   **Nhãn chữ:** Các nhãn "FMS" và "DP" được gắn vào các đường cong tương ứng.
*   **Thứ tự:** Đồ thị cho thấy DP xử lý nhanh hơn FMS trong cùng một khoảng thời gian.

[FIGURE:p149_f3 | img:page_149.png]
**Mô tả:** Khung dữ liệu ví dụ về giao thức PROFIBUS-DP.
**Cấu trúc:**
*   **Khung dữ liệu:** Một khung hình chữ nhật chứa các ô nhỏ đại diện cho các trường dữ liệu.
*   **Các trường:** Các ô
