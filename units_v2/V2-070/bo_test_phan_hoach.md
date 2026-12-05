# V2-070 · `PretalxSerializer.get_extra_flex_field` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 139–155)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_070_PretalxSerializer_get_extra_flex_field.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `extra_field`, `self.extra_flex_field_config (nested value[1])`, `self._extra_flex_field_serializers`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`extra_field`, `self.extra_flex_field_config (nested value[1])`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| extra_field | P1: thuộc extra_flex_field_config['expand'][0]; P2: không thuộc extra_flex_field_config['expand'][0] → None | - | len(expand[0]): 0 và 1 |
| self._extra_flex_field_serializers | P1: chưa có extra_field → khởi tạo & cache; P2: đã có extra_field → trả về đối tượng cache | - | không có biên số – chỉ phân hoạch |
| self.extra_flex_field_config (nested value[1]) | P1: không có mục nào có value[1] chứa extra_field; P2: có mục với value[1] chứa extra_field → truyền vào settings[key] | - | số khóa trong extra_flex_field_config: 1 và 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-070-BB-01 | extra_field: P2 (không thuộc expand) | extra_flex_field_config={'expand': (['speakers'], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | Pass |
| V2-070-BB-02 | extra_field: P1; cache: P2 (đã cache) | _extra_flex_field_serializers={'answers': cached_obj} | extra_field='answers' | Trả về đúng cached_obj, không gọi _get_serializer_class_from_lazy_string | Đúng như kết quả mong đợi | Pass |
| V2-070-BB-03 | extra_field: P1; cache: P1; nested: P1 (không có nested config) | expand=(['answers'], {}), Meta.extra_expandable_fields={'answers': ('Lazy', {'many': True})} | extra_field='answers' | Khởi tạo serializer với many=True, context, parent=self; không biến đổi dict gốc; lưu cache và trả về | Đúng như kết quả mong đợi | Pass |
| V2-070-BB-04 | extra_field: P1; cache: P1; nested: P2 (có nested fields & omit) | extra_flex_field_config có 'fields': ([], {'answers': ['id']}) và 'omit': ([], {'other': ['x']}) | extra_field='answers' | Khởi tạo serializer có thêm fields=['id'], không có omit; lưu cache và trả về | Đúng như kết quả mong đợi | Pass |
