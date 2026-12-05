# U295 (SpeakerCreate.form_valid) — Bộ test Phân hoạch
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
import json
from django.contrib.messages.storage.fallback import FallbackStorage
from django.test import RequestFactory
from tests.factories import EventFactory
from tests.utils import SimpleSession, make_orga_user


_rf = RequestFactory()

def build_request(event, user, method="get", data=None, body=None, path="/", headers=None):
    """Request kèm session + message storage; body (dict/str) -> gửi dạng JSON thô."""
    kw = {"headers": headers} if headers else {}
    if body is not None:
        raw = body if isinstance(body, str) else json.dumps(body)
        request = getattr(_rf, method)(path, data=raw, content_type="application/json", **kw)
    else:
        request = getattr(_rf, method)(path, data=data or {}, **kw)
    request.event = event
    request.user = user
    request.session = SimpleSession()
    request._messages = FallbackStorage(request)
    return request

def msgs(request):
    names = {10: "debug", 20: "info", 25: "success", 30: "warning", 40: "error"}
    return [(names[m.level], str(m.message)) for m in request._messages._queued_messages]

@pytest.fixture
def event():
    return EventFactory()

@pytest.fixture
def orga(event):
    return make_orga_user(event)


SENT, DRAFT = QueuedMailStates.SENT, QueuedMailStates.DRAFT

def _create(event, user, data):
    request = build_request(event, user, method="post", data=data)
    view = make_view(SpeakerCreate, request)
    form = AddSpeakerForm(data=data, event=event, standalone=True)
    assert form.is_valid(), form.errors
    return request, view, form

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

def _invite(event, user, code):
    return make_view(SpeakerInvite, build_request(event, user), code=code).get_object()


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
