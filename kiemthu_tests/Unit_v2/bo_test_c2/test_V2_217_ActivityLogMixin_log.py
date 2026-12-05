# V2-217 (ActivityLogMixin.log) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.views import mixins as mixins_module
from pretalx.api.views.mixins import ActivityLogMixin

pytestmark = pytest.mark.unit


def test_V2_217_C2_branch_L132_true_anonymous_raises():
    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(),
    )
    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=True, has_perm=MagicMock())
    )

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    view.get_object.assert_not_called()


def test_V2_217_C2_branch_L132_true_no_perm_raises():
    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(),
    )
    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=False))
    )

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    request.user.has_perm.assert_called_once_with("event.view_logs", view.event)
    view.get_object.assert_not_called()


def test_V2_217_C2_branch_L132_false_returns_paginated_logs(monkeypatch):
    selected = ["entry"]
    logs_qs = MagicMock()
    logs_qs.select_related.return_value = selected
    obj = MagicMock()
    obj.logged_actions.return_value = logs_qs
    paginated_resp = object()

    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(return_value=obj),
        paginate_queryset=MagicMock(return_value=selected),
        get_serializer_context=MagicMock(return_value={"ctx": 1}),
        get_paginated_response=MagicMock(return_value=paginated_resp),
    )
    serializer_cls = MagicMock(return_value=SimpleNamespace(data=[{"action": "edit"}]))
    monkeypatch.setattr(mixins_module, "ActivityLogSerializer", serializer_cls)

    request = SimpleNamespace(
        user=SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=True))
    )

    result = ActivityLogMixin.log(view, request)

    assert result is paginated_resp
    serializer_cls.assert_called_once_with(selected, many=True, context={"ctx": 1})
    view.get_paginated_response.assert_called_once_with([{"action": "edit"}])
