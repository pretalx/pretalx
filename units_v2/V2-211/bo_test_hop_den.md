# Kiểm thử Hộp đen hợp nhất — V2-211 (`DocumentedI18nField.to_representation`)

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_211_DocumentedI18nField_to_representation.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.parent.context | P1: có override_locale truthy (ví dụ {"override_locale": "en"}); P2: không có override_locale hoặc giá trị falsy ({}, {"override_locale": ""}); P3: self.parent là None hoặc context là None | — |
| Value | P1: đối tượng có biểu diễn chuỗi (LazyI18nString, str, đối tượng tùy biến) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-211-BB-01` | Phân hoạch | self.parent.context: P1; value: P1 | field.parent = SimpleNamespace(context={"override_locale": "de"}); stub super().to_representation | field.to_representation(value_obj) | Trả về str(value_obj) và không gọi super().to_representation | Đúng như kết quả mong đợi | **Pass** |
| `V2-211-BB-02` | Phân hoạch | self.parent.context: P2; value: P1 | field.parent = SimpleNamespace(context={}); stub super().to_representation trả về {"en": "Hello"} | field.to_representation(value_obj) | Trả về {"en": "Hello"} từ super().to_representation | Đúng như kết quả mong đợi | **Pass** |
| `V2-211-BB-03` | Phân hoạch | self.parent.context: P3; value: P1 | field.parent = None; stub super().to_representation trả về {"en": "Hello"} | field.to_representation(value_obj) | Không lỗi AttributeError, ủy quyền super().to_representation và trả về {"en": "Hello"} | Đúng như kết quả mong đợi | **Pass** |
