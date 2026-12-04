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


@pytest.mark.django_db
def test_U001_BB_01():
    event = _event()
    event.cfp_flow.update_field_config("profile", "biography", label="Về bạn")
    event = type(event).objects.get(pk=event.pk)
    user = UserFactory(email="u@x.org", locale="de")
    profile = SpeakerFactory(user=user, event=event, name="Pro")
    form = SpeakerProfileForm(instance=profile, event=event, is_orga=True)
    assert form.fields["name"].initial == "Pro"
    email = form.fields["email"]
    assert email.widget.attrs["placeholder"] == "u@x.org"
    assert email.help_text == "Leave empty to use the account email address (u@x.org)."
    assert form.fields["locale"].choices[0] == ("", "Automatic (Deutsch)")
    assert "internal_notes" in form.fields
    assert str(form.fields["biography"].label) == "Về bạn"
    assert not isinstance(form.fields["biography"].widget, BiographyWidget)


@pytest.mark.django_db
def test_U001_BB_02():
    event = _event()
    user = UserFactory(name="UserName")
    SpeakerFactory(user=user, biography="Old bio")
    profile = SpeakerFactory(user=user, event=event, name="", biography="")
    form = SpeakerProfileForm(
        instance=profile, event=event, with_email=False,
        field_configuration=[{"key": "biography"}, {"key": "name"}],
    )
    assert not {"email", "locale", "internal_notes"} & set(form.fields)
    assert form.fields["name"].initial == "UserName"
    assert list(form.fields)[:2] == ["biography", "name"]
    widget = form.fields["biography"].widget
    assert isinstance(widget, BiographyWidget)
    assert any(s["biography"] == "Old bio" and "event_name" in s for s in widget.suggestions)


@pytest.mark.django_db
def test_U001_BB_03():
    event = _event(availabilities=True)
    profile = SpeakerFactory(user=None, event=event, name="Mgd")
    form = SpeakerProfileForm(
        data={"availabilities": "{not json", "name": "x"},
        instance=profile, event=event, is_orga=True, read_only=True,
    )
    assert form.fields["name"].disabled is True
    assert form.fields["name"].initial == "Mgd"
    assert "placeholder" not in form.fields["email"].widget.attrs
    assert form.fields["locale"].choices[0] == ("", "Automatic (English)")
    assert "internal_notes" in form.fields
    # SAI_BANG_B: read_only vô hiệu hoá field nên dữ liệu JSON sai bị bỏ qua, không copy data
    assert "availabilities" not in form.errors
    assert form.data["availabilities"] == "{not json"


@pytest.mark.django_db
def test_U001_BB_04():
    form = SpeakerProfileForm(event=_event(), name="Neu")
    assert not {"email", "locale"} & set(form.fields)
    assert form.fields["name"].initial == "Neu"
    assert form.user is None
    assert "internal_notes" not in form.fields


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


def _avail_form(event, speaker, valid=True):
    start = f"{event.date_from}T10:00:00"
    end = f"{event.date_from}T12:00:00"
    data = {"availabilities": '{"availabilities": [{"start": "%s", "end": "%s"}]}' % (start, end)}
    form = SpeakerAvailabilityForm(data=data, event=event, speaker=speaker)
    if valid:
        assert form.is_valid(), form.errors
    return form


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


def _items(form):
    return {item["field"].name: item for item in form.items}


@pytest.mark.django_db
def test_U037_BB_01():
    event = _event()
    merged = SpeakerFactory(event=event, user=None, name="M", locale="de",
                            biography="bio", email="m@x.org")
    survivor = SpeakerFactory(event=event, name="S")
    survivor.profile_picture = ProfilePictureFactory(user=survivor.user)
    survivor.save()
    AvailabilityFactory(person=merged, event=event)
    q1 = QuestionFactory(event=event, target="speaker", active=True)
    AnswerFactory(question=q1, speaker=merged, submission=None, answer="X")
    items = _items(SpeakerMergeForm(merged=merged, survivor=survivor))
    assert items["name"]["merged"] == "M"
    assert items["locale"]["merged"] == "Deutsch"
    assert items["biography"]["kind"] == "markdown"
    assert {items[k]["kind"] for k in ("name", "email", "locale")} == {"text"}
    assert items["picture"]["kind"] == "picture"
    assert items["picture"]["merged"] is None
    assert len(items["availability"]["merged"]) == 1
    assert items["availability"]["survivor"] == []
    q_item = items[f"question_{q1.pk}"]
    assert (q_item["label"], q_item["merged"], q_item["survivor"]) == (q1.question, "X", "")


@pytest.mark.django_db
def test_U037_BB_02():
    event = _event()
    merged = SpeakerFactory(event=event, user=None, name="M", locale="fr",
                            biography="bio", email="m@x.org")
    survivor = SpeakerFactory(event=event, name=None)
    q2 = QuestionFactory(event=event, target="speaker", active=True)
    items = _items(SpeakerMergeForm(merged=merged, survivor=survivor))
    assert list(items) == ["name", "biography", "email", "locale"]
    assert items["name"]["survivor"] == ""
    assert items["locale"]["merged"] == "fr"
    assert not {"picture", "availability", f"question_{q2.pk}"} & set(items)
