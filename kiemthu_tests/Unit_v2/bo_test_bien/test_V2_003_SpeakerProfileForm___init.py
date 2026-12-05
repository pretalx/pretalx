"""V2-003 (SpeakerProfileForm.__init__) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: is_orga & số named_locales (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U001 (SpeakerProfileForm.__init__) — Bộ test Biên & Cận biên


import pytest


from pretalx.person.interfaces.forms.profile import (
    SpeakerAvailabilityForm,
    SpeakerMergeForm,
    SpeakerProfileForm,
)


from pretalx.person.interfaces.forms.widgets import BiographyWidget


from tests.factories import (
    AnswerFactory,
    AvailabilityFactory,
    EventFactory,
    ProfilePictureFactory,
    QuestionFactory,
    SpeakerFactory,
    UserFactory,
)


def _event(locales=("en", "de"), availabilities=False):
    event = EventFactory(locales=list(locales), locale="en")
    if availabilities:
        event.cfp.fields["availabilities"] = {"visibility": "optional"}
        event.cfp.save()
    return event


def _avail_form(event, speaker, valid=True):
    start = f"{event.date_from}T10:00:00"
    end = f"{event.date_from}T12:00:00"
    data = {"availabilities": '{"availabilities": [{"start": "%s", "end": "%s"}]}' % (start, end)}
    form = SpeakerAvailabilityForm(data=data, event=event, speaker=speaker)
    if valid:
        assert form.is_valid(), form.errors
    return form


def _items(form):
    return {item["field"].name: item for item in form.items}


@pytest.mark.django_db
def test_U001_BB_05():
    event = _event()
    profile = SpeakerFactory(user=UserFactory(locale="de"), event=event)
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    choices = list(form.fields["locale"].choices)
    assert choices[0] == ("", "Automatic (Deutsch)")
    assert choices[1:] == list(event.named_locales)
    assert "internal_notes" in form.fields


@pytest.mark.django_db
def test_U001_BB_06():
    event = _event(locales=("en",))
    profile = SpeakerFactory(event=event)
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert "locale" not in form.fields
