# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-300` (`Recipient.get_display_name`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/mail/domain/recipient.py` (dòng 45–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_300_Recipient_get_display_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-300-WB-01 | `START → 1 → 3 → EXIT` | L47→L49 (Sai) |
| P2 | V2-300-WB-02 | `START → 1 → 2 → 3 → EXIT` | L47→L48 (Đúng) |
| P3 | V2-300-WB-03 | `START → 1 → 2 → 3 → EXIT` | L47→L48 (Đúng) |
| P4 | V2-300-WB-04 | `START → 1 → 3 → EXIT` | L47→L49 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-300-WB-01 | P1 | `test_V2_300_C2_branch_L47_false_event_is_none` | user = MagicMock(); user.get_display_name.return_value = 'User No Event'; recipient = SimpleNamespace(_speaker=None, user=user) (+1 thiết lập) | assert result == 'User No Event'; user.get_speaker.assert_not_called(); user.get_display_name.assert_called_once_with(allow_empty=False) | L47→L49 (Sai) | Pass |
| V2-300-WB-02 | P2 | `test_V2_300_C2_branch_L47_true_speaker_resolved` | resolved_speaker = MagicMock(); resolved_speaker.get_display_name.return_value = 'Resolved Speaker'; user = MagicMock() (+4 thiết lập) | assert result == 'Resolved Speaker'; user.get_speaker.assert_called_once_with(event, create=False); resolved_speaker.get_display_name.assert_called_once_with(allow_empty=True) | L47→L48 (Đúng) | Pass |
| V2-300-WB-03 | P3 | `test_V2_300_C2_branch_L47_true_fallback_user` | user = MagicMock(); user.get_speaker.return_value = None; user.get_display_name.return_value = 'User Fallback' (+3 thiết lập) | assert result == 'User Fallback'; user.get_speaker.assert_called_once_with(event, create=False); user.get_display_name.assert_called_once_with(allow_empty=False) | L47→L48 (Đúng) | Pass |
| V2-300-WB-04 | P4 | `test_V2_300_C2_branch_L47_false_speaker_present` | speaker = MagicMock(); speaker.get_display_name.return_value = 'Direct Speaker'; user = MagicMock() (+2 thiết lập) | assert result == 'Direct Speaker'; user.get_speaker.assert_not_called(); speaker.get_display_name.assert_called_once_with(allow_empty=False) | L47→L49 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_300_Recipient_get_display_name.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_300_Recipient_get_display_name.py
# V2-300 (Recipient.get_display_name) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.mail.domain.recipient import Recipient

pytestmark = pytest.mark.unit


def test_V2_300_C2_branch_L47_true_speaker_resolved():
    """Phủ nhánh L47->L48 (Đúng): self._speaker is None và event is not None (tìm thấy speaker)."""
    resolved_speaker = MagicMock()
    resolved_speaker.get_display_name.return_value = "Resolved Speaker"
    user = MagicMock()
    user.get_speaker.return_value = resolved_speaker
    event = SimpleNamespace(slug="ev")
    recipient = SimpleNamespace(_speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=True)

    assert result == "Resolved Speaker"
    user.get_speaker.assert_called_once_with(event, create=False)
    resolved_speaker.get_display_name.assert_called_once_with(allow_empty=True)


def test_V2_300_C2_branch_L47_true_fallback_user():
    """Phủ nhánh L47->L48 (Đúng): get_speaker trả về None nên fallback self.user."""
    user = MagicMock()
    user.get_speaker.return_value = None
    user.get_display_name.return_value = "User Fallback"
    event = SimpleNamespace(slug="ev")
    recipient = SimpleNamespace(_speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=False)

    assert result == "User Fallback"
    user.get_speaker.assert_called_once_with(event, create=False)
    user.get_display_name.assert_called_once_with(allow_empty=False)


def test_V2_300_C2_branch_L47_false_speaker_present():
    """Phủ nhánh L47->L49 (Sai): self._speaker đã có sẵn."""
    speaker = MagicMock()
    speaker.get_display_name.return_value = "Direct Speaker"
    user = MagicMock()
    recipient = SimpleNamespace(_speaker=speaker, user=user)

    result = Recipient.get_display_name(recipient, event=SimpleNamespace(slug="ev"))

    assert result == "Direct Speaker"
    user.get_speaker.assert_not_called()
    speaker.get_display_name.assert_called_once_with(allow_empty=False)


def test_V2_300_C2_branch_L47_false_event_is_none():
    """Phủ nhánh L47->L49 (Sai): self._speaker is None nhưng event is None."""
    user = MagicMock()
    user.get_display_name.return_value = "User No Event"
    recipient = SimpleNamespace(_speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=None, allow_empty=False)

    assert result == "User No Event"
    user.get_speaker.assert_not_called()
    user.get_display_name.assert_called_once_with(allow_empty=False)
```
