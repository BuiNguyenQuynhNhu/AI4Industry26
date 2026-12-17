<!-- PAGE 83 | SOURCE page_083.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Mục 2.1: Tỷ lệ lỗi còn lại

Tỷ lệ lỗi còn lại $R$ là thông số đặc trưng cho độ tin cậy dữ liệu của một hệ thống truyền thông, sau khi đã thực hiện các biện pháp bảo toàn (kể cả truyền lại trong trường hợp phát hiện ra lỗi). Tỷ lệ lỗi còn lại được tính bằng tỷ lệ giữa số bức điện còn bị lỗi không phát hiện được trên tổng số bức điện đã được truyền. Đương nhiên, giá trị này không những phụ thuộc vào tỷ lệ bit lỗi và phương pháp bảo toàn dữ liệu mà còn phụ thuộc vào chiều dài trung bình của các bức điện. Một bức điện càng dài thì xác suất lỗi càng lớn.

## Mục 2.2: Thời gian trung bình giữa hai lần lỗi

Tỷ lệ lỗi còn lại là một thông số tương đối khó hình dung, vì vậy trong thực tế người ta hay xét tới thời gian trung bình giữa hai lần lỗi $T_{MTBF}$ ($MTBF = Mean Time Between Failures$). Thông số này có liên quan chặt chẽ tới giá trị tỷ lệ lỗi còn lại:

$$T_{MTBF} = n/(v*R)$$

với $n$ là chiều dài bức điện tính bằng bit và $v$ là tốc độ truyền tính bằng bit/s. Giả sử một bức điện có chiều dài $n = 100$ bit được truyền liên tục với tốc độ 1200 bit/s, quan hệ giữa tỷ lệ bit lỗi và thời gian trung bình giữa hai lần lỗi sẽ được thể hiện như sau:

| R | T_MTF |
| :--- | :--- |
| $10^{-6}$ | 1 ngày |
| $10^{-10}$ | 26 năm |
| $10^{-14}$ | 260 000 năm |

## Mục 2.3: Khoảng cách Hamming (Hamming Distance, HD)

Khoảng cách Hamming (gọi theo nhà khoa học Mỹ R.W. Hamming) là thông số đặc trưng cho độ bền vững của một mã dữ liệu, hay nói khác chính là khả năng phát hiện lỗi của một phương pháp bảo toàn dữ liệu. HD có giá trị bằng số lượng bit lỗi tối thiểu mà không đảm bảo chắc
