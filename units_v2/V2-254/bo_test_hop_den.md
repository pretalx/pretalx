# Kiểm thử Hộp đen hợp nhất — V2-254 (`LogMixin.delete`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_254_LogMixin_delete.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Skip_log | P1: False | P2: True → không log |
| Self.log_parent | P1: đối tượng có log_action | P2: None; P3: đối tượng không có log_action |
| Self.log_prefix | P1: chuỗi | P2: None → không log |
| Log_kwargs | P1: None → {}; P2: dict → truyền vào log_action | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-254-BB-01` | Phân hoạch | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P1 | AnswerOption có log_parent=Question Q, log_prefix='pretalx.question.option'; mock Q.log_action | option.delete() | Bản ghi bị xoá; Q.log_action gọi 1 lần với ('pretalx.question.option.delete'); trả về tuple kết quả của Model.delete | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-02` | Phân hoạch | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P2 | như trên; user U | option.delete(log_kwargs={'person':U,'orga':True}) | Q.log_action('pretalx.question.option.delete', person=U, orga=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-03` | Phân hoạch | skip_log: P2 | như trên | option.delete(skip_log=True) | Xoá thành công; log_action không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-04` | Phân hoạch | self.log_parent: P2 | đối tượng có log_parent=None, log_prefix hợp lệ | obj.delete() | Xoá thành công; không tạo log | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-05` | Phân hoạch | self.log_parent: P3 | log_parent là object không có log_action | obj.delete() | Xoá thành công; không gọi log; không AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-254-BB-06` | Phân hoạch | self.log_prefix: P2 | log_prefix=None, parent hợp lệ | obj.delete() | Xoá thành công; parent.log_action không được gọi | Đúng như kết quả mong đợi | **Pass** |
