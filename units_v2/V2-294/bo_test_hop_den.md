# Kiểm thử Hộp đen hợp nhất — V2-294 (`validate_event_slug_permitted`)

- **File nguồn:** `src/pretalx/event/models/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_294_validate_event_slug_permitted.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Value | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | độ dài chuỗi quanh slug ngắn nhất bị cấm `"p"` (độ dài 1): `""` (0), `"p"` (1, cấm), `"a"` (1, hợp lệ), `"pp"` (2) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value | P1: chuỗi có value.lower() không nằm trong danh sách forbidden (ví dụ 'pycon2026', 'api-v2') → hợp lệ (None) | P2: chuỗi chữ thường nằm trong forbidden (ví dụ 'orga', '404') → ValidationError (code='invalid'); P3: chuỗi chữ hoa/hỗn hợp có value.lower() nằm trong forbidden (ví dụ 'ORGA', 'Api') → ValidationError giữ nguyên value trong thông báo |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-294-BB-01` | Phân hoạch | value: P1 | không có | validate_event_slug_permitted('pycon2026') | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-02` | Phân hoạch | value: P2 | không có | validate_event_slug_permitted('orga') | Ném ValidationError với code='invalid', params={'value': 'orga'}, thông báo chứa 'orga' | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-03` | Phân hoạch | value: P3 | không có | validate_event_slug_permitted('API') | Ném ValidationError với code='invalid', params={'value': 'API'}, thông báo chứa 'API' | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-04` | Biên | len(value) = 0 ('') | không có | validate_event_slug_permitted('') | Trả về None (không nằm trong forbidden) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-05` | Biên | len(value) = 1 ('p', slug ngắn nhất bị cấm) | không có | validate_event_slug_permitted('p') | Ném ValidationError (code='invalid', params={'value': 'p'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-06` | Cận biên | len(value) = 1 ('a', không bị cấm) | không có | validate_event_slug_permitted('a') | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-294-BB-07` | Cận biên | len(value) = 2 ('pp', dài hơn 'p' 1 ký tự) | không có | validate_event_slug_permitted('pp') | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
