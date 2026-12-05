# V2-299 · `TrustedPlainMailTextPlaceholder.render_sample` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 168–171)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._sample``, ``event``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._sample` | P1: callable nhận `event` → gọi `self._sample(event)` và trả về kết quả; P2: giá trị không phải callable (ví dụ chuỗi tĩnh `"Sample text"`) → trả về trực tiếp `self._sample` | không có | không có biên số – chỉ phân hoạch |
| `event` | P1: đối tượng `Event` hợp lệ → được truyền làm đối số cho `self._sample(event)` khi `self._sample` là callable | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-299-BB-01 | self._sample: P1; event: P1 | `self._sample = lambda e: f"Event: {e.name}"` | `TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name="PyCon"))` | `"Event: PyCon"` | Đúng như kết quả mong đợi | Pass |
| V2-299-BB-02 | self._sample: P2; event: P1 | `self._sample = "Static sample"` | `TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name="PyCon"))` | `"Static sample"` | Đúng như kết quả mong đợi | Pass |
