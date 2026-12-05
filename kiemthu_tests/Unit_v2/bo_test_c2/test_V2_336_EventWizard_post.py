# V2-336 (EventWizard.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import EventWizard

pytestmark = pytest.mark.unit


def test_v2_336_c2_branch_true_tz_present(monkeypatch):
    """Nhánh C2: L653→L654 (Đúng) - tz truthy -> gọi timezone.activate(tz) và super().post."""
    view = EventWizard()
    view.storage = SimpleNamespace(
        get_step_data=lambda step: {"loc-timezone": "UTC"}
    )
    view.get_form_prefix = lambda step: "loc"

    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="POST_OK")
    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    assert view.post("arg", k=1) == "POST_OK"
    activate_mock.assert_called_once_with("UTC")
    super_mock.assert_called_once_with("arg", k=1)


def test_v2_336_c2_branch_false_tz_absent(monkeypatch):
    """Nhánh C2: L653→L656 (Sai) - tz falsy -> bỏ qua timezone.activate, gọi super().post."""
    view = EventWizard()
    view.storage = SimpleNamespace(get_step_data=lambda step: None)
    view.get_form_prefix = lambda step: "loc"

    activate_mock = MagicMock()
    super_mock = MagicMock(return_value="POST_OK")
    monkeypatch.setattr(event_views.timezone, "activate", activate_mock)
    monkeypatch.setattr(EventWizard.__mro__[1], "post", super_mock, raising=False)

    assert view.post("arg") == "POST_OK"
    activate_mock.assert_not_called()
    super_mock.assert_called_once_with("arg")
