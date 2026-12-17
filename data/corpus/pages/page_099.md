<!-- PAGE 99 | SOURCE page_099.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

## Mục 2.3: Các thông số quan trọng trong phương thức truyền dẫn chênh lệch đối xứng

### Tiểu mục 2.3.1: Điện áp chênh lệch đầu ra ($V_{OD}$) và điện áp lệch ($V_{OS}$)

**Hình 2.32:** Điện áp chênh lệch đầu ra $V_{OD}$ và điện áp lệch $V_{OS}$

```markdown
| Tham số | Ký hiệu | Mô tả | Đơn vị | Ghi chú |
| :--- | :---: | :--- | :---: | :--- |
| Điện áp chênh lệch đầu ra | $V_{OD}$ | Hiệu thế giữa hai dây A và B tại đầu ra của bộ kích thích. | V | Theo chuẩn quy định thì $V_{OD}$ tối thiểu phải đạt 1.5V tại đầu ra của bộ kích thích. |
| Điện áp lệch | $V_{OS}$ | Điện áp chênh lệch giữa điểm giữa của tài đầu ra so với đất của bộ kích thích. | mV | Được xác định bởi $V_{OS} = \frac{V_A - V_B}{2}$. |
| Điện áp chế độ chung | $V_{CM}$ | Giá trị trung bình của điện áp hai dây A và B. | V | Tính như sau: $V_{CM} = \frac{V_A + V_B}{2}$. |
| Điện áp chênh lệch đất | $V_{GPD}$ | Chênh lệch điện thế giữa các điểm nối đất C và C'. | V | |
```

### Tiểu mục 2.3.2: Điện áp chế độ chung ($V_{CM}$) và điện áp chênh lệch đất ($V_{GPD}$)

**Hình 2.33:** Điện áp chế độ chung $V_{CM}$ và chênh lệch điện áp đất $V_{GPD}$

```markdown
| Thành phần | Ký hiệu | Mô tả | Đơn vị | Ghi chú |
| :--- | :---: | :--- | :---: | :--- |
| Điện áp chế độ chung | $V_{CM}$ | Giá trị trung bình của điện áp hai dây A và B. | V | Công thức tính: $$V_{CM} = V_{OS} + V_{NOISE} + V_{GPD}$$ |
| Điện áp lệch | $V_{OS}$ | Chênh lệch từ điểm giữa của tài đầu ra so với đất. | mV | Là thành phần cố định của bộ kích thích. |
| Nhiễu | $V_{NOISE}$ | Tín hiệu nhiễu cộng vào đường truyền. | V | Phụ thuộc vào môi trường và thiết bị. |
| Chênh lệch đất | $V_{GPD}$ | Chênh lệch điện thế giữa các điểm nối đất C và C'. | V | Có thể gây sai lệch do nhiều nguyên nhân. |
```

Bốn thông số sau đây chiếm vai trò quan trọng trong phương thức truyền dẫn chênh lệch đối xứng, như được minh họa trên Hình 2.32 và Hình 2.33:

*   **$V_{OD}$**: Điện áp chênh lệch đầu ra của bộ kích thích qua trở đầu cuối (giữa hai dây A và B), còn được gọi là điện áp đầu cuối (*termination voltage*) $V_T$. $V_{OD}$ không phụ thuộc vào điện áp của đất. Theo chuẩn qui định thì $V_{OD}$ tối thiểu phải đạt 1.5V tại đầu ra của bộ kích thích. dọc theo đường dây dài, điện áp này sẽ bị suy giảm bởi điện trở DC hoặc bị sai lệch do nhiễu, tuy nhiên bộ thu chỉ cần mức 200mV để có thể xác định trạng thái logic của tín hiệu.

*   **$V_{OS}$**: Điện áp dịch của bộ kích thích (*driver's offset voltage*), còn được gọi là điện áp chế độ chung đầu ra $V_{OC}$ (*output common mode voltage*). Nó được xác định bằng chênh lệch từ điểm giữa của tài đầu ra so sánh với đất của bộ kích thích. $V_{OC}$ liên quan trực tiếp tới điện áp chế độ chung $V_{CM}$ (*common mode voltage*).

*   **$V_{CM}$**: Điện áp chế độ chung, được tính bằng giá trị trung bình của điện áp hai dây, tức là $V_A$ và $V_B$, có kể tới nhiễu và chênh lệch điện áp đất. $V_{CM}$ cũng được tính như sau:

    $$V_{CM} = V_{OS} + V_{NOISE} + V_{GPD}$$
