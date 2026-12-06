# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-115` (`assert_rendered`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/render.py` (dòng 24–42)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_115_assert_rendered.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 9`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-115-WB-01 | `START → 1 → 2 → 3 → 1 → EXIT ; START → 1 → 2 → 4 → 1 → EXIT` | L30→L35 (lặp); L30→thoát hàm (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai); L37→L30 (Sai) |
| P2 | V2-115-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L30→L35 (lặp); L35→L37 (Sai); L37→L38 (Đúng) |
| P3 | V2-115-WB-03 | `START → 1 → 2 → 4 → 1 → 2 → 4 → 5 → EXIT` | L30→L35 (lặp); L35→L37 (Sai); L37→L30 (Sai); L37→L38 (Đúng) |
| P4 | V2-115-WB-04 | `START → 1 → 2 → 4 → 1 → 2 → 4 → 5 → EXIT` | L30→L35 (lặp); L35→L37 (Sai); L37→L30 (Sai); L37→L38 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-115-WB-01 | P1 | `test_assert_rendered_accepts_valid_types_and_none_html` | Gọi `test_assert_rendered_accepts_valid_types_and_none_html` | assert_rendered(FormattedString('subj'), mark_safe('body'), None); assert_rendered(mark_safe('subj'), FormattedString('body'), FormattedString('<p>hi</p>')) | L30→L35 (lặp); L30→thoát hàm (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai); L37→L30 (Sai) | Pass |
| V2-115-WB-02 | P2 | `test_assert_rendered_rejects_unrendered_strings[plain-body-None-Mail subject must be a FormattedString or SafeString.]` | Tham số (subject, text, text_html, expected_msg) = ('plain', mark_safe('body'), None, 'Mail subject must be a FormattedString or SafeString.'); assert_rendered(subject, text, text_html) | Ném ngoại lệ (pytest.raises(TypeError, match=expected_msg)) | L30→L35 (lặp); L35→L37 (Sai); L37→L38 (Đúng) | Pass |
| V2-115-WB-03 | P3 | `test_assert_rendered_rejects_unrendered_strings[subj-plain-None-Mail text must be a FormattedString or SafeString.]` | Tham số (subject, text, text_html, expected_msg) = (mark_safe('subj'), 'plain', None, 'Mail text must be a FormattedString or SafeString.'); assert_rendered(subject, text, text_html) | Ném ngoại lệ (pytest.raises(TypeError, match=expected_msg)) | L30→L35 (lặp); L35→L37 (Sai); L37→L30 (Sai); L37→L38 (Đúng) | Pass |
| V2-115-WB-04 | P4 | `test_assert_rendered_rejects_unrendered_strings[subj-body-plain-Mail text_html must be a FormattedString or SafeString or None.]` | Tham số (subject, text, text_html, expected_msg) = (mark_safe('subj'), mark_safe('body'), 'plain', 'Mail text_html must be a FormattedString or SafeString or None.'); assert_rendered(subject, text, text_html) | Ném ngoại lệ (pytest.raises(TypeError, match=expected_msg)) | L30→L35 (lặp); L35→L37 (Sai); L37→L30 (Sai); L37→L38 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_115_assert_rendered.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_115_assert_rendered.py
# U189 (assert_rendered) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.utils.safestring import mark_safe
from pretalx.common.exceptions import SendMailException
from pretalx.common.text.formatting import FormattedString
from pretalx.mail.domain import render as mail_render
from pretalx.mail.domain.render import (
    assert_rendered,
    render_template_to_mail,
    render_to_mail,
)


pytestmark = pytest.mark.unit


def test_assert_rendered_accepts_valid_types_and_none_html():
    assert_rendered(FormattedString("subj"), mark_safe("body"), None)
    assert_rendered(mark_safe("subj"), FormattedString("body"), FormattedString("<p>hi</p>"))


@pytest.mark.parametrize(
    ("subject", "text", "text_html", "expected_msg"),
    (
        ("plain", mark_safe("body"), None, "Mail subject must be a FormattedString or SafeString."),
        (mark_safe("subj"), "plain", None, "Mail text must be a FormattedString or SafeString."),
        (
            mark_safe("subj"),
            mark_safe("body"),
            "plain",
            "Mail text_html must be a FormattedString or SafeString or None.",
        ),
    ),
)
def test_assert_rendered_rejects_unrendered_strings(subject, text, text_html, expected_msg):
    with pytest.raises(TypeError, match=expected_msg):
        assert_rendered(subject, text, text_html)
```
