# V2-357 (SubmissionStats.raw_submission_timeline_data) — Bộ test Biên & Cận biên (BVA)
from datetime import datetime, timezone
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionStats


pytestmark = pytest.mark.unit


def _run_with_logs(monkeypatch, logs, submissions):
    monkeypatch.setattr(
        submission_views.ContentType.objects,
        "get_for_model",
        lambda model: SimpleNamespace(pk=1),
    )
    monkeypatch.setattr(
        submission_views.ActivityLog.objects,
        "filter",
        lambda **kwargs: list(logs),
    )
    view = SimpleNamespace(
        submissions=submissions,
        request=SimpleNamespace(event=SimpleNamespace(tz=timezone.utc)),
    )
    return SubmissionStats.raw_submission_timeline_data.__get__(view, SubmissionStats)


def test_V2_357_BVA_01(monkeypatch):
    assert _run_with_logs(monkeypatch, logs=[], submissions=[SimpleNamespace(id=1)]) is None


def test_V2_357_BVA_02(monkeypatch):
    logs = [SimpleNamespace(timestamp=datetime(2026, 5, 10, 12, 0, 0, tzinfo=timezone.utc))]
    assert _run_with_logs(monkeypatch, logs=logs, submissions=[SimpleNamespace(id=1)]) is None


def test_V2_357_BVA_03(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 10, 12, 0, 0, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 11, 12, 0, 0, tzinfo=timezone.utc)),
    ]
    res = _run_with_logs(
        monkeypatch,
        logs=logs,
        submissions=[SimpleNamespace(id=1), SimpleNamespace(id=2)],
    )
    assert res == [
        {"x": "2026-05-10", "y": 1},
        {"x": "2026-05-11", "y": 1},
    ]


def test_V2_357_BVA_04(monkeypatch):
    logs = [
        SimpleNamespace(timestamp=datetime(2026, 5, 10, 23, 59, 59, tzinfo=timezone.utc)),
        SimpleNamespace(timestamp=datetime(2026, 5, 11, 0, 0, 0, tzinfo=timezone.utc)),
    ]
    res = _run_with_logs(
        monkeypatch,
        logs=logs,
        submissions=[SimpleNamespace(id=1), SimpleNamespace(id=2)],
    )
    assert res == [
        {"x": "2026-05-10", "y": 1},
        {"x": "2026-05-11", "y": 1},
    ]
