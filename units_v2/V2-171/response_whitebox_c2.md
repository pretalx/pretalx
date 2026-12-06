# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-171` (`delivery_text`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/render.py` (dòng 198–207)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_171_delivery_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-171-WB-01 | `START → 1 → 2 → EXIT` | L202→L203 (Đúng) |
| P2 | V2-171-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L202→L204 (Sai); L205→L206 (Đúng) |
| P3 | V2-171-WB-03 | `START → 1 → 3 → 5 → EXIT` | L202→L204 (Sai); L205→L207 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-171-WB-01 | P1 | `test_c2_branch_no_event_or_empty_signature` | Gọi `test_c2_branch_no_event_or_empty_signature` | assert delivery_text(SimpleNamespace(text='Body', event=None)) == 'Body'; assert delivery_text(SimpleNamespace(text='Body', event=SimpleNamespace(mail_settings={'signature': ''}))) ==… | L202→L203 (Đúng) | Pass |
| V2-171-WB-02 | P2 | `test_c2_branch_signature_without_prefix` | mail = SimpleNamespace(text='Body', event=SimpleNamespace(mail_settings={'signature': 'Or… | assert delivery_text(mail) == 'Body\n-- \nOrganiser' | L202→L204 (Sai); L205→L206 (Đúng) | Pass |
| V2-171-WB-03 | P3 | `test_c2_branch_signature_with_prefix` | mail = SimpleNamespace(text='Body', event=SimpleNamespace(mail_settings={'signature': '--… | assert delivery_text(mail) == 'Body\n-- \nOrganiser' | L202→L204 (Sai); L205→L207 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_171_delivery_text.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_171_delivery_text.py
# V2-171 (delivery_text) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.mail.domain.render import delivery_text

pytestmark = pytest.mark.unit


def test_c2_branch_no_event_or_empty_signature():
    # Phủ nhánh 1: L202->L203 (Đúng: event=None và signature="")
    assert delivery_text(SimpleNamespace(text="Body", event=None)) == "Body"
    assert (
        delivery_text(
            SimpleNamespace(text="Body", event=SimpleNamespace(mail_settings={"signature": ""}))
        )
        == "Body"
    )


def test_c2_branch_signature_without_prefix():
    # Phủ nhánh 2: L202->L204 (Sai) và nhánh 3: L205->L206 (not startswith("-- ") Đúng)
    mail = SimpleNamespace(
        text="Body",
        event=SimpleNamespace(mail_settings={"signature": "Organiser"}),
    )
    assert delivery_text(mail) == "Body\n-- \nOrganiser"


def test_c2_branch_signature_with_prefix():
    # Phủ nhánh 2: L202->L204 (Sai) và nhánh 4: L205->L207 (not startswith("-- ") Sai)
    mail = SimpleNamespace(
        text="Body",
        event=SimpleNamespace(mail_settings={"signature": "-- \nOrganiser"}),
    )
    assert delivery_text(mail) == "Body\n-- \nOrganiser"
```
