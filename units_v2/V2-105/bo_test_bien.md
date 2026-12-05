# V2-105 · `get_language_scores` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/update_translation_percentages.py` (dòng 14–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_105_get_language_scores.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``settings.LANGUAGES_INFORMATION``, ``po.translated_entries()` so với `pot_ids``, ``pot` (`total = len(pot_ids)`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``gettext_module.find(...)` (`mo_path`)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``settings.LANGUAGES_INFORMATION`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số ngôn ngữ: 0 (biên), 1, 2 (cận biên) | Xét biên mạnh (OFAT) |
| ``po.translated_entries()` so với `pot_ids`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số mục khớp: 0, 1, `total` | Xét biên mạnh (OFAT) |
| ``pot` (`total = len(pot_ids)`)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `total = 0` (biên lỗi), `total = 1` (cận biên hợp lệ) | Xét biên mạnh (OFAT) |
| ``gettext_module.find(...)` (`mo_path`)` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-105-BVA-01 | Biên | `len(LANGUAGES_INFORMATION) = 0` | `pot` có 2 mục; `LANGUAGES_INFORMATION={}` | `get_language_scores()` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-02 | Cận biên | `len(LANGUAGES_INFORMATION) = 1` | `pot` có 2 mục; `LANGUAGES_INFORMATION={"en": {}}` | `get_language_scores()` | Trả về `{"en": 100}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-03 | Cận biên | `len(LANGUAGES_INFORMATION) = 2` | `pot` có 2 mục; `LANGUAGES_INFORMATION={"en": {}, "de": {}}`, `de` không có `.mo` | `get_language_scores()` | Trả về `{"en": 100, "de": 0}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-04 | Biên | `translated = 0` (với `total = 2`) | `LANGUAGES_INFORMATION={"de": {}}`, `po.translated_entries()=[]` | `get_language_scores()` | Trả về `{"de": 0}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-05 | Cận biên | `translated = 1` (với `total = 2`) | `LANGUAGES_INFORMATION={"de": {}}`, 1/2 mục khớp `pot_ids` | `get_language_scores()` | Trả về `{"de": 50}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BVA-06 | Biên | `translated = total = 2` | `LANGUAGES_INFORMATION={"de": {}}`, 2/2 mục khớp `pot_ids` | `get_language_scores()` | Trả về `{"de": 100}` | Đúng như kết quả mong đợi | Pass |
