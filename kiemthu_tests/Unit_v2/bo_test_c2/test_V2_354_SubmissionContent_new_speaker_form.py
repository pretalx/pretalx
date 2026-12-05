# V2-354 (SubmissionContent.new_speaker_form) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionContent


pytestmark = pytest.mark.unit


def test_V2_354_c2_no_submission_post_and_get(monkeypatch):
    """Phủ nhánh L609->L610 (Đúng) với cả method=='POST' và method!='POST'."""
    calls = []

    def fake_form(**kwargs):
        calls.append(kwargs)
        return ("form", kwargs)

    monkeypatch.setattr(submission_views, "AddSpeakerForm", fake_form)
    event = SimpleNamespace(slug="ev")

    post_data = {"speaker-name": "Alice"}
    view_post = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="POST", POST=post_data, event=event),
    )
    res_post = SubmissionContent.new_speaker_form.__get__(view_post, SubmissionContent)
    assert res_post == ("form", {"data": post_data, "event": event, "prefix": "speaker"})

    view_get = SimpleNamespace(
        submission=None,
        request=SimpleNamespace(method="GET", POST=post_data, event=event),
    )
    res_get = SubmissionContent.new_speaker_form.__get__(view_get, SubmissionContent)
    assert res_get == ("form", {"data": None, "event": event, "prefix": "speaker"})
    assert len(calls) == 2


def test_V2_354_c2_has_submission_returns_none(monkeypatch):
    """Phủ nhánh L609->thoát hàm (Sai): self.submission truthy."""
    monkeypatch.setattr(
        submission_views,
        "AddSpeakerForm",
        lambda **kwargs: (_ for _ in ()).throw(AssertionError("Không được gọi AddSpeakerForm")),
    )
    view = SimpleNamespace(
        submission=SimpleNamespace(pk=42),
        request=SimpleNamespace(method="GET", POST={}, event=SimpleNamespace()),
    )
    assert SubmissionContent.new_speaker_form.__get__(view, SubmissionContent) is None
