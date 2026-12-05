# V2-118 · `LanguageWidgetMixin.optgroups` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 68–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_118_LanguageWidgetMixin_optgroups.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.choices``, ``value``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``attrs``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.choices`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `self.choices`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``value`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `value`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``attrs`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-118-BB-06 | Biên | số phần tử `self.choices`: 0 (min) | `LANGUAGES_INFORMATION` hợp lệ | `choices=[]`, `value=[]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-07 | Cận biên | số phần tử `self.choices`: 1 (min+1) | `en` official | `choices=[("en", "English")]`, `value=[]` | 1 nhóm chứa 1 option tại `index=0` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-08 | Cận biên | số phần tử `self.choices`: 2 (vòng lặp 2 lần) | `en`, `de` đều official | `choices=[("en", "English"), ("de", "German")]`, `value=["en", "de"]` | 1 nhóm official chứa 2 option (`index=0, 1`), cả hai `selected=True` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-09 | Biên | số phần tử `value`: 0 (min) | `en`, `vi` hợp lệ | `choices=[("en", "English"), ("vi", "Vietnamese")]`, `value=[]` | Không có option nào `selected=True` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-10 | Cận biên | số phần tử `value`: 1 (min+1) | `en`, `vi` hợp lệ | `choices=[("en", "English"), ("vi", "Vietnamese")]`, `value=["en"]` | Chỉ option `"en"` có `selected=True`, `"vi"` có `selected=False` | Đúng như kết quả mong đợi | Pass |
