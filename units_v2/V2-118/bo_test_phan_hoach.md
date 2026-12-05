# V2-118 · `LanguageWidgetMixin.optgroups` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 68–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_118_LanguageWidgetMixin_optgroups.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.choices``, ``value``, ``attrs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.choices``, ``value``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.choices` | P1: rỗng `[]`; P2: chỉ gồm ngôn ngữ `official=True`; P3: chỉ gồm ngôn ngữ `official=False`/không có khóa `"official"`; P4: gồm cả `official=True` và `official=False` | P5: chứa mã ngôn ngữ không có trong `settings.LANGUAGES_INFORMATION` → `KeyError` | số phần tử `self.choices`: 0, 1, 2 |
| `value` | P1: chứa `str(option_value)` → `selected=True`; P2: không chứa `str(option_value)` (hoặc rỗng) → `selected=False` | — | số phần tử `value`: 0, 1, 2 |
| `attrs` | P1: `None`; P2: `dict` thuộc tính HTML truyền vào `create_option` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-118-BB-01 | self.choices: P1; value: P2; attrs: P1 | `LANGUAGES_INFORMATION` có `en`, `vi` | `optgroups(self, "locale", [])` với `choices=[]` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-02 | self.choices: P2; value: P1; attrs: P1 | `en` là `official=True` | `optgroups(self, "locale", ["en"])` với `choices=[("en", "English")]` | 1 nhóm official tại index `0`, option `"en"` có `selected=True` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-03 | self.choices: P3; value: P2; attrs: P1 | `vi` là `official=False` | `optgroups(self, "locale", [])` với `choices=[("vi", "Vietnamese")]` | 1 nhóm community tại index `0`, option `"vi"` có `selected=False` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-04 | self.choices: P4; value: P1+P2; attrs: P2 | `en` official, `vi` community | `optgroups(self, "locale", ["vi"], attrs={"class": "lang"})` với `choices=[("en", "English"), ("vi", "Vietnamese")]` | 2 nhóm: official (index `0`, `selected=False`) và community (index `1`, `selected=True`), truyền `attrs={"class": "lang"}` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-05 | self.choices: P5; value: P2; attrs: P1 | `"xx"` không có trong `LANGUAGES_INFORMATION` | `optgroups(self, "locale", [])` với `choices=[("xx", "Unknown")]` | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
