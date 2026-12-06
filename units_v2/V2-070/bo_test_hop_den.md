# Kiểm thử Hộp đen hợp nhất — V2-070 (`PretalxSerializer.get_extra_flex_field`)

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_070_PretalxSerializer_get_extra_flex_field.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử trong danh sách expand | Số lượng phần tử (bước nhảy 1) | 2 trường | 0 (không thể < 0), 1 |
| Số khóa cấu hình bổ sung ngoài 'expand' | Số lượng phần tử (bước nhảy 1) | 2 khóa | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên trường mở rộng (`extra_field`), Bộ nhớ đệm serializer (`_extra_flex_field_serializers`), Cấu hình con cho `extra_field` (`value[1]`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tên trường mở rộng (extra_field) | P1: có trong danh sách expand; P2: không có trong danh sách expand → trả về None | — |
| Số phần tử trong danh sách expand | P1: 0 phần tử (rỗng); P2: từ 1 phần tử trở lên | — |
| Bộ nhớ đệm serializer (_extra_flex_field_serializers) | P1: chưa có extra_field → khởi tạo và lưu cache; P2: đã có extra_field → trả về đối tượng cache | — |
| Cấu hình con cho extra_field (value[1]) | P1: không có mục nào chứa extra_field; P2: có mục chứa extra_field → truyền vào settings | — |
| Số khóa cấu hình bổ sung ngoài 'expand' | P1: 0 khóa bổ sung (chỉ có 'expand'); P2: từ 1 khóa bổ sung trở lên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-070-BB-01` | Phân hoạch | extra_field: P2 (không thuộc expand) | extra_flex_field_config={'expand': (['speakers'], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-02` | Phân hoạch | extra_field: P1; Bộ nhớ đệm: P2 (đã cache) | _extra_flex_field_serializers={'answers': cached_obj} | extra_field='answers' | Trả về đúng cached_obj, không gọi _get_serializer_class_from_lazy_string | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-03` | Phân hoạch | extra_field: P1; Bộ nhớ đệm: P1; Cấu hình con: P1 | expand=(['answers'], {}), Meta.extra_expandable_fields={'answers': ('Lazy', {'many': True})} | extra_field='answers' | Khởi tạo serializer với many=True, context, parent=self; không biến đổi dict gốc; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-04` | Phân hoạch | extra_field: P1; Bộ nhớ đệm: P1; Cấu hình con: P2 | extra_flex_field_config có 'fields': ([], {'answers': ['id']}) và 'omit': ([], {'other': ['x']}) | extra_field='answers' | Khởi tạo serializer có thêm fields=['id'], không có omit; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-05` | Biên | Số phần tử trong danh sách expand = 0 | extra_flex_field_config={'expand': ([], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-06` | Biên | Số phần tử trong danh sách expand = 1; Số khóa cấu hình bổ sung ngoài 'expand' = 0 | extra_flex_field_config={'expand': (['answers'], {})} | extra_field='answers' | Khởi tạo và trả về serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-07` | Cận biên | Số khóa cấu hình bổ sung ngoài 'expand' = 1 | extra_flex_field_config={'expand': (['answers'], {}), 'fields': ([], {'answers': ['id']})} | extra_field='answers' | Khởi tạo serializer kèm fields=['id'] | Đúng như kết quả mong đợi | **Pass** |
