from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import Http404, HttpResponse

from pretalx.agenda.views import schedule as schedule_module
from pretalx.agenda.views.schedule import ExporterView


def test_c2_no_response_branch_true(monkeypatch):
    """Phủ nhánh L102->L103 (Đúng: raise Http404)."""
    monkeypatch.setattr(
        schedule_module,
        "get_schedule_exporter_content",
        MagicMock(return_value=None),
    )
    view = SimpleNamespace(exporter=None, schedule=None)
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=SimpleNamespace()))

    with pytest.raises(Http404):
        ExporterView.get(view, request, name="missing")


def test_c2_has_response_branch_false(monkeypatch):
    """Phủ nhánh L102->L104 (Sai: return response)."""
    resp = HttpResponse("data")
    stub = MagicMock(return_value=resp)
    monkeypatch.setattr(schedule_module, "get_schedule_exporter_content", stub)
    sched = SimpleNamespace(version="1.0")
    view = SimpleNamespace(exporter="schedule.json", schedule=sched)
    request = SimpleNamespace(event=SimpleNamespace(wip_schedule=SimpleNamespace()))

    assert ExporterView.get(view, request) is resp
    stub.assert_called_once_with(request, "schedule.json", sched)
