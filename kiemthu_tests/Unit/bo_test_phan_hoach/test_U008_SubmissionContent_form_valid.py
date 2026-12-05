# U008 (SubmissionContent.form_valid) — Bộ test Phân hoạch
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
def test_U008_BB_01(event, orga, mocker):
    tag = TagFactory(event=event)
    wip = mocker.patch("pretalx.orga.views.submission.set_wip_slot")
    request, view = _content(event, orga, method="post", data=_new_data(event, tags=[tag.pk]))
    _, resp = _run(view)
    created = _new_sub(event)
    assert list(created.tags.all()) == [tag] and created.speakers.count() == 0
    assert not wip.called and msgs(request) == []
    assert resp.status_code == 302 and resp.url == created.orga_urls.base


@pytest.mark.django_db
def test_U008_BB_02(event, orga):
    data = _new_data(event, **{"speaker-email": "s@x.com", "speaker-name": "S"})
    _, view = _content(event, orga, method="post", data=data)
    _, resp = _run(view)
    created = _new_sub(event)
    assert [s.effective_email for s in created.speakers.all()] == ["s@x.com"]
    assert resp.status_code == 302


@pytest.mark.django_db
def test_U008_BB_03(event, orga, mocker):
    _resources(event)
    sub = SubmissionFactory(event=event, title="Old", abstract="abs")
    room = RoomFactory(event=event)
    start = timezone.make_aware(dt.datetime(2026, 12, 10, 10, 0))
    _, gview = _content(event, orga, sub)
    data = {**_existing_data(gview.get_form()), "title": "New", "resource-TOTAL_FORMS": "1",
            "resource-INITIAL_FORMS": "0", "resource-0-link": "https://x.org", "resource-0-description": "Res"}
    mocker.patch("pretalx.submission.interfaces.forms.submission.SubmissionOrgaForm.scheduling_kwargs",
                 return_value={"room": room, "start": start})
    wip = mocker.patch("pretalx.orga.views.submission.set_wip_slot")
    request, view = _content(event, orga, sub, method="post", data=data)
    _, resp = _run(view)
    sub.refresh_from_db(fields=["title"])
    assert sub.title == "New" and sub.resources.count() == 1
    wip.assert_called_once_with(view.object, room=room, start=start)
    assert ("success", "The proposal has been updated!") in msgs(request)
    log = ActivityLog.objects.get(action_type="pretalx.submission.update", object_id=sub.pk)
    assert log.data["changes"]["title"] == {"old": "Old", "new": "New"}
    assert resp.status_code == 302 and resp.url == sub.orga_urls.base


@pytest.mark.django_db
def test_U008_BB_04(event, orga, mocker):
    _resources(event, on=False)
    sub = SubmissionFactory(event=event, title="Old", abstract="abs")
    _, gview = _content(event, orga, sub)
    wip = mocker.patch("pretalx.orga.views.submission.set_wip_slot")
    request, view = _content(event, orga, sub, method="post", data=_existing_data(gview.get_form()))
    _, resp = _run(view)
    assert not wip.called
    assert msgs(request) == [("success", "The proposal has been updated!")]
    assert not ActivityLog.objects.filter(action_type="pretalx.submission.update", object_id=sub.pk).exists()
    assert resp.status_code == 302 and resp.url == sub.orga_urls.base


@pytest.mark.django_db
def test_U008_BB_05(event, orga):
    _, view = _content(event, orga, method="post", data=_new_data(event, **{"speaker-email": "not-an-email"}))
    _, resp = _run(view)
    assert resp.status_code == 200 and _new_sub(event) is None


@pytest.mark.django_db
def test_U008_BB_06(event, orga):
    QuestionFactory(event=event, target="submission", question_required="required")
    request, view = _content(event, orga, method="post", data=_new_data(event))
    _, resp = _run(view)
    assert msgs(request) == [("error", str(phrases.base.error_saving_changes))]
    assert resp.status_code == 200 and _new_sub(event) is None


@pytest.mark.django_db
def test_U008_BB_07(event, orga):
    _resources(event)
    sub = SubmissionFactory(event=event, title="Old", abstract="abs")
    _, gview = _content(event, orga, sub)
    data = {**_existing_data(gview.get_form()), "title": "New", "resource-TOTAL_FORMS": "1",
            "resource-INITIAL_FORMS": "0", "resource-0-link": "not a url"}
    request, view = _content(event, orga, sub, method="post", data=data)
    _, resp = _run(view)
    assert msgs(request) == [("error", str(phrases.base.error_saving_changes))]
    sub.refresh_from_db(fields=["title"])
    assert resp.status_code == 200 and sub.title == "Old"


@pytest.mark.django_db
def test_U008_BB_08(event, orga, mocker):
    mocker.patch("pretalx.orga.views.submission.create_submission", side_effect=SubmissionError("Type invalid"))
    request, view = _content(event, orga, method="post", data=_new_data(event))
    _, resp = _run(view)
    assert msgs(request) == [("error", "Type invalid")]
    assert view.object is None and resp.status_code == 200 and _new_sub(event) is None


@pytest.mark.django_db
def test_U008_BB_09(event, orga, mocker):
    mocker.patch.object(AddSpeakerForm, "add_speaker_to", side_effect=SendMailException("fail"))
    request, view = _content(event, orga, method="post", data=_new_data(event, **{"speaker-email": "s@x.com"}))
    _, resp = _run(view)
    created = _new_sub(event)
    assert created is not None and ("error", "fail") in msgs(request)
    assert resp.status_code == 302 and resp.url == created.orga_urls.base
