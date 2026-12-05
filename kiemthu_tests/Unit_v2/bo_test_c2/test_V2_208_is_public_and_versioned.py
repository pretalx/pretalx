# V2-208 (is_public_and_versioned) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

from pretalx.agenda.views import widget as widget_views
from pretalx.agenda.views.widget import is_public_and_versioned

pytestmark = pytest.mark.unit


def test_is_public_and_versioned_wip_branch(monkeypatch):
    """Phủ nhánh L57->L59 (Đúng: version == 'wip')."""
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event) is False
    vis.assert_not_called()


def test_is_public_and_versioned_non_wip_branch(monkeypatch):
    """Phủ nhánh L57->L62 (Sai: version != 'wip')."""
    vis = MagicMock(side_effect=[True, False])
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    event1, event2 = object(), object()

    assert is_public_and_versioned(SimpleNamespace(GET={}, event=event1), event1, "1.0") is True
    assert is_public_and_versioned(SimpleNamespace(GET={}, event=event2), event2) is False
    assert vis.call_count == 2
