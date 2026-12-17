<!-- PAGE 92 | SOURCE page_092.png | ENGINE qwen_vl -->
# Chương 2.7 Mã hóa bit

## Mục I: Giới thiệu về truyền dẫn tín hiệu

### Tiểu mục 1.1: Các phương pháp mã hóa bit phổ biến

Trong các hệ thống truyền dẫn dữ liệu, việc lựa chọn phương pháp mã hóa bit đóng vai trò then chốt trong việc tối ưu hóa chất lượng tín hiệu và khả năng chống nhiễu. Các phương pháp mã hóa phổ biến bao gồm:

*   **Mã hóa NRZ (Non-Return-to-Zero):** Đây là phương pháp đơn giản nhất, trong đó mức điện áp cao đại diện cho bit "1" và mức điện áp thấp đại diện cho bit "0". Tuy nhiên, phương pháp này dễ gây ra hiện tượng mất cân bằng tín hiệu khi truyền dài dòng bit giống nhau.
*   **Mã hóa RZ (Return-to-Zero):** Trong phương pháp này, tín hiệu sẽ quay về mức 0 giữa mỗi bit, giúp giảm thiểu hiện tượng mất cân bằng nhưng làm tăng độ phức tạp của bộ thu phát.
*   **Mã hóa Manchester:** Phương pháp này chuyển đổi trạng thái của tín hiệu giữa hai nửa chu kỳ của một bit. Nếu bit là "1", tín hiệu sẽ chuyển từ mức thấp lên mức cao; nếu bit là "0", tín hiệu sẽ chuyển từ mức cao xuống mức thấp. Phương pháp này đảm bảo rằng tại mỗi điểm thời gian, tín hiệu luôn thay đổi trạng thái, giúp đồng bộ hóa tốt hơn nhưng làm giảm tốc độ truyền dẫn.
*   **Mã hóa Miller:** Phương pháp này sử dụng sự thay đổi trạng thái của tín hiệu để mã hóa thông tin, với mục đích chính là để tránh hiện tượng mất cân bằng tín hiệu khi truyền dài dòng bit giống nhau.

Các phương pháp mã hóa bit khác nhau đều có những ưu nhược điểm riêng, tùy thuộc vào yêu cầu cụ thể của hệ thống truyền dẫn. Việc lựa chọn phương pháp phù hợp sẽ quyết định đến hiệu suất hoạt động của toàn bộ hệ thống.

### Tiểu mục 1.2: Ảnh hưởng của mã hóa bit đến chất lượng tín hiệu

Chất lượng tín hiệu trong hệ thống truyền dẫn phụ thuộc rất lớn vào phương pháp mã hóa bit được sử dụng. Một số vấn đề thường gặp bao gồm:

*   **Hiện tượng mất cân bằng tín hiệu:** Khi truyền dài dòng bit giống nhau, tín hiệu có thể bị mất cân bằng, dẫn đến lỗi trong quá trình nhận tín hiệu.
*   **Hiệu ứng xuyên âm:** Tín hiệu từ các kênh truyền khác có thể lan truyền sang kênh truyền cần thiết, gây nhiễu và làm giảm chất lượng tín hiệu.
*   **Tín hiệu nhiễu:** Các nguồn nhiễu bên ngoài như sóng vô tuyến, sét, hoặc các thiết bị điện tử khác có thể gây nhiễu tín hiệu, làm giảm chất lượng truyền dẫn.

Việc lựa chọn phương pháp mã hóa bit phù hợp sẽ giúp giảm thiểu các vấn đề trên, nâng cao chất lượng tín hiệu và đảm bảo hiệu suất hoạt động của hệ thống truyền dẫn.

### Tiểu mục 1.3: Các yếu tố ảnh hưởng đến chất lượng tín hiệu

Ngoài phương pháp mã hóa bit, còn nhiều yếu tố khác cũng ảnh hưởng đến chất lượng tín hiệu trong hệ thống truyền dẫn:

*   **Độ dài đường truyền:** Đường truyền càng dài thì tín hiệu càng bị suy hao, dẫn đến chất lượng tín hiệu giảm dần.
*   **Môi trường truyền dẫn:** Môi trường truyền dẫn như cáp quang, cáp đồng, hoặc không khí đều có những đặc tính khác nhau, ảnh hưởng đến chất lượng tín hiệu.
*   **Thiết bị truyền dẫn:** Thiết bị truyền dẫn như bộ phát, bộ thu, bộ khuếch đại, bộ lọc, bộ điều chế, bộ giải điều chế, bộ mã hóa, bộ giải mã, bộ điều khiển, bộ giám sát, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều chỉnh, bộ điều khiển, bộ điều
