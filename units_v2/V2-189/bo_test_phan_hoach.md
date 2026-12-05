# V2-189 · `UserEventPreferences.clear` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/preferences.py` (dòng 111–123)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_189_UserEventPreferences_clear.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``path` (trạng thái `(parent, key)` từ `self._retrieve_parent(path, create=False)`)`, ``commit``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `path` (trạng thái `(parent, key)` từ `self._retrieve_parent(path, create=False)`) | P1: `parent` là `dict` chứa `key` → xóa `key` khỏi `parent`; P2: `parent` là `dict` không chứa `key` → giữ nguyên `parent` | P3: `parent` không phải `dict` (`None` / giá trị vô hướng) → bỏ qua âm thầm | không có biên số – chỉ phân hoạch |
| `commit` | P1: `False` (mặc định) → không gọi `self.save()`; P2: `True` → gọi `self.save()` | không có | không có biên (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-189-BB-01 | `path`: P1; `commit`: P1 | `parent = {"theme": "dark", "lang": "en"}`, `_retrieve_parent` trả về `(parent, "theme")` | `clear("ui.theme", commit=False)` | `"theme"` bị xóa khỏi `parent`, `"lang"` giữ nguyên, không gọi `save()`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-189-BB-02 | `path`: P1; `commit`: P2 | `parent = {"theme": "dark"}`, `_retrieve_parent` trả về `(parent, "theme")` | `clear("ui.theme", commit=True)` | `"theme"` bị xóa khỏi `parent`, gọi `save()` đúng 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-189-BB-03 | `path`: P2; `commit`: P1 | `parent = {"lang": "en"}`, `_retrieve_parent` trả về `(parent, "missing")` | `clear("ui.missing")` | `parent` giữ nguyên `{"lang": "en"}`, không gọi `save()`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-189-BB-04 | `path`: P3; `commit`: P1 | `_retrieve_parent` trả về `(None, "x")` | `clear("invalid.path.x", commit=False)` | Không ném lỗi, không gọi `save()`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-189-BB-05 | `path`: P3; `commit`: P2 | `_retrieve_parent` trả về `("not-a-dict", "x")` | `clear("scalar.x", commit=True)` | Không ném lỗi, gọi `save()` đúng 1 lần, trả về `None` | Đúng như kết quả mong đợi | Pass |
