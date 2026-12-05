"""V2-217 (ActivityLogMixin.log) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.user` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-217 (ActivityLogMixin.log) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from rest_framework import exceptions

from pretalx.api.views import mixins as mixins_module
from pretalx.api.views.mixins import ActivityLogMixin

pytestmark = pytest.mark.unit


def _make_view_stub():
    logs_qs = MagicMock()
    selected_logs = MagicMock()
    logs_qs.select_related.return_value = selected_logs
    obj = MagicMock()
    obj.logged_actions.return_value = logs_qs

    page = ["log1"]
    response = SimpleNamespace(data={"results": [{"id": 1}]})
    ctx = {"api_version": "v1"}

    view = SimpleNamespace(
        event=SimpleNamespace(slug="conf"),
        log_permission="event.view_logs",
        get_object=MagicMock(return_value=obj),
        paginate_queryset=MagicMock(return_value=page),
        get_serializer_context=MagicMock(return_value=ctx),
        get_paginated_response=MagicMock(return_value=response),
    )
    return view, obj, logs_qs, selected_logs, page, ctx, response


def test_V2_217_BB_01(monkeypatch):
    view, obj, logs_qs, selected_logs, page, ctx, response = _make_view_stub()
    serializer_instance = SimpleNamespace(data=[{"id": 1}])
    serializer_cls = MagicMock(return_value=serializer_instance)
    monkeypatch.setattr(mixins_module, "ActivityLogSerializer", serializer_cls)

    user = SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=True))
    request = SimpleNamespace(user=user)

    result = ActivityLogMixin.log(view, request)

    assert result is response
    user.has_perm.assert_called_once_with("event.view_logs", view.event)
    view.get_object.assert_called_once()
    obj.logged_actions.assert_called_once()
    logs_qs.select_related.assert_called_once_with("person", "event")
    view.paginate_queryset.assert_called_once_with(selected_logs)
    serializer_cls.assert_called_once_with(page, many=True, context=ctx)
    view.get_paginated_response.assert_called_once_with([{"id": 1}])


def test_V2_217_BB_02():
    view, *_ = _make_view_stub()
    user = SimpleNamespace(is_anonymous=True, has_perm=MagicMock(return_value=True))
    request = SimpleNamespace(user=user)

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    view.get_object.assert_not_called()
    user.has_perm.assert_not_called()


def test_V2_217_BB_03():
    view, *_ = _make_view_stub()
    user = SimpleNamespace(is_anonymous=False, has_perm=MagicMock(return_value=False))
    request = SimpleNamespace(user=user)

    with pytest.raises(exceptions.PermissionDenied):
        ActivityLogMixin.log(view, request)

    user.has_perm.assert_called_once_with("event.view_logs", view.event)
    view.get_object.assert_not_called()
