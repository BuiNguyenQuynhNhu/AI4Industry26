<!-- PAGE 214 | SOURCE page_214.png | ENGINE qwen_vl -->
# 4.5 INTERBUS

## 4.5.4 Cấu trúc bức điện

Phần trên đã trình bày, INTERBUS thực hiện truyền khung tổng hợp sử dụng thanh ghi dịch chuyển. Dữ liệu đầu ra quá trình cho các thiết bị ngoại vi được trạm chủ đưa vào bộ nhớ đệm đầu ra tương ứng với thứ tự vật lý của các trạm trên mạch vòng.

Như minh họa trên Hình 4.24, một khung truyền tuần hoàn bắt đầu với một dây 16 bit, gọi là từ loopback. Từ loopback sẽ phải đi qua tất cả các trạm và là thông tin được đọc trở lại trạm chủ sau cùng. Như vậy, sự vẹn toàn của từ loopback cũng cơ bản nói lên độ tin cậy của đường truyền và tính sẵn sàng của các trạm.

![Hình 4.24: Cấu trúc khung giao thức INTERBUS (lớp 2)](img/page_214.png)

Sau từ loopback là phần dữ liệu sử dụng, bao gồm dữ liệu vào/ra quá trình và dữ liệu tham số. Cuối phần dữ liệu là 32 bit thông tin kiểm lỗi khung FCS, trong đó 16 bit đầu là mã CRC và 16 bit sau (CNTR) chứa thông tin chỉ tiết về trạng thái lỗi. Do cấu trúc liên kết điểm-điểm, cơ chế kiểm lỗi luôn được thực hiện giữa hai thiết bị kề cạnh. Mỗi trạm đều có trách nhiệm kiểm lỗi dựa trên phương pháp CRC và thông báo trạng thái lỗi qua 16 bit CNTR của ô FCS.

Bên cạnh chu trình truyền dữ liệu sử dụng mô tả trên đây, một chu trình nhận dạng cũng được định nghĩa trong lớp liên kết dữ liệu của INTERBUS. Chu trình này phục vụ cho việc quản trị, cấu hình bus. Mỗi trạm thiết bị có một mã căn cước (lớp 2) mang thông tin về kiểu thiết bị cũng như số lượng dữ liệu sử dụng. Trong một chu kỳ nhận dạng, trạm chủ đọc thông tin này từ tất cả các trạm khác và dựa trên cơ sở đó để thiết lập cấu hình khung tổng hợp cho chu trình truyền dữ liệu.

Trong việc truyền dẫn ở lớp 1, INTERBUS sử dụng chế độ không đồng bộ với thủ tục start/stop. Khung giao thức ở lớp 2 được chia thành các ký tự 8 bit, kể cả từ loopback và các ô CRC, CNTR. Mỗi ký tự được bổ sung 5 bit, bao gồm các bit khởi đầu và kết thúc cũng như các thông tin hỗ trợ khác như kiểu bức điện, kiểu và thủ tục chu trình. Hình 4.25 minh họa cấu trúc các bức điện được xây dựng ở lớp 1 của INTERBUS.
