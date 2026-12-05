"""V2-354 (SubmissionContent.new_speaker_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.submission, self.request.method
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
