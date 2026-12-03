# Phân tích và thiết kế: kế hoạch tiết kiệm góp tăng dần

## 1. Input / Output

### Các trường hợp cần chú ý

**Trường hợp 1: Đã đủ mục tiêu từ đầu**

Ví dụ: `balance = 6000000`, `goal = 5000000`.

Số dư hiện tại đã vượt mục tiêu nên không cần góp thêm. Kết quả là `[]`, số tháng cần góp bằng 0.

**Trường hợp 2: Có tháng nghỉ góp**

Ví dụ: `monthly = -200000`, `step = 100000`.

Ba tháng đầu có mức góp lần lượt là -200.000đ, -100.000đ và 0đ. Cả ba tháng đều không góp tiền nhưng vẫn được tính vào thời gian tiết kiệm.

**Trường hợp 3: Không bao giờ đạt mục tiêu**

Ví dụ: `monthly = 0`, `step = 0`.

Mỗi tháng đều không góp thêm tiền. Nếu số dư ban đầu chưa đủ mục tiêu thì sau 600 tháng vẫn không đạt.

**Trường hợp 4: Giới hạn 600 tháng**

- Đạt mục tiêu đúng tháng 600 vẫn được chấp nhận.
- Nếu hết tháng 600 mà chưa đạt thì trả về `None`.
- Không được chạy tiếp đến tháng 601.

**Trường hợp 5: Dữ liệu không hợp lệ**

- `goal <= 0`: mục tiêu phải lớn hơn 0.
- `balance < 0`: số dư không được âm.

Các trường hợp trên được xử lý trước khi tính lịch.

---

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

### Ba câu hỏi kiểm tra theo Lesson 01

**Câu hỏi 1: Trường hợp cơ sở là gì?**

Vì em không sử dụng đệ quy nên không có trường hợp cơ sở theo nghĩa của hàm đệ quy.

Tuy nhiên, trong `savings_schedule`, có các điều kiện dừng tương ứng:

- Dữ liệu không hợp lệ: trả về `None`.
- Số dư đã đạt mục tiêu: trả về `[]`.
- Đạt mục tiêu trong quá trình chạy: trả về danh sách lịch.
- Hết 600 tháng chưa đạt: trả về `None`.

**Câu hỏi 2: Phần ghép là gì?**

Trong mỗi vòng lặp, chương trình thực hiện các công việc:

1. Tính mức góp của tháng hiện tại.
2. Kiểm tra mức góp có dương hay không.
3. Nếu dương thì cộng vào số dư.
4. Lưu tháng và số dư cuối tháng vào danh sách.
5. Kiểm tra đã đạt mục tiêu chưa.

**Câu hỏi 3: Mỗi lời gọi có tiến về cơ sở không?**

Không có lời gọi đệ quy trong cách triển khai này. Thay vào đó, biến `month` tăng dần từ 1 đến 600. Vì vậy vòng lặp chắc chắn kết thúc, kể cả khi người dùng góp 0đ mãi mãi.

### Vì sao không dùng đệ quy cho các hàm?

- `savings_schedule`: Có thể mô phỏng từng tháng bằng đệ quy, nhưng phải lưu lại các kết quả của từng tháng. Nếu giới hạn là 600 tháng thì call stack có thể phải chứa khoảng 601 lời gọi, dễ gặp giới hạn đệ quy của Python.
- `months_needed`: Chỉ cần lấy số phần tử của danh sách lịch bằng `len()`, không cần gọi đệ quy.
- `plan_message`: Chỉ xử lý và định dạng kết quả đã có, không có công việc nào cần đệ quy.

Theo em, dùng vòng lặp trong bài này dễ đọc, dễ kiểm tra và phù hợp hơn với yêu cầu giới hạn số tháng.

---

## 3. Đệ quy hay vòng lặp cho savings_schedule; giới hạn 600 tháng

Nếu viết `savings_schedule` bằng đệ quy theo tháng, có thể xây dựng các trường hợp cơ sở như sau:

**Trường hợp cơ sở 1: Dữ liệu không hợp lệ**

Nếu `goal <= 0` hoặc `balance < 0` thì trả về `None`.

**Trường hợp cơ sở 2: Đã đạt mục tiêu**

Nếu `balance >= goal` thì trả về danh sách rỗng `[]`.

**Trường hợp cơ sở 3: Đã xử lý đủ 600 tháng**

Nếu đã xử lý 600 tháng mà số dư vẫn nhỏ hơn mục tiêu thì trả về `None`.

**Trường hợp đệ quy:**

Nếu chưa đạt mục tiêu và chưa hết 600 tháng:

- Tính mức góp tháng tiếp theo.
- Cập nhật số dư nếu mức góp dương.
- Tạo tuple chứa tháng và số dư.
- Gọi lại hàm với số tháng đã xử lý tăng thêm 1.
- Kết hợp kết quả tháng hiện tại với lịch của các tháng tiếp theo.

Tham số tiến về cơ sở là số tháng đã xử lý. Mỗi lần gọi đệ quy phải tăng biến này lên 1. Khi đạt mục tiêu hoặc số tháng đạt 600 thì dừng.

**Độ sâu call stack lớn nhất:**

Nếu tính cả lời gọi ban đầu, trong trường hợp chưa đạt mục tiêu sau 600 tháng, độ sâu có thể lên đến khoảng 601 lời gọi.

### Ảnh hưởng của giới hạn 600 tháng

Python có giới hạn độ sâu đệ quy mặc định, thường khoảng 1.000 mức gọi. Vì vậy đệ quy 600 tháng có thể chạy được trong một số môi trường, nhưng vẫn khá gần giới hạn và còn phụ thuộc vào các lời gọi hàm khác trong chương trình.

Nếu sau này nâng giới hạn kế hoạch lên 5.000 tháng thì dùng đệ quy càng không phù hợp. Tăng giới hạn đệ quy không phải giải pháp tốt vì có thể làm tăng nguy cơ tràn ngăn xếp.

**Kết luận:** Em chọn vòng lặp `for` cho `savings_schedule`. Vòng lặp xử lý được 600 tháng mà không cần tăng giới hạn đệ quy, không phải quản lý call stack và cũng dễ kiểm soát điều kiện dừng hơn.

---

## 4. Chạy tay bẫy 2

Dữ liệu đầu vào:

- Số dư ban đầu: 0đ.
- Mục tiêu: 3.000.000đ.
- Mức góp tháng đầu: -200.000đ.
- Mức tăng mỗi tháng: 100.000đ.

Công thức:

`Mức góp = -200000 + (tháng - 1) * 100000`

| Tháng |   Mức góp | Có góp? |    Số dư |
| ----- | --------: | ------- | -------: |
| 1     | -200.000đ | Không   |       0đ |
| 2     | -100.000đ | Không   |       0đ |
| 3     |        0đ | Không   |       0đ |
| 4     |  100.000đ | Có      | 100.000đ |

### Giải thích kết quả

- Tháng 1: Mức góp âm nên không cộng tiền.
- Tháng 2: Mức góp vẫn âm nên số dư không thay đổi.
- Tháng 3: Mức góp bằng 0 nên vẫn không góp.
- Tháng 4: Mức góp đạt 100.000đ, lớn hơn 0 nên được cộng vào số dư.

Sau bốn tháng, số dư là 100.000đ. Chương trình tiếp tục tính các tháng tiếp theo và đạt mục tiêu ở tháng 11 với số dư 3.600.000đ.

Qua ví dụ này, em nhận thấy tháng không góp tiền vẫn phải được tính vào thời gian tiết kiệm. Nếu bỏ qua những tháng này thì số tháng cần góp sẽ bị tính sai.

---

## 5. Độ phức tạp

Gọi `m` là số tháng cần xử lý, với `m <= 600`.

| Hàm                | Thời gian                                                                       | Bộ nhớ                                                   |
| ------------------ | ------------------------------------------------------------------------------- | -------------------------------------------------------- |
| `savings_schedule` | O(m) - Mỗi tháng thực hiện một số phép tính và kiểm tra cố định                 | O(m) - Lưu tối đa m tuple trong danh sách                |
| `months_needed`    | O(m) - Gọi `savings_schedule` một lần, sau đó lấy `len()` có độ phức tạp O(1)   | O(m) - Danh sách lịch được tạo từ hàm `savings_schedule` |
| `plan_message`     | O(m) - Gọi `savings_schedule` một lần, các thao tác còn lại có độ phức tạp O(1) | O(m) - Lưu danh sách lịch trong quá trình xử lý          |

### Nhận xét

Cả ba hàm đều có thời gian chạy tuyến tính theo số tháng cần xử lý. Do giới hạn tối đa là 600 tháng nên số vòng lặp được kiểm soát.

Về bộ nhớ, danh sách lịch là phần chiếm bộ nhớ chính vì phải lưu số dư của từng tháng. Chương trình sử dụng vòng lặp nên không phát sinh bộ nhớ call stack do đệ quy.

---

# Nghiên cứu mở rộng

## 6. Tìm hiểu giới hạn độ sâu đệ quy

### 6.1. `sys.getrecursionlimit()` là gì?

Đây là hàm trong thư viện `sys`, dùng để xem giới hạn độ sâu đệ quy hiện tại của Python.

Ví dụ:

```python
import sys

print(sys.getrecursionlimit())
```

Trên nhiều bản cài đặt Python, kết quả mặc định thường là 1.000. Tuy nhiên, giá trị thực tế phụ thuộc vào môi trường và phiên bản Python.

Giới hạn này giúp ngăn chương trình gọi hàm lồng nhau quá sâu, gây tiêu tốn tài nguyên ngăn xếp và có nguy cơ làm hỏng chương trình hoặc tiến trình Python.

### 6.2. `sys.setrecursionlimit()` là gì?

Đây là hàm dùng để thay đổi giới hạn độ sâu đệ quy.

Ví dụ:

```python
import sys

sys.setrecursionlimit(5000)

print(sys.getrecursionlimit())
```

Sau khi thực hiện, giới hạn được đặt thành 5.000.

Tuy nhiên, không nên tùy tiện đặt giới hạn quá cao. Giới hạn đệ quy không phải là lượng bộ nhớ được cấp phát an toàn cho chương trình. Nếu độ sâu thực tế vượt quá khả năng của ngăn xếp hệ thống, chương trình có thể gặp lỗi nghiêm trọng, thậm chí tiến trình Python bị dừng đột ngột thay vì luôn có cơ hội báo `RecursionError`.

Vì vậy, tăng giới hạn chỉ để làm cho một thuật toán đệ quy chạy sâu hơn không phải lúc nào cũng là cách giải quyết tốt.

## 6.3. Thực nghiệm bằng file nghien_cuu.py

Em sử dụng một hàm đệ quy đơn giản để kiểm tra độ sâu lớn nhất có thể chạy được trong môi trường Python hiện tại.

Cần phân biệt:

- Giới hạn đệ quy do Python thiết lập.
- Độ sâu thực tế chạy được trong môi trường máy tính.

Hai giá trị này không nhất thiết bằng nhau vì còn phụ thuộc vào cách gọi hàm, các hàm khác trên call stack và tài nguyên hệ thống.

Kết quả cần ghi sau khi chạy file `nghien_cuu.py`:

| Giới hạn | Độ sâu chạy được        |
| -------- | ----------------------- |
| Mặc định | Ghi kết quả thực nghiệm |
| 5.000    | Ghi kết quả thực nghiệm |

**Phiên bản Python:** Ghi kết quả từ `sys.version`.

Lưu ý: Độ sâu thực tế phải được đo trên máy đang thực hiện bài tập. Không nên tự điền một con số ước lượng vì kết quả có thể khác nhau giữa các môi trường.

## 6.4. Đề xuất khi nâng giới hạn kế hoạch lên 5.000 tháng

Nếu sản phẩm tăng giới hạn từ 600 lên 5.000 tháng, em đề xuất tiếp tục sử dụng vòng lặp cho `savings_schedule`, không chuyển sang đệ quy và không cần tăng `sys.setrecursionlimit()`.

Lý do:

1. Vòng lặp không làm tăng độ sâu call stack theo số tháng.
2. Có thể xử lý 5.000 tháng mà không gặp giới hạn đệ quy thông thường.
3. Dễ kiểm soát số tháng tối đa và điều kiện dừng.
4. Vẫn lưu được lịch số dư từng tháng để hai hàm còn lại sử dụng.
5. Việc tăng giới hạn kế hoạch chỉ cần điều chỉnh `LIMIT_MONTHS` thành 5000.

Em cho rằng đây là lựa chọn phù hợp hơn vì bài toán chỉ cần xử lý tuần tự từng tháng, không có yêu cầu bắt buộc phải sử dụng đệ quy.

## 6.5. Nguồn đã đọc
