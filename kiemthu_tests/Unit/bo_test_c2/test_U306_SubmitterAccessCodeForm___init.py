# U306 (SubmitterAccessCodeForm.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django_scopes import scopes_disabled
from pretalx.submission.interfaces.forms.access_code import SubmitterAccessCodeForm
from pretalx.submission.models import SubmitterAccessCode, SubmissionType, Track


pytestmark = pytest.mark.unit


@pytest.mark.parametrize("has_active_tracks", (True, False))
def test_submitter_access_code_form_init_without_instance_generates_code(
    monkeypatch, has_active_tracks
):
    monkeypatch.setattr(SubmitterAccessCode, "generate_code", lambda: "GEN123")
    with scopes_disabled():
        empty_types = SubmissionType.objects.none()
        empty_tracks = Track.objects.none()
    monkeypatch.setattr(SubmissionType.objects, "filter", lambda **kwargs: empty_types)
    monkeypatch.setattr(Track.objects, "filter", lambda **kwargs: empty_tracks)
    event = SimpleNamespace(
        id=1,
        pk=1,
        has_active_tracks=has_active_tracks,
    )

    form = SubmitterAccessCodeForm(event=event)

    assert form.event is event
    assert form.initial["code"] == "GEN123"
    assert ("tracks" in form.fields) is has_active_tracks
    assert "submission_types" in form.fields


def test_submitter_access_code_form_init_with_instance_preserves_initial(monkeypatch):
    def fail_generate():
        raise AssertionError("generate_code should not be called")

    monkeypatch.setattr(SubmitterAccessCode, "generate_code", fail_generate)
    with scopes_disabled():
        empty_types = SubmissionType.objects.none()
    monkeypatch.setattr(SubmissionType.objects, "filter", lambda **kwargs: empty_types)
    event = SimpleNamespace(
        id=1,
        pk=1,
        has_active_tracks=False,
    )
    instance = SubmitterAccessCode(code="EXISTING")

    form = SubmitterAccessCodeForm(
        event=event, instance=instance, initial={"code": "KEEP"}
    )

    assert form.initial["code"] == "KEEP"
    assert "tracks" not in form.fields
