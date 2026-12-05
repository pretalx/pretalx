"""V2-354 (SubmissionContent.new_speaker_form) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.submission`, `self.request.method` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-354 (SubmissionContent.new_speaker_form) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionContent


pytestmark = pytest.mark.unit


def _eval_new_speaker_form(view):
    return SubmissionContent.new_speaker_form.__get__(view, SubmissionContent)


def test_V2_354_BB_01(monkeypatch):
    captured = {}
    sentinel = object()

    def fake_add_speaker_form(**kwargs):
        captured.update(kwargs)
        return sentinel

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_add_speaker_form)
    event = SimpleNamespace(slug="ev1")
    post_data = {"speaker-email": "a@b.com"}
    view = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="POST", POST=post_data, event=event),
    )

    result = _eval_new_speaker_form(view)

    assert result is sentinel
    assert captured == {"data": post_data, "event": event, "prefix": "speaker"}


def test_V2_354_BB_02(monkeypatch):
    captured = {}
    sentinel = object()

    def fake_add_speaker_form(**kwargs):
        captured.update(kwargs)
        return sentinel

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_add_speaker_form)
    event = SimpleNamespace(slug="ev1")
    view = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="GET", POST={"ignored": "1"}, event=event),
    )

    result = _eval_new_speaker_form(view)

    assert result is sentinel
    assert captured == {"data": None, "event": event, "prefix": "speaker"}


def test_V2_354_BB_03(monkeypatch):
    called = False

    def fake_add_speaker_form(**kwargs):
        nonlocal called
        called = True
        return object()

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_add_speaker_form)
    view = SimpleNamespace(
        submission=SimpleNamespace(pk=1),
        request=SimpleNamespace(method="POST", POST={}, event=SimpleNamespace()),
    )

    result = _eval_new_speaker_form(view)

    assert result is None
    assert called is False
