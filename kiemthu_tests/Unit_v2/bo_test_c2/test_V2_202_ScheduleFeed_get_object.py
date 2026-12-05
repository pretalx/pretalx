from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404

from pretalx.agenda.views.feed import ScheduleFeed


def test_c2_no_perm_branch_true():
    """Phủ nhánh L19->L20 (Đúng: raise Http404)."""
    event = SimpleNamespace(slug="conf")
    request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(has_perm=MagicMock(return_value=False)),
    )
    with pytest.raises(Http404):
        ScheduleFeed.get_object(SimpleNamespace(), request)


def test_c2_has_perm_branch_false():
    """Phủ nhánh L19->L21 (Sai: return request.event)."""
    event = SimpleNamespace(slug="conf")
    request = SimpleNamespace(
        event=event,
        user=SimpleNamespace(has_perm=MagicMock(return_value=True)),
    )
    assert ScheduleFeed.get_object(SimpleNamespace(), request) is event
