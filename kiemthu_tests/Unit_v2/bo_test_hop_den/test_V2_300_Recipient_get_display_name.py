"""V2-300 (Recipient.get_display_name) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._speaker, allow_empty, self.user.get_speaker(event, create=False)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.mail.domain.recipient import Recipient

pytestmark = pytest.mark.unit

def _make_recipient(speaker=None, user=None):
    if user is None:
        user = MagicMock()
        user.get_display_name.side_effect = lambda allow_empty=False: (
            "" if allow_empty else "User Default"
        )
        user.get_speaker.return_value = None
    return SimpleNamespace(_speaker=speaker, user=user)

def test_V2_300_BB_01_existing_speaker_no_event():
    speaker = MagicMock()
    speaker.get_display_name.return_value = "Speaker A"
    user = MagicMock()
    recipient = _make_recipient(speaker=speaker, user=user)

    result = Recipient.get_display_name(recipient, event=None, allow_empty=False)

    assert result == "Speaker A"
    speaker.get_display_name.assert_called_once_with(allow_empty=False)
    user.get_speaker.assert_not_called()

def test_V2_300_BB_02_existing_speaker_with_event_and_allow_empty():
    speaker = MagicMock()
    speaker.get_display_name.return_value = ""
    user = MagicMock()
    event = SimpleNamespace(slug="conf")
    recipient = _make_recipient(speaker=speaker, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=True)

    assert result == ""
    speaker.get_display_name.assert_called_once_with(allow_empty=True)
    user.get_speaker.assert_not_called()

def test_V2_300_BB_03_no_speaker_event_found_speaker():
    resolved_speaker = MagicMock()
    resolved_speaker.get_display_name.return_value = "Event Speaker"
    user = MagicMock()
    user.get_speaker.return_value = resolved_speaker
    event = SimpleNamespace(slug="conf")
    recipient = _make_recipient(speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=False)

    assert result == "Event Speaker"
    user.get_speaker.assert_called_once_with(event, create=False)
    resolved_speaker.get_display_name.assert_called_once_with(allow_empty=False)

def test_V2_300_BB_04_no_speaker_event_not_found_fallback_user():
    user = MagicMock()
    user.get_speaker.return_value = None
    user.get_display_name.return_value = ""
    event = SimpleNamespace(slug="conf")
    recipient = _make_recipient(speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=event, allow_empty=True)

    assert result == ""
    user.get_speaker.assert_called_once_with(event, create=False)
    user.get_display_name.assert_called_once_with(allow_empty=True)

def test_V2_300_BB_05_no_speaker_no_event_uses_user():
    user = MagicMock()
    user.get_display_name.return_value = "User Only"
    recipient = _make_recipient(speaker=None, user=user)

    result = Recipient.get_display_name(recipient, event=None, allow_empty=False)

    assert result == "User Only"
    user.get_speaker.assert_not_called()
    user.get_display_name.assert_called_once_with(allow_empty=False)
