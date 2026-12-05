# Kiểm thử Hộp đen hợp nhất — V2-159 (`TableSerializer.locale`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_159_TableSerializer_locale.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.options.get('locale') | P1: thuộc self.event.locales → trả về chính locale; P2: None; P3: ALL_LOCALES ('__all__') | P4: mã ngôn ngữ không thuộc self.event.locales → fallback về self.event.locale |
| Self.all_locales | P1: True → với P2/P3 trả về None; P2: False → với P2/P3 trả về self.event.locale | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-159-BB-01` | Phân hoạch | locale: P1 ('de'); all_locales: P1 | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': 'de'}, all_locales = True | 'de' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-02` | Phân hoạch | locale: P2 (None); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {}, all_locales = True | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-03` | Phân hoạch | locale: P3 (ALL_LOCALES); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': '__all__'}, all_locales = True | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-04` | Phân hoạch | locale: P2 (None); all_locales: P2 (False) | event.locales = ['en', 'de'], event.locale = 'en' | options = {}, all_locales = False | 'en' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-05` | Phân hoạch | locale: P3 (ALL_LOCALES); all_locales: P2 (False) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': '__all__'}, all_locales = False | 'en' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-06` | Phân hoạch | locale: P4 ('fr'); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': 'fr'}, all_locales = True | 'en' | Đúng như kết quả mong đợi | **Pass** |
