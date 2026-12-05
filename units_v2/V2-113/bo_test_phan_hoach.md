# V2-113 · `Organiser.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/models/organiser.py` (dòng 72–83)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_113_Organiser_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.slug``, ``self._state.adding``, `Trạng thái trùng `slug` trong CSDL`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
