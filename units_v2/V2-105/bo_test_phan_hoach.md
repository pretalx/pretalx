# V2-105 · `get_language_scores` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/update_translation_percentages.py` (dòng 14–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_105_get_language_scores.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``settings.LANGUAGES_INFORMATION``, ``po.translated_entries()` so với `pot_ids``, ``pot` (`total = len(pot_ids)`)`, ``gettext_module.find(...)` (`mo_path`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``settings.LANGUAGES_INFORMATION``, ``po.translated_entries()` so với `pot_ids``, ``pot` (`total = len(pot_ids)`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `settings.LANGUAGES_INFORMATION` | P1: rỗng `{}`; P2: chứa `"en"`; P3: chứa mã ngôn ngữ khác `"en"` | — | số ngôn ngữ: 0 (biên), 1, 2 (cận biên) |
| `gettext_module.find(...)` (`mo_path`) | P1: `None` (không có `.mo`); P2: có đường dẫn `.mo` | — | không có biên |
| `po.translated_entries()` so với `pot_ids` | P1: không có mục nào khớp `pot_ids` (0%); P2: khớp một phần (gồm cả entry thừa ngoài `pot_ids`); P3: khớp toàn bộ (100%) | — | số mục khớp: 0, 1, `total` |
| `pot` (`total = len(pot_ids)`) | P1: `total > 0` | P2: `total == 0` (với ngôn ngữ có `.mo` → `ZeroDivisionError`) | `total = 0` (biên lỗi), `total = 1` (cận biên hợp lệ) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-105-BB-01 | `LANGUAGES_INFORMATION`: P1 (`{}`) | `pot` có 2 mục | `get_language_scores()` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BB-02 | `LANGUAGES_INFORMATION`: P2 (`{"en": {}}`) | `pot` có 2 mục | `get_language_scores()` | Trả về `{"en": 100}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BB-03 | `LANGUAGES_INFORMATION`: P3 (`{"de": {}}`); `mo_path`: P1 (`None`) | `gettext_module.find` trả về `None` | `get_language_scores()` | Trả về `{"de": 0}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BB-04 | `LANGUAGES_INFORMATION`: P3 (`{"fr": {}}`); `mo_path`: P2; `po`: P2 (khớp 1/2 + 1 entry thừa ngoài `pot_ids`) | `pot` có 2 mục; `po` có 1 mục khớp và 1 mục ngoài `pot_ids` | `get_language_scores()` | Trả về `{"fr": 50}` (bỏ qua entry không thuộc `pot_ids`) | Đúng như kết quả mong đợi | Pass |
| V2-105-BB-05 | `LANGUAGES_INFORMATION`: P3 (`{"vi": {}}`); `mo_path`: P2; `po`: P3 (khớp 100%) | `pot` có 2 mục; `po` dịch đủ cả 2 | `get_language_scores()` | Trả về `{"vi": 100}` | Đúng như kết quả mong đợi | Pass |
| V2-105-BB-06 | `pot`: P2 (`total == 0`, không hợp lệ khi có `.mo`) | `pot=[]`, `LANGUAGES_INFORMATION={"de": {}}`, `mo_path` tồn tại | `get_language_scores()` | Ném `ZeroDivisionError` | Đúng như kết quả mong đợi | Pass |
