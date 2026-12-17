<!-- PAGE 87 | SOURCE page_087.png | ENGINE qwen_vl -->
# Chương 2: Cơ sở kỹ thuật

Tương tự như vậy, hai bit bị lỗi nằm khác hàng và khác cột sẽ phát hiện được và sửa được. Tuy nhiên, nếu hai bit bị lỗi lại nằm cùng một cột hay cùng một hàng, thì chúng chỉ có thể phát hiện nhưng không định vị được.

Trong trường hợp 3 bit bị đảo, bên nhận vẫn chắc chắn phát hiện được có lỗi. Tuy nhiên, một điều rất thú vị là ở đây bên nhận không khẳng định được số lỗi là 1 hay là 3. Xác định nhầm số lỗi ở đây là 1 sẽ dẫn đến nhầm lẫn tai hại khi tìm cách sửa bit lỗi. Lật lại vấn đề ở ví dụ một lỗi hoặc hai lỗi (khác hàng và khác cột) xét ở trên, rõ ràng bên nhận không có cách gì xác định được số lỗi một cách chính xác mà chỉ biết được số lỗi là chẵn hoặc lẻ. Tới tệ hơn nữa là khi chính các parity bit có thể bị lỗi. Như vậy có thể kết luận rằng ngay cả với phương pháp parity hai chiều này, bên nhận nếu có phát hiện ra lỗi cũng không có khả năng sửa lỗi một cách tin cậy.

[TABLE:p1_t1 | img:page_087.png]

Ta xét tiếp trường hợp 4 bit bị lỗi cùng nằm ở 2 hàng và 2 cột bất kỳ. Cách tính chẵn lẻ theo cả hai chiều đều không phát hiện được, tuy xác suất xảy ra tình huống này rất nhỏ. Vậy khoảng cách Hamming của mã dữ liệu thực hiện theo phương pháp này là 4.

[TABLE:p1_t2 | img:page_087.png]
