# V2-301 (Recipient.get_locale_for_event) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.mail.domain.recipient import Recipient

pytestmark = pytest.mark.unit


def test_V2_301_BB_01_speaker_present_returns_speaker_locale():
    speaker = SimpleNamespace(effective_locale="de")
    user = MagicMock()
    event = SimpleNamespace(slug="conf")
    recipient = SimpleNamespace(_speaker=speaker, user=user)

    result = Recipient.get_locale_for_event(recipient, event)

    assert result == "de"
    user.get_locale_for_event.assert_not_called()


def test_V2_301_BB_02_no_speaker_delegates_to_user():
    user = MagicMock()
    user.get_locale_for_event.return_value = "en"
    event = SimpleNamespace(slug="conf")
    recipient = SimpleNamespace(_speaker=None, user=user)

    result = Recipient.get_locale_for_event(recipient, event)

    assert result == "en"
    user.get_locale_for_event.assert_called_once_with(event)
