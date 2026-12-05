# Bộ kiểm thử Hộp đen hợp nhất — V2-105 (`get_language_scores`)

- **File nguồn:** `src/pretalx/common/management/commands/update_translation_percentages.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_105_get_language_scores.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `settings.LANGUAGES_INFORMATION` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số ngôn ngữ: 0 (biên), 1, 2 (cận biên).
  - `po.translated_entries() so với pot_ids` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số mục khớp: 0, 1, total.
  - `pot (total = len(pot_ids))` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: total = 0 (biên lỗi), total = 1 (cận biên hợp lệ).
  - ``po.translated_entries()` so với `pot_ids`` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số mục khớp: 0, 1, `total`.
  - ``pot` (`total = len(pot_ids)`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `total = 0` (biên lỗi), `total = 1` (cận biên hợp lệ).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `gettext_module.find(...) (mo_path)`, ``gettext_module.find(...)` (`mo_path`)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `settings.LANGUAGES_INFORMATION` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng {}; P2: chứa "en"; P3: chứa mã ngôn ngữ khác "en" | — | số ngôn ngữ: 0 (biên), 1, 2 (cận biên) |
| `gettext_module.find(...) (mo_path)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: None (không có .mo); P2: có đường dẫn .mo | — | không có biên |
| `po.translated_entries() so với pot_ids` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không có mục nào khớp pot_ids (0%); P2: khớp một phần (gồm cả entry thừa ngoài pot_ids); P3: khớp toàn bộ (100%) | — | số mục khớp: 0, 1, total |
| `pot (total = len(pot_ids))` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: total > 0 | P2: total == 0 (với ngôn ngữ có .mo → ZeroDivisionError) | total = 0 (biên lỗi), total = 1 (cận biên hợp lệ) |
| ``po.translated_entries()` so với `pot_ids`` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số mục khớp: 0, 1, `total` |
| ``pot` (`total = len(pot_ids)`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `total = 0` (biên lỗi), `total = 1` (cận biên hợp lệ) |
| ``gettext_module.find(...)` (`mo_path`)` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-105-BB-01` | Phân hoạch | LANGUAGES_INFORMATION: P1 ({}) | pot có 2 mục | get_language_scores() | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-02` | Phân hoạch | LANGUAGES_INFORMATION: P2 ({'en': {}}) | pot có 2 mục | get_language_scores() | Trả về {'en': 100} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-03` | Phân hoạch | LANGUAGES_INFORMATION: P3 ({'de': {}}); mo_path: P1 (None) | gettext_module.find trả về None | get_language_scores() | Trả về {'de': 0} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-04` | Phân hoạch | LANGUAGES_INFORMATION: P3 ({'fr': {}}); mo_path: P2; po: P2 (khớp 1/2 + 1 entry thừa) | pot có 2 mục; po có 1 mục khớp và 1 mục ngoài pot_ids | get_language_scores() | Trả về {'fr': 50} (bỏ qua entry không thuộc pot_ids) | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-05` | Phân hoạch | LANGUAGES_INFORMATION: P3 ({'vi': {}}); mo_path: P2; po: P3 (khớp 100%) | pot có 2 mục; po dịch đủ cả 2 | get_language_scores() | Trả về {'vi': 100} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BB-06` | Phân hoạch | pot: P2 (total == 0 với ngôn ngữ có .mo) | pot=[], LANGUAGES_INFORMATION={'de': {}}, mo_path tồn tại | get_language_scores() | Ném ZeroDivisionError | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-01` | Biên | len(LANGUAGES_INFORMATION) = 0 | pot có 2 mục; LANGUAGES_INFORMATION={} | get_language_scores() | Trả về {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-02` | Cận biên | len(LANGUAGES_INFORMATION) = 1 | pot có 2 mục; LANGUAGES_INFORMATION={'en': {}} | get_language_scores() | Trả về {'en': 100} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-03` | Cận biên | len(LANGUAGES_INFORMATION) = 2 | pot có 2 mục; LANGUAGES_INFORMATION={'en': {}, 'de': {}}, de không có .mo | get_language_scores() | Trả về {'en': 100, 'de': 0} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-04` | Biên | translated = 0 (với total = 2) | LANGUAGES_INFORMATION={'de': {}}, po.translated_entries()=[] | get_language_scores() | Trả về {'de': 0} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-05` | Cận biên | translated = 1 (với total = 2) | LANGUAGES_INFORMATION={'de': {}}, 1/2 mục khớp pot_ids | get_language_scores() | Trả về {'de': 50} | Đúng như kết quả mong đợi | **Pass** |
| `V2-105-BVA-06` | Biên | translated = total = 2 | LANGUAGES_INFORMATION={'de': {}}, 2/2 mục khớp pot_ids | get_language_scores() | Trả về {'de': 100} | Đúng như kết quả mong đợi | **Pass** |
