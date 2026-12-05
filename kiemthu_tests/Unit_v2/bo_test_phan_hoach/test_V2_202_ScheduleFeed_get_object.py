from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404

from pretalx.agenda.views.feed import ScheduleFeed


def test_V2_202_BB_01_has_permission_returns_event():
    event = SimpleNamespace(slug="conf")
    has_perm = MagicMock(return_value=True)
    request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=has_perm))
    feed = SimpleNamespace()

    result = ScheduleFeed.get_object(feed, request)

    assert result is event
    has_perm.assert_called_once_with("schedule.list_schedule", event)


def test_V2_202_BB_02_no_permission_raises_404():
    event = SimpleNamespace(slug="conf")
    has_perm = MagicMock(return_value=False)
    request = SimpleNamespace(event=event, user=SimpleNamespace(has_perm=has_perm))
    feed = SimpleNamespace()

    with pytest.raises(Http404):
        ScheduleFeed.get_object(feed, request)
    has_perm.assert_called_once_with("schedule.list_schedule", event)
