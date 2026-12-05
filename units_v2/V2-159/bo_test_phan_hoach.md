# V2-159 · `TableSerializer.locale` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 73–79)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_159_TableSerializer_locale.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.options.get("locale")``, ``self.all_locales``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.options.get("locale")` | P1: thuộc `self.event.locales` (VD: `"de"`) → trả về `"de"`; P2: `None` (vắng mặt hoặc `None`); P3: `ALL_LOCALES` (`"__all__"`) | P4: mã ngôn ngữ không thuộc `self.event.locales` (VD: `"fr"`) → fallback về `self.event.locale` | không có biên số – chỉ phân hoạch |
| `self.all_locales` | P1: `True` → với P2/P3 trả về `None`; P2: `False` → với P2/P3 trả về `self.event.locale` | Không có | không có biên (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-159-BB-01 | `locale`: P1 (`"de"`); `all_locales`: P1 | `event.locales = ['en', 'de']`, `event.locale = 'en'` | `options = {'locale': 'de'}`, `all_locales = True` | `'de'` | Đúng như kết quả mong đợi | Pass |
| V2-159-BB-02 | `locale`: P2 (`None`); `all_locales`: P1 (`True`) | `event.locales = ['en', 'de']`, `event.locale = 'en'` | `options = {}`, `all_locales = True` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-159-BB-03 | `locale`: P3 (`ALL_LOCALES`); `all_locales`: P1 (`True`) | `event.locales = ['en', 'de']`, `event.locale = 'en'` | `options = {'locale': '__all__'}`, `all_locales = True` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-159-BB-04 | `locale`: P2 (`None`); `all_locales`: P2 (`False`) | `event.locales = ['en', 'de']`, `event.locale = 'en'` | `options = {}`, `all_locales = False` | `'en'` (`event.locale`) | Đúng như kết quả mong đợi | Pass |
| V2-159-BB-05 | `locale`: P3 (`ALL_LOCALES`); `all_locales`: P2 (`False`) | `event.locales = ['en', 'de']`, `event.locale = 'en'` | `options = {'locale': '__all__'}`, `all_locales = False` | `'en'` (`event.locale`) | Đúng như kết quả mong đợi | Pass |
| V2-159-BB-06 | `locale`: P4 (`"fr"` không hợp lệ); `all_locales`: P1 (`True`) | `event.locales = ['en', 'de']`, `event.locale = 'en'` | `options = {'locale': 'fr'}`, `all_locales = True` | `'en'` (`event.locale`) | Đúng như kết quả mong đợi | Pass |
