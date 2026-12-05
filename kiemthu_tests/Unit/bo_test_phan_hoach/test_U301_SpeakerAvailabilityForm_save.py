# U301 (SpeakerAvailabilityForm.save) — Bộ test Phân hoạch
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
def test_U301_BB_01(mocker):
    event = _event(availabilities=True)
    speaker = SpeakerFactory(event=event)
    form = _avail_form(event, speaker)
    save = mocker.patch.object(form.fields["availabilities"], "save")
    assert form.save() == speaker
    save.assert_called_once_with(speaker, form.cleaned_data.get("availabilities"))


@pytest.mark.django_db
def test_U301_BB_02(mocker):
    event = _event(availabilities=True)
    form = _avail_form(event, SpeakerFactory(event=event), valid=False)
    save = mocker.patch.object(form.fields["availabilities"], "save")
    assert form.save() is None
    save.assert_not_called()


@pytest.mark.django_db
def test_U301_BB_03():
    event = _event(availabilities=False)
    form = _avail_form(event, SpeakerFactory(event=event))
    assert "availabilities" not in form.fields
    assert form.save() is None
