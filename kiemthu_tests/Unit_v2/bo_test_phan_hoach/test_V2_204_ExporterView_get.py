"""V2-204 (ExporterView.get) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.exporter` / `kwargs["name"]`, `self.schedule` / `request.event.wip_schedule`, Kết quả exporter (tồn tại hay không) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404, HttpResponse

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ExporterView


def test_V2_204_BB_01_uses_self_exporter_and_schedule(monkeypatch):
    expected = HttpResponse("ok")
    stub = MagicMock(return_value=expected)
    monkeypatch.setattr(schedule_module, "get_schedule_exporter_content", stub)

    sched = SimpleNamespace(version="1.0")
    wip = SimpleNamespace(version=None)
    view = SimpleNamespace(exporter="schedule.json", schedule=sched)
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=wip))

    result = ExporterView.get(view, request)

    assert result is expected
    stub.assert_called_once_with(request, "schedule.json", sched)


def test_V2_204_BB_02_falls_back_to_kwargs_name_and_wip_schedule(monkeypatch):
    expected = HttpResponse("<xml/>")
    stub = MagicMock(return_value=expected)
    monkeypatch.setattr(schedule_module, "get_schedule_exporter_content", stub)

    wip = SimpleNamespace(version=None)
    view = SimpleNamespace(exporter=None, schedule=None)
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=wip))

    result = ExporterView.get(view, request, name="schedule.xml")

    assert result is expected
    stub.assert_called_once_with(request, "schedule.xml", wip)


def test_V2_204_BB_03_missing_response_raises_404(monkeypatch):
    monkeypatch.setattr(
        schedule_module,
        "get_schedule_exporter_content",
        MagicMock(return_value=None),
    )
    view = SimpleNamespace(exporter="missing.ext", schedule=SimpleNamespace())
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=SimpleNamespace()))

    with pytest.raises(Http404):
        ExporterView.get(view, request)


def test_V2_204_BB_04_missing_exporter_and_kwargs_name_raises_key_error():
    view = SimpleNamespace(exporter=None, schedule=SimpleNamespace())
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=SimpleNamespace()))

    with pytest.raises(KeyError):
        ExporterView.get(view, request)
