import datetime as dt

import pytest
from django.http import Http404
from django.utils import timezone

from pretalx.common.exceptions import SendMailException
from pretalx.mail.enums import QueuedMailStates
from pretalx.orga.forms.submission import AddSpeakerForm
from pretalx.orga.views.speaker import SpeakerCreate, SpeakerDetail, SpeakerInvite
from pretalx.person.models import SpeakerProfile
from tests.factories import QueuedMailFactory, SpeakerFactory, SubmissionFactory
from tests.utils import make_orga_user, make_view

from .conftest import build_request, msgs

SENT, DRAFT = QueuedMailStates.SENT, QueuedMailStates.DRAFT


# ---------------------------- SpeakerCreate.form_valid ----------------------------


def _create(event, user, data):
    request = build_request(event, user, method="post", data=data)
    view = make_view(SpeakerCreate, request)
    form = AddSpeakerForm(data=data, event=event, standalone=True)
    assert form.is_valid(), form.errors
    return request, view, form


@pytest.mark.django_db
def test_U295_BB_01(event, orga):
    request, view, form = _create(event, orga, {})
    resp = view.form_valid(form)
    assert resp.status_code == 302 and resp.url == event.orga_urls.speakers
    assert not SpeakerProfile.objects.filter(event=event).exists()


@pytest.mark.django_db
def test_U295_BB_02(event, orga):
    request, view, form = _create(event, orga, {"email": "new@x.com", "name": "New"})
    resp = view.form_valid(form)
    speaker = SpeakerProfile.objects.select_related("event").get(event=event)
    assert msgs(request) == [("success", "The speaker has been created.")]
    assert resp.status_code == 302 and resp.url == speaker.orga_urls.base


@pytest.mark.django_db
def test_U295_BB_03(event, orga, mocker):
    request, view, form = _create(event, orga, {"email": "new@x.com", "name": "New"})
    mocker.patch.object(AddSpeakerForm, "create_speaker", side_effect=SendMailException("Mail failed"))
    mocker.patch.object(SpeakerCreate, "get_context_data", return_value={})
    resp = view.form_valid(form)
    assert form.non_field_errors() == ["Mail failed"]
    assert resp.status_code == 200
    assert not SpeakerProfile.objects.filter(event=event).exists()


# ---------------------------- SpeakerDetail.mails ----------------------------


def _mail(event, speakers, state=SENT, sent=None):
    mail = QueuedMailFactory(event=event, state=state, sent=sent or (timezone.now() if state == SENT else None))
    mail.to_speakers.add(*speakers)
    return mail


def _mails(event, user, speaker):
    request = build_request(event, user)
    return list(make_view(SpeakerDetail, request, code=speaker.code).mails)


@pytest.fixture
def speaker(event):
    spk = SpeakerFactory(event=event)
    SubmissionFactory(event=event).speakers.add(spk)
    return spk


@pytest.mark.django_db
def test_U378_BB_01(event, orga, speaker):
    other = SpeakerFactory(event=event)
    m1 = _mail(event, [speaker], sent=timezone.now() - dt.timedelta(hours=1))
    m4 = _mail(event, [speaker, other])
    assert _mails(event, orga, speaker) == [m4, m1]


@pytest.mark.django_db
def test_U378_BB_02(event, orga, speaker):
    _mail(event, [SpeakerFactory(event=event)])
    assert _mails(event, orga, speaker) == []


@pytest.mark.django_db
def test_U378_BB_03(event, speaker):
    reviewer = make_orga_user(event, is_reviewer=True, can_change_submissions=False)
    _mail(event, [speaker])
    request = build_request(event, reviewer)
    mails = make_view(SpeakerDetail, request, code=speaker.code).mails
    assert list(mails) == [] and mails.count() == 0


@pytest.mark.django_db
def test_U378_BB_04(event, orga, speaker):
    _mail(event, [speaker], state=DRAFT)
    assert _mails(event, orga, speaker) == []


@pytest.mark.django_db
def test_U378_BB_05(event, orga, speaker):
    assert len(_mails(event, orga, speaker)) == 0


@pytest.mark.django_db
def test_U378_BB_06(event, orga, speaker):
    m1 = _mail(event, [speaker])
    _mail(event, [speaker], state=DRAFT)
    assert _mails(event, orga, speaker) == [m1]


@pytest.mark.django_db
def test_U378_BB_07(event, orga, speaker):
    tz = dt.timezone.utc
    m1 = _mail(event, [speaker], sent=dt.datetime(2026, 12, 1, tzinfo=tz))
    m2 = _mail(event, [speaker], sent=dt.datetime(2026, 12, 2, tzinfo=tz))
    assert _mails(event, orga, speaker) == [m2, m1]


# ---------------------------- SpeakerInvite.get_object ----------------------------


def _invite(event, user, code):
    return make_view(SpeakerInvite, build_request(event, user), code=code).get_object()


@pytest.mark.django_db
def test_U379_BB_01(event, orga):
    speaker = SpeakerFactory(event=event, user=None, code="ABCD")
    SubmissionFactory(event=event).speakers.add(speaker)
    assert _invite(event, orga, "abcd") == speaker


@pytest.mark.django_db
@pytest.mark.parametrize("make, code", [(True, "EFGH"), (False, "ZZZZ")], ids=["U379-BB-02", "U379-BB-03"])
def test_invite_404(event, orga, make, code):
    if make:
        SubmissionFactory(event=event).speakers.add(SpeakerFactory(event=event, code="EFGH"))
    with pytest.raises(Http404):
        _invite(event, orga, code)
