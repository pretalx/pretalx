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
