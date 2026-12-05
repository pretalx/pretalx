# V2-060 · `FormSignalMixin.extra_forms` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 76–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_060_FormSignalMixin_extra_forms.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``signal.send_robust(...)` responses`, ``self.extra_forms_signal``, ``self.request``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``signal.send_robust(...)` responses`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.extra_forms_signal` | P1: `None` / `""` → trả về `[]`; P2: đường dẫn signal hợp lệ | — | không có biên |
| `self.request` | P1: có `request.event`; P2: không có `request.event` (`sender=None`) | — | không có biên |
| `signal.send_robust(...)` responses | P1: `response` là `list` các form → `extend`; P2: `response` là đối tượng form đơn truthy → `append`; P3: `response` là `None`/falsy → bỏ qua; P4: `response` là `Exception` → bỏ qua | — | số phần tử `responses` (0, 1, 2); độ dài `response` khi là `list` (0, 1, 2) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-060-BB-01 | signal: P1 | `extra_forms_signal=None` | `view.extra_forms` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-02 | signal: P2; request: P1; response: P1 | `send_robust` trả về `[(r1, ["f1", "f2"])]` | `view.extra_forms` | Trả về `["f1", "f2"]`, `sender=request.event` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-03 | signal: P2; request: P2; response: P2 | `request` không có `event`; `send_robust` trả về `[(r1, "single_form")]` | `view.extra_forms` | Trả về `["single_form"]`, `sender=None` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-04 | signal: P2; response: P3 | `send_robust` trả về `[(r1, None)]` | `view.extra_forms` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-05 | signal: P2; response: P4 | `send_robust` trả về `[(r1, RuntimeError("boom")), (r2, "ok_form")]` | `view.extra_forms` | Bỏ qua `RuntimeError`, trả về `["ok_form"]` | Đúng như kết quả mong đợi | Pass |
