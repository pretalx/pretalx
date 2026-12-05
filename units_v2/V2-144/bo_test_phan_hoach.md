# V2-144 · `PretalxExceptionReporter.user` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/exceptions.py` (dòng 58–64)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_144_PretalxExceptionReporter_user.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request` / `self.request.user` | P1: `request=None` hoặc không có thuộc tính `user` hoặc `user=None` → `""`; P2: `user` ẩn danh (`is_anonymous=True`) → `"an anonymous user"`; P3: `user` đã đăng nhập (`is_anonymous=False`, có `name`, `email`) → `"{name} <{email}>"` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-144-BB-01 | `self.request`: P1 (`request=None`) | `reporter.request = None` | `reporter.user` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-144-BB-02 | `self.request`: P1 (`request` không có thuộc tính `user`) | `reporter.request = SimpleNamespace()` | `reporter.user` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-144-BB-03 | `self.request`: P1 (`request.user=None`) | `reporter.request = SimpleNamespace(user=None)` | `reporter.user` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-144-BB-04 | `self.request`: P2 (`is_anonymous=True`) | `reporter.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True))` | `reporter.user` | `"an anonymous user"` | Đúng như kết quả mong đợi | Pass |
| V2-144-BB-05 | `self.request`: P3 (`is_anonymous=False`) | `reporter.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=False, name="Alice", email="alice@example.com"))` | `reporter.user` | `"Alice <alice@example.com>"` | Đúng như kết quả mong đợi | Pass |
