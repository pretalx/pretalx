# Bộ kiểm thử Hộp đen hợp nhất — V2-159 (`TableSerializer.locale`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_159_TableSerializer_locale.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.options.get('locale')`, `self.all_locales`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.options.get('locale')` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thuộc self.event.locales → trả về chính locale; P2: None; P3: ALL_LOCALES ('__all__') | P4: mã ngôn ngữ không thuộc self.event.locales → fallback về self.event.locale | không có biên số – chỉ phân hoạch |
| `self.all_locales` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True → với P2/P3 trả về None; P2: False → với P2/P3 trả về self.event.locale | Không có | không có biên (bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-159-BB-01` | Phân hoạch | locale: P1 ('de'); all_locales: P1 | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': 'de'}, all_locales = True | 'de' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-02` | Phân hoạch | locale: P2 (None); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {}, all_locales = True | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-03` | Phân hoạch | locale: P3 (ALL_LOCALES); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': '__all__'}, all_locales = True | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-04` | Phân hoạch | locale: P2 (None); all_locales: P2 (False) | event.locales = ['en', 'de'], event.locale = 'en' | options = {}, all_locales = False | 'en' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-05` | Phân hoạch | locale: P3 (ALL_LOCALES); all_locales: P2 (False) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': '__all__'}, all_locales = False | 'en' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-06` | Phân hoạch | locale: P4 ('fr'); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': 'fr'}, all_locales = True | 'en' | Đúng như kết quả mong đợi | **Pass** |
