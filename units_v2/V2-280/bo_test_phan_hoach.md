# V2-280 · `OrgaCRUDView.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 823–826)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_280_OrgaCRUDView_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.event``, ``form` / `**kwargs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.event` | P1: có đối tượng sự kiện (truthy) → gán `form.instance.event = self.request.event` rồi gọi `super().form_valid`; P2: `None` (falsy) → bỏ qua gán `event`, gọi `super().form_valid` | không có | không có biên số – chỉ phân hoạch |
| `form` / `**kwargs` | P1: form hợp lệ có `instance` và có/không có `kwargs` → truyền nguyên vẹn tới `super().form_valid` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-280-BB-01 | `self.event`: P1; `form`/`kwargs`: P1 | `view.request.event = event_obj`, `form.instance.event = None`, stub `transaction.Atomic` và `super().form_valid` | `view.form_valid(form, extra=1)` | `form.instance.event is event_obj`; trả về kết quả `super().form_valid(form, extra=1)` | Đúng như kết quả mong đợi | Pass |
| V2-280-BB-02 | `self.event`: P2; `form`/`kwargs`: P1 | `view.request` không có `event` (`self.event = None`), `form.instance.event = "unchanged"`, stub `transaction.Atomic` và `super().form_valid` | `view.form_valid(form)` | `form.instance.event == "unchanged"` (không bị ghi đè); trả về kết quả `super().form_valid(form)` | Đúng như kết quả mong đợi | Pass |
