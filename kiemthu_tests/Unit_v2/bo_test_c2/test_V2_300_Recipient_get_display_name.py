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
