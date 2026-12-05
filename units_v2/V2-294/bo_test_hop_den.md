# Bộ kiểm thử Hộp đen hợp nhất — V2-294 (`validate_event_slug_permitted`)

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_294_validate_event_slug_permitted.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `value` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài chuỗi quanh slug ngắn nhất bị cấm `"p"` (độ dài 1): `""` (0), `"p"` (1, cấm), `"a"` (1, hợp lệ), `"pp"` (2).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: chuỗi có value.lower() không nằm trong danh sách forbidden (ví dụ 'pycon2026', 'api-v2') → hợp lệ (None) | P2: chuỗi chữ thường nằm trong forbidden (ví dụ 'orga', '404') → ValidationError (code='invalid'); P3: chuỗi chữ hoa/hỗn hợp có value.lower() nằm trong forbidden (ví dụ 'ORGA', 'Api') → ValidationError giữ nguyên value trong thông báo | độ dài chuỗi quanh slug ngắn nhất bị cấm `"p"` (độ dài 1): `""` (0), `"p"` (1, cấm), `"a"` (1, hợp lệ), `"pp"` (2) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-294-BB-01` | Phân hoạch | value: P1 | không có | validate_event_slug_permitted('pycon2026') | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-02` | Phân hoạch | value: P2 | không có | validate_event_slug_permitted('orga') | Ném ValidationError với code='invalid', params={'value': 'orga'}, thông báo chứa 'orga' | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-03` | Phân hoạch | value: P3 | không có | validate_event_slug_permitted('API') | Ném ValidationError với code='invalid', params={'value': 'API'}, thông báo chứa 'API' | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-04` | Biên | len(value) = 0 ('') | không có | validate_event_slug_permitted('') | Trả về None (không nằm trong forbidden) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-05` | Biên | len(value) = 1 ('p', slug ngắn nhất bị cấm) | không có | validate_event_slug_permitted('p') | Ném ValidationError (code='invalid', params={'value': 'p'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-06` | Cận biên | len(value) = 1 ('a', không bị cấm) | không có | validate_event_slug_permitted('a') | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-07` | Cận biên | len(value) = 2 ('pp', dài hơn 'p' 1 ký tự) | không có | validate_event_slug_permitted('pp') | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
