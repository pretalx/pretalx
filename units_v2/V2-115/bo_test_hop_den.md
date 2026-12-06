# Kiểm thử Hộp đen hợp nhất — V2-115 (`assert_rendered`)

- **File nguồn:** `src/pretalx/mail/domain/render.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_115_assert_rendered.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Subject | P1: FormattedString; P2: SafeString | P3: str thường; P4: None |
| Text | P1: FormattedString/SafeString | P2: str/None |
| Text_html | P1: None; P2: FormattedString/SafeString | P3: str thường |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-115-BB-01` | Phân hoạch | subject: P1; text: P1; text_html: P1 | - | FormattedString('S'), FormattedString('T'), None | Không lỗi (None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-115-BB-02` | Phân hoạch | subject: P2; text: P1; text_html: P2 | - | mark_safe('S'), FormattedString('T'), mark_safe('<p>T</p>') | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-115-BB-03` | Phân hoạch | subject: P3; text: P1; text_html: P1 | - | 'S', FormattedString('T'), None | TypeError 'Mail subject must be a FormattedString or SafeString, got str.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-115-BB-04` | Phân hoạch | subject: P4; text: P1; text_html: P1 | - | None, FormattedString('T'), None | TypeError 'Mail subject must be a FormattedString or SafeString, got NoneType.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-115-BB-05` | Phân hoạch | subject: P1; text: P2; text_html: P1 | - | FormattedString('S'), 'T', None | TypeError 'Mail text must be a FormattedString or SafeString, got str.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-115-BB-06` | Phân hoạch | subject: P1; text: P1; text_html: P3 | - | FormattedString('S'), FormattedString('T'), '<p>' | TypeError 'Mail text_html must be a FormattedString or SafeString or None, got str.' | Đúng như kết quả mong đợi | **Pass** |
