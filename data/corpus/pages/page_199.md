<!-- PAGE 199 | SOURCE page_199.png | ENGINE qwen_vl -->
```markdown
# Chương 4: Các hệ thống bus tiêu biểu

## 4.4 Chu trình yêu cầu - đáp ứng Modbus

### Hình 4.16: Chu trình yêu cầu - đáp ứng Modbus

![Hình 4.16: Chu trình yêu cầu - đáp ứng Modbus](page_184.png)

Thông báo đáp ứng cũng bao gồm các thành phần giống như thông báo yêu cầu. Địa chỉ ở đây là của chính trạm tổ đã thực hiện yêu cầu và gửi lại đáp ứng. Trong trường hợp bình thường, mã hàm được giữ nguyên như trong thông báo yêu cầu và dữ liệu chưa kết quả thực hiện hành động, ví dụ nội dung hoặc trạng thái các thanh ghi. Nếu xảy ra lỗi, mã hàm quay lại được sửa để chỉ thị đáp ứng là một thông báo lỗi, còn dữ liệu mô tả chi tiết lỗi đã xảy ra. Phần kiểm soát giúp trạm chủ xác định độ chính xác của nội dung thông báo nhận được.

### 4.4.2 Chế độ truyền

Khi thực hiện Modbus trên các mạng khác như Modbus Plus hoặc MAP, các thông báo Modbus được đưa vào các khung theo giao thức vận chuyển/liên kết dữ liệu cụ thể. Ví dụ, một lệnh yêu cầu đọc nội dung các thanh ghi có thể được thực hiện giữa hai bộ điều khiển ghép nối qua Mobus Plus.

Đối với các thiết bị ghép nối qua mạng Modbus chuẩn, có thể sử dụng một trong hai chế độ truyền là ASCII hoặc RTU. Người sử dụng lựa chọn chế độ theo ý muốn, cùng với các tham số truyền thông qua cổng nối tiếp

```latex
\begin{tabular}{|c|l|}
\hline
\textbf{Trạng thái} & \textbf{Mô tả} \\
\hline
\textbf{Đang chờ} & Trạm chủ đang chờ nhận thông báo từ trạm slave. \\
\hline
\textbf{Đang gửi} & Trạm chủ đang gửi thông báo yêu cầu đến trạm slave. \\
\hline
\textbf{Đang nhận} & Trạm chủ đang nhận thông báo đáp ứng từ trạm slave. \\
\hline
\end{tabular}
```

**Bảng 4.1: Trạng thái hoạt động của trạm chủ.**

```latex
\begin{tabular}{|c|l|}
\hline
\textbf{Trạng thái} & \textbf{Mô tả} \\
\hline
\textbf{Đang chờ} & Trạm chủ đang chờ nhận thông báo từ trạm slave. \\
\hline
\textbf{Đang gửi} & Trạm chủ đang gửi thông báo yêu cầu đến trạm slave. \\
\hline
\textbf{Đang nhận} & Trạm chủ đang nhận thông báo đáp ứng từ trạm slave. \\
\hline
\end{tabular}
```

**Bảng 4.1: Trạng thái hoạt động của trạm chủ.**
```latex
\begin{tabular}{|c|l|}
\hline
\textbf{Trạng thái} & \textbf{Mô tả} \\
\hline
\textbf{Đang chờ} & Trạm chủ đang chờ nhận thông báo từ trạm slave. \\
\hline
\textbf{Đang gửi} & Trạm chủ đang gửi thông báo yêu cầu đến trạm slave. \\
\hline
\textbf{Đang nhận} & Trạm chủ đang nhận thông báo đáp ứng từ trạm slave. \\
\hline
\end{tabular}
```

**Bảng 4.1: Trạng thái hoạt động của trạm chủ.**
```latex
\begin{tabular}{|c|l|}
\hline
\textbf{Trạng thái} & \textbf{Mô tả} \\
\hline
\textbf{Đang chờ} & Trạm chủ đang chờ nhận thông báo từ trạm slave. \\
\hline
\textbf{Đang gửi} & Trạm chủ đang gửi thông báo yêu cầu đến trạm slave. \\
\hline
\textbf{Đang nhận} & Trạm chủ đang nhận thông báo đáp ứng từ trạm slave. \\
\hline
\end{tabular}
```

**Bảng 4.1: Trạng thái hoạt động của trạm chủ.**
```latex
\begin{tabular}{|c|l|}
\hline
\textbf{Trạng thái} & \textbf{Mô tả} \\
\hline
\textbf{Đang chờ} & Trạm chủ đang chờ nhận thông báo từ trạm slave. \\
\hline
\textbf{Đang gửi} & Trạm chủ đang gửi thông báo yêu cầu đến
