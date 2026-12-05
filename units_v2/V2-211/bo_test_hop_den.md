# Bộ kiểm thử Hộp đen hợp nhất — V2-211 (`DocumentedI18nField.to_representation`)

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_211_DocumentedI18nField_to_representation.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.parent.context`, `value`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.parent.context` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có override_locale truthy (ví dụ {"override_locale": "en"}); P2: không có override_locale hoặc giá trị falsy ({}, {"override_locale": ""}); P3: self.parent là None hoặc context là None | — | không có biên số – chỉ phân hoạch |
| `value` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: đối tượng có biểu diễn chuỗi (LazyI18nString, str, đối tượng tùy biến) | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-211-BB-01` | Phân hoạch | self.parent.context: P1; value: P1 | field.parent = SimpleNamespace(context={"override_locale": "de"}); stub super().to_representation | field.to_representation(value_obj) | Trả về str(value_obj) và không gọi super().to_representation | Đúng như kết quả mong đợi | **Pass** |
| `V2-211-BB-02` | Phân hoạch | self.parent.context: P2; value: P1 | field.parent = SimpleNamespace(context={}); stub super().to_representation trả về {"en": "Hello"} | field.to_representation(value_obj) | Trả về {"en": "Hello"} từ super().to_representation | Đúng như kết quả mong đợi | **Pass** |
| `V2-211-BB-03` | Phân hoạch | self.parent.context: P3; value: P1 | field.parent = None; stub super().to_representation trả về {"en": "Hello"} | field.to_representation(value_obj) | Không lỗi AttributeError, ủy quyền super().to_representation và trả về {"en": "Hello"} | Đúng như kết quả mong đợi | **Pass** |
