# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-301` (`Recipient.get_locale_for_event`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/recipient.py` (dòng 57–60)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_301_Recipient_get_locale_for_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-301-WB-01 | `START → 1 → 2 → EXIT` | L58→L59 (Đúng) |
| P2 | V2-301-WB-02 | `START → 1 → 3 → EXIT` | L58→L60 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-301-WB-01 | P1 | `test_V2_301_C2_branch_L58_true_speaker_exists` | speaker = SimpleNamespace(effective_locale='fr'); user = MagicMock(); event = SimpleNamespace(slug='ev') (+1 thiết lập) | assert Recipient.get_locale_for_event(recipient, event) == 'fr'; user.get_locale_for_event.assert_not_called() | L58→L59 (Đúng) | Pass |
| V2-301-WB-02 | P2 | `test_V2_301_C2_branch_L58_false_speaker_none` | user = MagicMock(); user.get_locale_for_event.return_value = 'vi'; event = SimpleNamespace(slug='ev') (+1 thiết lập) | assert Recipient.get_locale_for_event(recipient, event) == 'vi'; user.get_locale_for_event.assert_called_once_with(event) | L58→L60 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_301_Recipient_get_locale_for_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_301_Recipient_get_locale_for_event.py
# V2-301 (Recipient.get_locale_for_event) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.mail.domain.recipient import Recipient

pytestmark = pytest.mark.unit


def test_V2_301_C2_branch_L58_true_speaker_exists():
    """Phủ nhánh L58->L59 (Đúng): self._speaker truthy."""
    speaker = SimpleNamespace(effective_locale="fr")
    user = MagicMock()
    event = SimpleNamespace(slug="ev")
    recipient = SimpleNamespace(_speaker=speaker, user=user)

    assert Recipient.get_locale_for_event(recipient, event) == "fr"
    user.get_locale_for_event.assert_not_called()


def test_V2_301_C2_branch_L58_false_speaker_none():
    """Phủ nhánh L58->L60 (Sai): self._speaker là None."""
    user = MagicMock()
    user.get_locale_for_event.return_value = "vi"
    event = SimpleNamespace(slug="ev")
    recipient = SimpleNamespace(_speaker=None, user=user)

    assert Recipient.get_locale_for_event(recipient, event) == "vi"
    user.get_locale_for_event.assert_called_once_with(event)
```
