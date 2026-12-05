# V2-250 · `get_language_from_user` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/locale.py` (dòng 41–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_250_get_language_from_user.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.user.is_authenticated``, ``request.user.locale` (khi `is_authenticated=True`)`, ``supported``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.user.is_authenticated` | P1: `True` → gọi `validate_language(request.user.locale, supported)`; P2: `False` → trả về `None` | không có | không có biên số – kiểu `bool` |
| `request.user.locale` (khi `is_authenticated=True`) | P1: mã ngôn ngữ thuộc `supported` → trả về mã ngôn ngữ; P2: mã ngôn ngữ không thuộc `supported` hoặc không hợp lệ → trả về `None` | không có | không có biên số – chỉ phân hoạch |
| `supported` | P1: tập không rỗng; P2: tập rỗng `[]` → trả về `None` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-250-BB-01 | `is_authenticated`: P1; `locale`: P1; `supported`: P1 | `request.user = SimpleNamespace(is_authenticated=True, locale="en")` | `get_language_from_user(request, ["en", "de"])` | `"en"` | Đúng như kết quả mong đợi | Pass |
| V2-250-BB-02 | `is_authenticated`: P1; `locale`: P2; `supported`: P1 | `request.user = SimpleNamespace(is_authenticated=True, locale="fr")` | `get_language_from_user(request, ["en", "de"])` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-250-BB-03 | `is_authenticated`: P1; `supported`: P2 | `request.user = SimpleNamespace(is_authenticated=True, locale="en")` | `get_language_from_user(request, [])` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-250-BB-04 | `is_authenticated`: P2 | `request.user = SimpleNamespace(is_authenticated=False, locale="en")` | `get_language_from_user(request, ["en", "de"])` | `None` | Đúng như kết quả mong đợi | Pass |
