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

from .conftest import build_request, msgs

SCHEDULE_TEXT = (
    "This session is part of the current schedule. All its schedule slots will also be "
    'deleted. You may want to set it to the "withdrawn" state instead.'
)


@pytest.fixture
def sub(event):
    return SubmissionFactory(event=event, title="My Talk")


# ---------------------------- SubmissionDelete ----------------------------


@pytest.mark.django_db
@pytest.mark.parametrize(
    "headers, expected",
    [(DIALOG_HEADERS, "My Talk"), (None, ""), ({"HX-Request": "true", "HX-Target": "main"}, "")],
    ids=["U380-BB-01", "U380-BB-02", "U380-BB-03"],
)
def test_action_object_name(event, orga, sub, headers, expected):
    request = build_request(event, orga, headers=headers)
    assert make_view(SubmissionDelete, request, code=sub.code).action_object_name == expected


def _release(event):
    from pretalx.schedule.domain.release import freeze_schedule

    freeze_schedule(event.wip_schedule, "v1", notify_speakers=False)


def _action_text(event, orga, sub):
    return make_view(SubmissionDelete, build_request(event, orga), code=sub.code).action_text


@pytest.mark.django_db
@pytest.mark.parametrize("n_slots, release, expected", [
    (1, True, SCHEDULE_TEXT), (0, False, phrases.base.delete_warning), (0, True, phrases.base.delete_warning),
    (1, True, SCHEDULE_TEXT), (2, True, SCHEDULE_TEXT),
], ids=["U296-BB-01", "U296-BB-03", "U296-BB-04", "U296-BB-05", "U296-BB-06"])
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


# ---------------------------- SubmissionSpeakersReorder.post ----------------------------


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


@pytest.mark.django_db
@pytest.mark.parametrize("tc", ["U297-BB-01", "U297-BB-06"], ids=["U297-BB-01", "U297-BB-06"])
def test_reorder_swap(event, orga, sub, roles, tc):
    resp = _reorder(event, orga, sub, roles, "r2,r1")
    assert resp.status_code == 204
    assert _positions(roles) == {"r1": 1, "r2": 0}
    log = _reorder_logs(sub).get()
    assert log.data["changes"]["speakers"] == {"old": "- A\n- B", "new": "- B\n- A"}


@pytest.mark.django_db
def test_U297_BB_02(event, orga, sub, roles):
    resp = _reorder(event, orga, sub, roles, "r1,r2")
    assert resp.status_code == 204 and not _reorder_logs(sub).exists()


@pytest.mark.django_db
@pytest.mark.parametrize("order", [None, ",", "", "r1,r2,99999"],
                         ids=["U297-BB-03", "U297-BB-04", "U297-BB-05", "U297-BB-08"])
def test_reorder_bad(event, orga, sub, roles, order):
    resp = _reorder(event, orga, sub, roles, order)
    assert resp.status_code == 400
    assert _positions(roles) == {"r1": 0, "r2": 1}


@pytest.mark.django_db
def test_U297_BB_07(event, orga, sub, roles):
    resp = _reorder(event, orga, sub, roles, "r2")
    assert resp.status_code == 204 and _positions(roles) == {"r1": 0, "r2": 0}


# ---------------------------- SubmissionContent ----------------------------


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


@pytest.mark.django_db
def test_U218_BB_01(event, orga, sub):
    _resources(event)
    ResourceFactory(submission=sub)
    data = {"resource-TOTAL_FORMS": "1", "resource-INITIAL_FORMS": "0"}
    request, view = _content(event, orga, sub, method="post", data=data)
    fs = view._formset
    assert fs.is_bound and fs.data == request.POST and fs.files == request.FILES
    assert fs.prefix == "resource" and list(fs.queryset) == list(sub.resources.all())


@pytest.mark.django_db
def test_U218_BB_02(event, orga):
    _resources(event)
    _, view = _content(event, orga)
    assert view._formset.queryset.count() == 0 and len(view._formset.forms) == 0


@pytest.mark.django_db
def test_U218_BB_03(event, orga, sub):
    _resources(event, on=False)
    assert _content(event, orga, sub)[1]._formset is None


@pytest.mark.django_db
@pytest.mark.parametrize("n", [0, 1, 2], ids=["U218-BB-04", "U218-BB-05", "U218-BB-06"])
def test_formset_count(event, orga, sub, n):
    _resources(event)
    for _ in range(n):
        ResourceFactory(submission=sub)
    fs = _content(event, orga, sub)[1]._formset
    assert len(fs.forms) == n
    if n == 2:
        assert not fs.is_bound and fs.prefix == "resource" and fs.can_delete


NEW = {"title": "New", "submission_type": None, "abstract": "abs", "state": "submitted", "content_locale": "en"}


def _new_data(event, **extra):
    return {**NEW, "submission_type": event.cfp.default_type.pk, **extra}


def _run(view):
    form = view.get_form()
    assert form.is_valid(), form.errors
    return form, view.form_valid(form)


def _new_sub(event):
    return Submission.objects.filter(event=event, title="New").select_related("event").first()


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


def _existing_data(form):
    data = {}
    for name, bf in form.fields.items():
        value = form[name].value()
        if value is None or value is False:
            continue
        data[name] = [str(v.pk if hasattr(v, "pk") else v) for v in value] if isinstance(value, list) else str(value)
    return data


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


# ---------------------------- Anonymise.form_valid ----------------------------


def _anonymise(event, orga, sub, action):
    request = build_request(event, orga, method="post", data={"action": action, "title": "Anon"})
    view = make_view(Anonymise, request, code=sub.code)
    form = AnonymiseForm(data=request.POST, instance=view.object)
    assert form.is_valid(), form.errors
    return request, view.form_valid(form)


NOW_ANON = "This proposal is now marked as anonymised."


@pytest.mark.django_db
@pytest.mark.parametrize(
    "abc_anon, def_anon, action, msg, target",
    [
        (None, None, "next", NOW_ANON, "def"),
        ({"_anonymised": True, "title": "X"}, None, "save", "The anonymisation has been updated.", "abc"),
        (None, {"_anonymised": True}, "next", NOW_ANON, "abc"),
        pytest.param(None, {}, "next", NOW_ANON, "def", marks=pytest.mark.xfail(
            reason="NGHI LỖI: next_unanonymised lọc anonymised__isnull khác is_anonymised", strict=True)),
    ],
    ids=["U250-BB-01", "U250-BB-02", "U250-BB-03", "U250-BB-04"],
)
def test_anonymise(event, orga, abc_anon, def_anon, action, msg, target):
    abc = SubmissionFactory(event=event, anonymised=abc_anon)
    other = SubmissionFactory(event=event, anonymised=def_anon)
    if abc_anon is None and def_anon is None:
        Submission.objects.filter(pk=abc.pk).update(anonymised=None)
    expected = (other if target == "def" else abc).orga_urls.anonymise
    request, resp = _anonymise(event, orga, abc, action)
    abc.refresh_from_db(fields=["anonymised"])
    assert abc.anonymised and msgs(request) == [("success", msg)]
    assert resp.status_code == 302 and resp.url == expected
