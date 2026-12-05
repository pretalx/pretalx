# U382 (SpeakerProfileForm.clean_locale) — Bộ test Phân hoạch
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
@pytest.mark.parametrize(
    "cleaned, expected",
    [({"locale": "de"}, "de"), ({"locale": ""}, None), ({}, None)],
    ids=["U382-BB-01", "U382-BB-02", "U382-BB-03"],
)
def test_clean_locale(cleaned, expected):
    form = SpeakerProfileForm(event=_event())
    form.cleaned_data = cleaned
    assert form.clean_locale() == expected
