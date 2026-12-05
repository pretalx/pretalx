# Bộ kiểm thử Hộp đen hợp nhất — V2-254 (`LogMixin.delete`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_254_LogMixin_delete.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `skip_log`, `self.log_parent`, `self.log_prefix`, `log_kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `skip_log` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False | P2: True → không log | không có biên số – chỉ phân hoạch |
| `self.log_parent` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng có log_action | P2: None; P3: đối tượng không có log_action | không có biên số – chỉ phân hoạch |
| `self.log_prefix` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi | P2: None → không log | không có biên số – chỉ phân hoạch |
| `log_kwargs` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → {}; P2: dict → truyền vào log_action | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U185-BB-01` | Phân hoạch | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P1 | AnswerOption có log_parent=Question Q, log_prefix='pretalx.question.option'; mock Q.log_action | option.delete() | Bản ghi bị xoá; Q.log_action gọi 1 lần với ('pretalx.question.option.delete'); trả về tuple kết quả của Model.delete | Đúng như kết quả mong đợi | **Pass** |
| `U185-BB-02` | Phân hoạch | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P2 | như trên; user U | option.delete(log_kwargs={'person':U,'orga':True}) | Q.log_action('pretalx.question.option.delete', person=U, orga=True) | Đúng như kết quả mong đợi | **Pass** |
| `U185-BB-03` | Phân hoạch | skip_log: P2 | như trên | option.delete(skip_log=True) | Xoá thành công; log_action không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U185-BB-04` | Phân hoạch | self.log_parent: P2 | đối tượng có log_parent=None, log_prefix hợp lệ | obj.delete() | Xoá thành công; không tạo log | Đúng như kết quả mong đợi | **Pass** |
| `U185-BB-05` | Phân hoạch | self.log_parent: P3 | log_parent là object không có log_action | obj.delete() | Xoá thành công; không gọi log; không AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `U185-BB-06` | Phân hoạch | self.log_prefix: P2 | log_prefix=None, parent hợp lệ | obj.delete() | Xoá thành công; parent.log_action không được gọi | Đúng như kết quả mong đợi | **Pass** |
