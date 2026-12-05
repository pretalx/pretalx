# V2-113 · `Organiser.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/models/organiser.py` (dòng 72–83)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_113_Organiser_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.slug` | P1: `""` / `None` (rỗng); P2: chuỗi chữ thường hợp lệ; P3: chuỗi có chữ hoa/hỗn hợp | — | không có biên số/độ dài/vòng lặp |
| `self._state.adding` | P1: `True` (tạo mới); P2: `False` (cập nhật bản ghi có `pk`) | — | không có biên (bool) |
| Trạng thái trùng `slug` trong CSDL | P1: không trùng (`exists() == False`) | P2: trùng với bản ghi khác (`exists() == True` → `ValidationError`) | không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-113-BB-01 | `slug`: P1 (`""`) | `org = Organiser(slug="")` | `org.clean()` | Trả về `None`, không truy vấn `Organiser.objects` | Đúng như kết quả mong đợi | Pass |
| V2-113-BB-02 | `slug`: P3 (`"MyOrg"`); `adding`: P1 (`True`); trùng: P1 (`False`) | `qs.exists()` trả về `False` | `org.clean()` | `org.slug == "myorg"`, không gọi `exclude`, không lỗi | Đúng như kết quả mong đợi | Pass |
| V2-113-BB-03 | `slug`: P3 (`"MyOrg"`); `adding`: P1 (`True`); trùng: P2 (`True`) | `qs.exists()` trả về `True` | `org.clean()` | `org.slug == "myorg"` và ném `ValidationError` chứa khóa `"slug"` | Đúng như kết quả mong đợi | Pass |
| V2-113-BB-04 | `slug`: P2 (`"existing"`); `adding`: P2 (`False`, `pk=10`); trùng: P1 (`False`) | `qs.exclude(pk=10).exists()` trả về `False` | `org.clean()` | Gọi `exclude(pk=10)`, không lỗi | Đúng như kết quả mong đợi | Pass |
| V2-113-BB-05 | `slug`: P2 (`"dup"`); `adding`: P2 (`False`, `pk=10`); trùng: P2 (`True`) | `qs.exclude(pk=10).exists()` trả về `True` | `org.clean()` | Gọi `exclude(pk=10)` và ném `ValidationError` chứa khóa `"slug"` | Đúng như kết quả mong đợi | Pass |
