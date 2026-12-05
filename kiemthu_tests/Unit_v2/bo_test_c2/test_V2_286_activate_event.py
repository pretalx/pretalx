# V2-286 (activate_event) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import pretalx.event.domain.event as event_domain
from pretalx.event.domain.event import activate_event

pytestmark = pytest.mark.unit


def test_c2_branch_exceptions_truthy(monkeypatch):
    # Phủ nhánh L460→L461 (Đúng)
    monkeypatch.setattr(
        event_domain, "activation_blockers", lambda ev, check=False, request=None: (["blocked"], ["m"])
    )
    event = SimpleNamespace(is_public=False, save=MagicMock(), log_action=MagicMock())
    user = SimpleNamespace()

    assert activate_event(event, user=user) == (["blocked"], [])
    assert event.is_public is False
    event.save.assert_not_called()
    event.log_action.assert_not_called()


def test_c2_branch_exceptions_falsy(monkeypatch):
    # Phủ nhánh L460→L462 (Sai)
    monkeypatch.setattr(
        event_domain, "activation_blockers", lambda ev, check=False, request=None: ([], ["ok"])
    )
    event = SimpleNamespace(is_public=False, save=MagicMock(), log_action=MagicMock())
    user = SimpleNamespace()

    assert activate_event(event, user=user) == ([], ["ok"])
    assert event.is_public is True
    event.save.assert_called_once_with()
    event.log_action.assert_called_once_with(
        "pretalx.event.activate", person=user, orga=True, data={}
    )
