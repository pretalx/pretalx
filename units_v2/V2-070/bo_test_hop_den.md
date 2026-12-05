# Kiểm thử Hộp đen hợp nhất — V2-070 (`PretalxSerializer.get_extra_flex_field`)

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_070_PretalxSerializer_get_extra_flex_field.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Extra_field | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | len(expand[0]): 0 và 1 |
| Self.extra_flex_field_config (nested value[1]) | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số khóa trong extra_flex_field_config: 1 và 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self._extra_flex_field_serializers.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Extra_field | P1: thuộc extra_flex_field_config['expand'][0]; P2: không thuộc extra_flex_field_config['expand'][0] → None | — |
| Self._extra_flex_field_serializers | P1: chưa có extra_field → khởi tạo & cache; P2: đã có extra_field → trả về đối tượng cache | — |
| Self.extra_flex_field_config (nested value[1]) | P1: không có mục nào có value[1] chứa extra_field; P2: có mục với value[1] chứa extra_field → truyền vào settings[key] | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-070-BB-01` | Phân hoạch | extra_field: P2 (không thuộc expand) | extra_flex_field_config={'expand': (['speakers'], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-02` | Phân hoạch | extra_field: P1; cache: P2 (đã cache) | _extra_flex_field_serializers={'answers': cached_obj} | extra_field='answers' | Trả về đúng cached_obj, không gọi _get_serializer_class_from_lazy_string | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-03` | Phân hoạch | extra_field: P1; cache: P1; nested: P1 (không có nested config) | expand=(['answers'], {}), Meta.extra_expandable_fields={'answers': ('Lazy', {'many': True})} | extra_field='answers' | Khởi tạo serializer với many=True, context, parent=self; không biến đổi dict gốc; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-04` | Phân hoạch | extra_field: P1; cache: P1; nested: P2 (có nested fields & omit) | extra_flex_field_config có 'fields': ([], {'answers': ['id']}) và 'omit': ([], {'other': ['x']}) | extra_field='answers' | Khởi tạo serializer có thêm fields=['id'], không có omit; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-05` | Biên | len(expand[0]) == 0 (danh sách expand rỗng) | extra_flex_field_config={'expand': ([], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-06` | Cận biên | len(expand[0]) == 1 và len(extra_flex_field_config) == 1 (vòng lặp 1 lần) | extra_flex_field_config={'expand': (['answers'], {})} | extra_field='answers' | Khởi tạo và trả về serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-07` | Cận biên | len(extra_flex_field_config) == 2 (vòng lặp 2 lần, có khóa nested) | extra_flex_field_config={'expand': (['answers'], {}), 'fields': ([], {'answers': ['id']})} | extra_field='answers' | Khởi tạo serializer kèm fields=['id'] | Đúng như kết quả mong đợi | **Pass** |
