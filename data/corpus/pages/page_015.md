<!-- PAGE 15 | SOURCE page_015.png | ENGINE qwen_vl -->
# Chương 4: MẠNG TRUYỀN THÔNG VÀ GIAO TIẾP INDUSTRIAL

## Mục 4.1: TỔ QUAN VỀ CÁC GIẢI PHÁP GIAO TIẾP INDUSTRIAL

### Tiểu mục 4.1.1: CẤU TRÚC VÀ NGUYÊN TẮC LÀM VIỆC CỦA INTERBUS

Hình 4.20: Kiến trúc giao thức INTERBUS .................................................................................... 194

Hình 4.21: Cấu trúc mạng INTERBUS tiêu biểu ................................................................................. 195

Hình 4.22: Nguyên tắc làm việc của INTERBUS ............................................................................. 197

Hình 4.23: Giao thức truyền INTERBUS .......................................................................................... 198

Hình 4.24: Cấu trúc khung giao thức INTERBUS (lớp 2) ................................................................ 199

Hình 4.25: Cấu trúc bức điện INTERBUS (lớp 1) .......................................................................... 200

Hình 4.26: Ghép nối cảm biến và cơ cấu chấp hành số với AS-i .................................................. 204

Hình 4.27: Nguyên tắc ghép nối thiết bị trong một hệ AS-1 ............................................................. 205

Hình 4.28: Ví dụ cấu hình mạng AS-1 .............................................................................................. 206

Hình 4.29: Cấu trúc bức điện AS-1 ................................................................................................... 208

Hình 4.30: Cấu trúc các lệnh gọi từ trạm chủ AS-1 ....................................................................... 208

Hình 4.31: Mã hóa đường truyền AS-I sử dụng phương pháp APM ............................................... 209

Hình 4.32: Kiến trúc giao thức Foundation Fieldbus ........................................................................... 213

Hình 4.33: Các cấu trúc mạng Foundation Fieldbus ......................................................................... 214

Hình 4.34: Các tín hiệu trong mạng Foundation Fieldbus ................................................................ 215

Hình 4.35: Các cơ chế giao tiếp trong Foundation Fieldbus ............................................................. 217

Hình 4.36: Cấu trúc bức điện trong Foundation Fieldbus ................................................................ 218

Hình 4.37: Mã hóa các ô khởi đầu và ngăn cách trong bức điện Foundation Fieldbus .................... 218

Hình 4.38: Các thiết bị trường ảo tiêu biểu trong Foundation Fieldbus ............................................ 220

Hình 4.39: Ví dụ các khối chức năng trong một vòng kín điều khiển .............................................. 222

Hình 4.40: Mô tả các khối chức năng ứng dụng ............................................................................ 223

Hình 4.41: Ethernet/IEEE 802.3 trong tập chuẩn IEEE 802................................................................ 224

Hình 4.42: Ba kiểu mạng Ethernet với cáp đồng trục và đôi dây xoắn ......................................... 226

Hình 4.43: Cấu trúc khung MAC theo IEEE 802.3/Ethernet ........................................................... 228

Hình 4.44: Hiệu suất đường truyền Ethernet 10 Mbit/s ................................................................... 231

Hình 4.45: Sử dụng bộ lặp trong mạng LAN 802.3 chuyển mạch .................................................. 232

Hình 4.46: Kiến trúc giao thức HSE ................................................................................................. 235

Hình 4.47: Một cấu hình dự phòng HSE tiêu biểu ......................................................................... 236

Hình 5.1: Mô hình giao tiếp mạng theo IEC 61131 ......................................................................... 247

Hình 5.2: Kiến trúc sơ lược của OPC ............................................................................................. 251

Hình 5.3: OPC Custom Interfaces .................................................................................................... 252

### Tiểu mục 4.1.2: GIỚI THIỆU TỔNG QUAN VỀ CÁC GIẢI PHÁP GIAO TIẾP INDUSTRIAL

Các giải pháp giao tiếp công nghiệp hiện nay được chia thành nhiều nhóm chính dựa trên kiến trúc mạng và giao thức truyền dẫn. Trong đó, **INTERBUS** nổi bật với vai trò là một trong những hệ thống giao tiếp công nghiệp đầu tiên được phát triển tại Đức, đặc biệt phù hợp cho các ứng dụng trong ngành công nghiệp hóa chất và xử lý kim loại. Hệ thống này sử dụng kiến trúc lớp mở, hỗ trợ cả truyền dẫn qua dây cặp xoắn đôi và cáp đồng trục, với tốc độ truyền dữ liệu lên đến 1 Mbps.

Một giải pháp khác đáng chú ý là **Foundation Fieldbus**, được phát triển bởi Hiệp hội Công nghiệp Điện tử Quốc tế (IEA) nhằm đáp ứng nhu cầu kết nối các thiết bị đo lường và điều khiển trong các nhà máy hóa chất và dầu khí. Hệ thống này sử dụng giao thức truyền dẫn chuyên dụng, hỗ trợ cả truyền dẫn qua dây cặp xoắn đôi và cáp đồng trục, với tốc độ truyền dữ liệu lên đến 1 Mbps.

Ngoài ra, còn có các giải pháp như **AS-i**, **PROFIBUS-DP**, **HSE**, và **Ethernet** cũng đóng vai trò quan trọng trong việc cung cấp các giải pháp giao tiếp công nghiệp đa dạng và linh hoạt.

### Tiểu mục 4.1.3: CHI TIẾT VỀ GIẢI PHÁP GIAO TIẾP INDUSTRIAL

#### 4.1.3.1. INTERBUS

INTERBUS là một trong những hệ thống giao tiếp công nghiệp đầu tiên được phát triển tại Đức, đặc biệt phù hợp cho các ứng dụng trong ngành công nghiệp hóa chất và xử lý kim loại. Hệ thống này sử dụng kiến trúc lớp mở, hỗ trợ cả truyền dẫn qua dây cặp xoắn đôi và cáp đồng trục, với tốc độ truyền dữ liệu lên đến 1 Mbps.

**Cấu trúc mạng:**

INTERBUS sử dụng kiến trúc mạng điểm-điểm (point-to-point), trong đó mỗi thiết bị đều được kết nối trực tiếp với một trạm chủ duy nhất. Điều này giúp giảm thiểu sự phức tạp trong cấu trúc mạng và tăng cường tính ổn định của hệ thống.

**Nguyên tắc làm việc:**

INTERBUS hoạt động dựa trên nguyên tắc "pull" (kéo), trong đó trạm chủ sẽ yêu cầu thông tin từ các thiết bị con, và các thiết bị con sẽ trả về thông tin khi được yêu cầu. Điều này giúp giảm thiểu sự phức tạp trong cấu trúc mạng và tăng cường tính ổn định của hệ thống.

**Giao thức truyền:**

INTERBUS sử dụng giao thức truyền dẫn dựa trên mô hình OSI, với các lớp chính bao gồm:

*   Lớp vật lý (Layer 1): Định nghĩa các tín hiệu điện và cơ chế truyền dẫn.
*   Lớp liên kết dữ liệu (Layer 2): Quản lý việc truyền dữ liệu giữa các thiết bị.
*   Lớp mạng (Layer 3): Quản lý việc định tuyến và định danh các thiết bị.
*   Lớp vận dụng (Layer 4): Cung cấp các dịch vụ cho các ứng dụng cụ thể.

**Cấu trúc khung giao thức:**

INTERBUS sử dụng cấu trúc khung giao thức với các phần tử chính bao gồm:

*   Header: Chứa thông tin về nguồn gốc và đích của gói dữ liệu.
