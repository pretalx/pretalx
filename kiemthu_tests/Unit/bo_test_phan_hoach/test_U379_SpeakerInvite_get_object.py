# U379 (SpeakerInvite.get_object) — Bộ test Phân hoạch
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
