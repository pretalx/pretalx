# V2-299 · `TrustedPlainMailTextPlaceholder.render_sample` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 168–171)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`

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
