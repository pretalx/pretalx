"""V2-203 (ScheduleMixin.dispatch) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): request.GET.get('version'), request.GET.get("version")
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.http import Http404, HttpResponsePermanentRedirect
from django.urls import NoReverseMatch
from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ScheduleMixin
from django.http import HttpResponsePermanentRedirect

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_203_BB_04_boundary_empty_version_calls_super():
    request = SimpleNamespace(
        GET={"version": ""},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    assert _DummyScheduleView().dispatch(request, event="conf") == (
        "SUPER_DISPATCH",
        request,
        (),
        {"event": "conf"},
    )

def test_V2_203_BB_05_near_boundary_one_char_version_redirects(monkeypatch):
    monkeypatch.setattr(
        schedule_module,
        "reverse",
        MagicMock(return_value="/conf/schedule/v/1/"),
    )
    request = SimpleNamespace(
        GET={"version": "1"},
        resolver_match=SimpleNamespace(url_name="schedule"),
    )
    response = _DummyScheduleView().dispatch(request, event="conf")
    assert isinstance(response, HttpResponsePermanentRedirect)
    assert response.status_code == 301
    assert response["Location"] == "/conf/schedule/v/1/"
