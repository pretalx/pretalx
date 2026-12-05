"""V2-203 (ScheduleMixin.dispatch) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `request.GET.get("version")` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404, HttpResponsePermanentRedirect
from django.urls import NoReverseMatch

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleMixin


class _BaseView:
    def dispatch(self, request, *args, **kwargs):
        return ("SUPER_DISPATCH", request, args, kwargs)


class _DummyScheduleView(ScheduleMixin, _BaseView):
    pass


def test_V2_203_BB_01_no_version_delegates_to_super():
    request = SimpleNamespace(GET={}, resolver_match=SimpleNamespace(url_name="schedule"))
    view = _DummyScheduleView()

    result = view.dispatch(request, event="conf")

    assert result == ("SUPER_DISPATCH", request, (), {"event": "conf"})


def test_V2_203_BB_02_with_version_redirects_301(monkeypatch):
    mock_reverse = MagicMock(return_value="/conf/schedule/v/1.0/")
    monkeypatch.setattr(schedule_module, "reverse", mock_reverse)
    request = SimpleNamespace(
        GET={"version": "1.0"},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    view = _DummyScheduleView()

    response = view.dispatch(request, event="conf")

    assert isinstance(response, HttpResponsePermanentRedirect)
    assert response.status_code == 301
    assert response["Location"] == "/conf/schedule/v/1.0/"
    mock_reverse.assert_called_once_with(
        "agenda:versioned-schedule",
        args=(),
        kwargs={"event": "conf", "version": "1.0"},
    )


def test_V2_203_BB_03_no_reverse_match_raises_404(monkeypatch):
    monkeypatch.setattr(
        schedule_module,
        "reverse",
        MagicMock(side_effect=NoReverseMatch("bad")),
    )
    request = SimpleNamespace(
        GET={"version": "bad"},
        resolver_match=SimpleNamespace(url_name="unknown"),
    )
    view = _DummyScheduleView()

    with pytest.raises(Http404):
        view.dispatch(request, event="conf")
