# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-115` (`assert_rendered`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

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

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_115_assert_rendered.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_115_assert_rendered.py
"""V2-115 (assert_rendered) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): subject, text, text_html
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.utils.safestring import mark_safe
from pretalx.common.text.formatting import FormattedString
from pretalx.mail.domain.render import assert_rendered


F = FormattedString


@pytest.mark.parametrize(
    "subject, text, html",
    [(F("S"), F("T"), None), (mark_safe("S"), F("T"), mark_safe("<p>T</p>"))],
    ids=["V2-115-BB-01", "V2-115-BB-02"],
)
def test_assert_rendered_ok(subject, text, html):
    assert assert_rendered(subject, text, html) is None


@pytest.mark.parametrize(
    "subject, text, html, message",
    [
        ("S", F("T"), None, "Mail subject must be a FormattedString or SafeString, got str."),
        (None, F("T"), None, "Mail subject must be a FormattedString or SafeString, got NoneType."),
        (F("S"), "T", None, "Mail text must be a FormattedString or SafeString, got str."),
        (F("S"), F("T"), "<p>", "Mail text_html must be a FormattedString or SafeString or None, got str."),
    ],
    ids=["V2-115-BB-03", "V2-115-BB-04", "V2-115-BB-05", "V2-115-BB-06"],
)
def test_assert_rendered_error(subject, text, html, message):
    with pytest.raises(TypeError) as exc:
        assert_rendered(subject, text, html)
    assert str(exc.value) == message
```
