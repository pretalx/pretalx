# U167 (AddSpeakerForm.__init__) — Bộ test Biên & Cận biên


import pytest


from i18nfield.strings import LazyI18nString


from pretalx.mail.domain.template import mail_template_by_role


from pretalx.mail.enums import MailTemplateRoles


from pretalx.orga.forms.submission import AddSpeakerForm, RemoveSpeakerForm


from pretalx.person.enums import SpeakerProfileOrigin


from tests.factories import SpeakerFactory, SubmissionFactory


from tests.factories import EventFactory, TeamFactory, UserFactory


from tests.utils import make_orga_user


@pytest.fixture
def event():
    return EventFactory(name="Demo")


@pytest.fixture
def orga_user(event):
    return make_orga_user(event)


@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make


MOD = "pretalx.orga.forms.submission"


def set_locales(event, locales, locale="en"):
    event.locales = locales
    event.locale = locale
    event.save()
    event.__dict__.pop("named_locales", None)


def set_template(event, role, subject, text):
    tpl = mail_template_by_role(event, role)
    tpl.subject = LazyI18nString(subject)
    tpl.text = LazyI18nString(text)
    tpl.save()


def _bound_form(event, data):
    form = AddSpeakerForm(event=event, data={})
    form.cleaned_data = data
    return form


@pytest.mark.django_db
@pytest.mark.parametrize('locales, present, count', [(['en', 'de'], True, 2), (['en'], False, 0), (['en', 'de', 'fr'], True, 3)], ids=['U167-BB-06', 'U167-BB-07', 'U167-BB-08'])
def test_add_speaker_form_locale_boundary(event, locales, present, count):
    set_locales(event, locales)
    form = AddSpeakerForm(event=event)
    assert ("locale" in form.fields) is present
    if present:
        assert len(form.fields["locale"].choices) == count
