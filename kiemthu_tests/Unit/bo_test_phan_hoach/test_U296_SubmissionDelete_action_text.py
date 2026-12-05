# U296 (SubmissionDelete.action_text) — Bộ test Phân hoạch
import datetime as dt
import pytest
from django.utils import timezone
from pretalx.common.exceptions import SendMailException, SubmissionError
from pretalx.common.models import ActivityLog
from pretalx.common.text.phrases import phrases
from pretalx.orga.forms.submission import AddSpeakerForm
from pretalx.orga.views.submission import (
    Anonymise,
    SubmissionContent,
    SubmissionDelete,
    SubmissionSpeakersReorder,
)
from pretalx.submission.interfaces.forms import AnonymiseForm
from pretalx.submission.models import Submission
from pretalx.submission.models.submission import SpeakerRole
from tests.factories import (
    QuestionFactory,
    ResourceFactory,
    RoomFactory,
    SpeakerFactory,
    SubmissionFactory,
    TagFactory,
    TalkSlotFactory,
)
from tests.utils import DIALOG_HEADERS, make_view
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


SCHEDULE_TEXT = (
    "This session is part of the current schedule. All its schedule slots will also be "
    'deleted. You may want to set it to the "withdrawn" state instead.'
)

@pytest.fixture
def sub(event):
    return SubmissionFactory(event=event, title="My Talk")

def _release(event):
    from pretalx.schedule.domain.release import freeze_schedule

    freeze_schedule(event.wip_schedule, "v1", notify_speakers=False)

def _action_text(event, orga, sub):
    return make_view(SubmissionDelete, build_request(event, orga), code=sub.code).action_text

@pytest.fixture
def roles(event, sub):
    r1 = SpeakerRole.objects.create(submission=sub, speaker=SpeakerFactory(event=event, name="A"), position=0)
    r2 = SpeakerRole.objects.create(submission=sub, speaker=SpeakerFactory(event=event, name="B"), position=1)
    return {"r1": r1, "r2": r2}

def _reorder(event, orga, sub, roles, order):
    data = {} if order is None else {"order": ",".join(str(roles[x].pk) if x in roles else x for x in order.split(","))}
    if order == "":
        data = {"order": ""}
    request = build_request(event, orga, method="post", data=data)
    return make_view(SubmissionSpeakersReorder, request, code=sub.code).post(request)

def _positions(roles):
    return {k: SpeakerRole.objects.get(pk=r.pk).position for k, r in roles.items()}

def _reorder_logs(sub):
    return ActivityLog.objects.filter(action_type="pretalx.submission.speakers.reorder", object_id=sub.pk)

def _resources(event, on=True):
    event.cfp.fields["resources"] = {"visibility": "optional" if on else "do_not_ask"}
    event.cfp.save()

def _content(event, user, sub=None, method="get", data=None):
    path = f"/orga/event/{event.slug}/submissions/" + (f"{sub.code}/" if sub else "new")
    request = build_request(event, user, method=method, data=data, path=path)
    kwargs = {"event": event.slug, **({"code": sub.code} if sub else {})}
    view = make_view(SubmissionContent, request, **kwargs)
    view.args = ()
    return request, view

NEW = {"title": "New", "submission_type": None, "abstract": "abs", "state": "submitted", "content_locale": "en"}

def _new_data(event, **extra):
    return {**NEW, "submission_type": event.cfp.default_type.pk, **extra}

def _run(view):
    form = view.get_form()
    assert form.is_valid(), form.errors
    return form, view.form_valid(form)

def _new_sub(event):
    return Submission.objects.filter(event=event, title="New").select_related("event").first()

def _existing_data(form):
    data = {}
    for name, bf in form.fields.items():
        value = form[name].value()
        if value is None or value is False:
            continue
        data[name] = [str(v.pk if hasattr(v, "pk") else v) for v in value] if isinstance(value, list) else str(value)
    return data

def _anonymise(event, orga, sub, action):
    request = build_request(event, orga, method="post", data={"action": action, "title": "Anon"})
    view = make_view(Anonymise, request, code=sub.code)
    form = AnonymiseForm(data=request.POST, instance=view.object)
    assert form.is_valid(), form.errors
    return request, view.form_valid(form)

NOW_ANON = "This proposal is now marked as anonymised."


@pytest.mark.django_db
@pytest.mark.parametrize('n_slots, release, expected', [(1, True, SCHEDULE_TEXT), (0, False, phrases.base.delete_warning)], ids=['U296-BB-01', 'U296-BB-03'])
def test_action_text(event, orga, sub, n_slots, release, expected):
    for i in range(n_slots):
        start = event.datetime_from + dt.timedelta(hours=i)
        TalkSlotFactory(submission=sub, is_visible=True, start=start, end=start + dt.timedelta(minutes=30))
    sub.state = "confirmed"
    sub.save()
    if release:
        _release(event)
    assert str(_action_text(event, orga, sub)) == str(expected)


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: current_slots trả list nhưng action_text gọi .exists()", strict=True)
def test_U296_BB_02(event, orga, sub):
    slot = TalkSlotFactory(submission=sub, is_visible=True)
    _release(event)
    view = make_view(SubmissionDelete, build_request(event, orga), code=sub.code)
    view.object._prefetched_current_slots = [slot]
    assert str(view.action_text) == SCHEDULE_TEXT
