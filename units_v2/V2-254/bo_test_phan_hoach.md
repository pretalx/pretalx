# U185 · `LogMixin.delete` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 181–192)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U185_LogMixin_delete.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `skip_log`, `self.log_parent`, `self.log_prefix`, `log_kwargs`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| skip_log | P1: False | P2: True → không log | không có biên số – chỉ phân hoạch |
| self.log_parent | P1: đối tượng có log_action | P2: None; P3: đối tượng không có log_action | không có biên số – chỉ phân hoạch |
| self.log_prefix | P1: chuỗi | P2: None → không log | không có biên số – chỉ phân hoạch |
| log_kwargs | P1: None → {}; P2: dict → truyền vào log_action | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U185-BB-01 | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P1 | AnswerOption có log_parent=Question Q, log_prefix='pretalx.question.option'; mock Q.log_action | option.delete() | Bản ghi bị xoá; Q.log_action gọi 1 lần với ('pretalx.question.option.delete'); trả về tuple kết quả của Model.delete | Đúng như kết quả mong đợi | Pass |
| U185-BB-02 | skip_log: P1; self.log_parent: P1; self.log_prefix: P1; log_kwargs: P2 | như trên; user U | option.delete(log_kwargs={'person':U,'orga':True}) | Q.log_action('pretalx.question.option.delete', person=U, orga=True) | Đúng như kết quả mong đợi | Pass |
| U185-BB-03 | skip_log: P2 | như trên | option.delete(skip_log=True) | Xoá thành công; log_action không được gọi | Đúng như kết quả mong đợi | Pass |
| U185-BB-04 | self.log_parent: P2 | đối tượng có log_parent=None, log_prefix hợp lệ | obj.delete() | Xoá thành công; không tạo log | Đúng như kết quả mong đợi | Pass |
| U185-BB-05 | self.log_parent: P3 | log_parent là object không có log_action | obj.delete() | Xoá thành công; không gọi log; không AttributeError | Đúng như kết quả mong đợi | Pass |
| U185-BB-06 | self.log_prefix: P2 | log_prefix=None, parent hợp lệ | obj.delete() | Xoá thành công; parent.log_action không được gọi | Đúng như kết quả mong đợi | Pass |
