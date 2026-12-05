# Bộ kiểm thử Hộp đen hợp nhất — V2-070 (`PretalxSerializer.get_extra_flex_field`)

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_070_PretalxSerializer_get_extra_flex_field.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `extra_field` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: len(expand[0]): 0 và 1.
  - `self.extra_flex_field_config (nested value[1])` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số khóa trong extra_flex_field_config: 1 và 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._extra_flex_field_serializers`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `extra_field` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: thuộc extra_flex_field_config['expand'][0]; P2: không thuộc extra_flex_field_config['expand'][0] → None | - | len(expand[0]): 0 và 1 |
| `self._extra_flex_field_serializers` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: chưa có extra_field → khởi tạo & cache; P2: đã có extra_field → trả về đối tượng cache | - | Không có biên số – chỉ phân hoạch |
| `self.extra_flex_field_config (nested value[1])` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không có mục nào có value[1] chứa extra_field; P2: có mục với value[1] chứa extra_field → truyền vào settings[key] | - | số khóa trong extra_flex_field_config: 1 và 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-070-BB-01` | Phân hoạch | extra_field: P2 (không thuộc expand) | extra_flex_field_config={'expand': (['speakers'], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-02` | Phân hoạch | extra_field: P1; cache: P2 (đã cache) | _extra_flex_field_serializers={'answers': cached_obj} | extra_field='answers' | Trả về đúng cached_obj, không gọi _get_serializer_class_from_lazy_string | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-03` | Phân hoạch | extra_field: P1; cache: P1; nested: P1 (không có nested config) | expand=(['answers'], {}), Meta.extra_expandable_fields={'answers': ('Lazy', {'many': True})} | extra_field='answers' | Khởi tạo serializer với many=True, context, parent=self; không biến đổi dict gốc; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-04` | Phân hoạch | extra_field: P1; cache: P1; nested: P2 (có nested fields & omit) | extra_flex_field_config có 'fields': ([], {'answers': ['id']}) và 'omit': ([], {'other': ['x']}) | extra_field='answers' | Khởi tạo serializer có thêm fields=['id'], không có omit; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-05` | Biên | len(expand[0]) == 0 (danh sách expand rỗng) | extra_flex_field_config={'expand': ([], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-06` | Cận biên | len(expand[0]) == 1 và len(extra_flex_field_config) == 1 (vòng lặp 1 lần) | extra_flex_field_config={'expand': (['answers'], {})} | extra_field='answers' | Khởi tạo và trả về serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-07` | Cận biên | len(extra_flex_field_config) == 2 (vòng lặp 2 lần, có khóa nested) | extra_flex_field_config={'expand': (['answers'], {}), 'fields': ([], {'answers': ['id']})} | extra_field='answers' | Khởi tạo serializer kèm fields=['id'] | Đúng như kết quả mong đợi | **Pass** |
