# U306 (SubmitterAccessCodeForm.__init__) — Bộ test Phân hoạch
import pytest
from pretalx.submission.interfaces.forms.access_code import SubmitterAccessCodeForm
from tests.factories import (
    EventFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TrackFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.django_db
def test_U306_BB_01(mocker):
    ev = EventFactory(feature_flags={"use_tracks": True})
    st1 = SubmissionTypeFactory(event=ev)
    t1 = TrackFactory(event=ev)
    TrackFactory(event=EventFactory())
    mocker.patch(
        "pretalx.submission.models.SubmitterAccessCode.generate_code",
        return_value="ABC123",
    )
    form = SubmitterAccessCodeForm(event=ev, initial={"maximum_uses": 3})
    assert form.initial == {"maximum_uses": 3, "code": "ABC123"}
    types = set(form.fields["submission_types"].queryset)
    assert st1 in types and all(t.event_id == ev.pk for t in types)
    assert set(form.fields["tracks"].queryset) == {t1}


@pytest.mark.django_db
def test_U306_BB_02(mocker):
    ev = EventFactory()
    ac = SubmitterAccessCodeFactory(event=ev, code="XYZ")
    gen = mocker.patch("pretalx.submission.models.SubmitterAccessCode.generate_code")
    form = SubmitterAccessCodeForm(event=ev, instance=ac)
    gen.assert_not_called()
    assert form["code"].value() == "XYZ"
    assert "tracks" not in form.fields
