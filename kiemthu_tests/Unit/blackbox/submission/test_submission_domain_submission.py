import datetime as dt

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from freezegun import freeze_time

from pretalx.common.exceptions import SubmissionError
from pretalx.submission.domain import submission as dom
from pretalx.submission.domain.submission import (
    available_submission_types_for_submitter,
    create_submission,
    reorder_speakers,
    set_pending_state,
    set_submission_state,
)
from pretalx.submission.models import Submission, SubmitterAccessCode
from tests.factories import (
    EventFactory,
    SpeakerFactory,
    SpeakerRoleFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    SubmitterAccessCodeFactory,
    TagFactory,
    UserFactory,
)

T = dt.datetime(2026, 5, 10, 12, 0, tzinfo=dt.UTC)
DAY = dt.timedelta(days=1)
SEC = dt.timedelta(seconds=1)


@pytest.fixture
def sig(mocker):
    before = mocker.patch.object(dom, "before_submission_state_change")
    after = mocker.patch.object(dom, "submission_state_change")
    before.send_robust.return_value = []
    after.send_robust.return_value = []
    mail = mocker.patch.object(dom, "send_state_mail")
    return before, after, mail


def _veto(sig, msg):
    sig[0].send_robust.return_value = [(None, SubmissionError(msg))]


def _logs(sub):
    return list(sub.logged_actions())


def _has_wip_slot(sub):
    sub = Submission.all_objects.select_related("event").get(pk=sub.pk)
    return sub.event.wip_schedule.talks.filter(submission=sub).exists()


# ---------- create_submission (U066) ----------


@pytest.mark.django_db
def test_U066_BB_01(sig, mocker):
    event = EventFactory()
    t1, t2 = TagFactory(event=event), TagFactory(event=event)
    ac = SubmitterAccessCodeFactory(event=event, maximum_uses=2, redeemed=0)
    user, a = UserFactory(), UserFactory()
    proc = mocker.patch.object(Submission, "process_image")
    queue = mocker.patch.object(dom, "queue_initial_mails")
    sub = SubmissionFactory.build(event=event, state="submitted", access_code=ac,
                                  image=SimpleUploadedFile("a.png", b"x"))
    result = create_submission(submission=sub, user=user, orga=False, tags=[t1, t2],
                               speakers=[a], invite_addresses=["x@y.org"], send_initial_mails=True)
    assert result is sub and sub.pk
    sig[0].send_robust.assert_not_called()
    assert sig[1].send_robust.call_args.kwargs["old_state"] is None
    assert set(sub.tags.all()) == {t1, t2}
    assert [r.speaker.user for r in sub.speaker_roles.all()] == [a]
    log = sub.logged_actions().get(action_type="pretalx.submission.create")
    assert log.person == user and log.is_orga_action is False
    proc.assert_called_once_with("image")
    assert SubmitterAccessCode.objects.get(pk=ac.pk).redeemed == 1
    assert sub.invitations.filter(email="x@y.org").exists()
    queue.assert_called_once_with(sub, person=user)


@pytest.mark.django_db
def test_U066_BB_02(sig, mocker):
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event, maximum_uses=1, redeemed=0)
    queue = mocker.patch.object(dom, "queue_initial_mails")
    sub = SubmissionFactory.build(event=event, state="draft", access_code=ac)
    create_submission(submission=sub, user=UserFactory())
    assert sub.pk
    sig[1].send_robust.assert_not_called()
    assert SubmitterAccessCode.objects.get(pk=ac.pk).redeemed == 0
    assert _logs(sub) == []
    assert not sub.tags.exists() and not sub.speaker_roles.exists()
    queue.assert_not_called()


@pytest.mark.django_db
def test_U066_BB_03(sig, mocker):
    orga = UserFactory()
    sub = SubmissionFactory(state="accepted")
    save = mocker.spy(sub, "save")
    create_submission(submission=sub, user=orga, orga=True)
    assert sig[0].send_robust.call_args.kwargs["new_state"] == "accepted"
    save.assert_not_called()
    assert sig[1].send_robust.call_args.kwargs["old_state"] is None
    assert _has_wip_slot(sub)
    assert sub.logged_actions().get(action_type="pretalx.submission.create").is_orga_action


@pytest.mark.django_db
def test_U066_BB_04(sig):
    event = EventFactory()
    ac = SubmitterAccessCodeFactory(event=event, maximum_uses=1, redeemed=1)
    sub = SubmissionFactory.build(event=event, state="submitted", access_code=ac)
    with pytest.raises(SubmissionError, match="This access code can no longer be used."):
        create_submission(submission=sub, user=UserFactory())
    assert sub.pk is not None


@pytest.mark.django_db
def test_U066_BB_05(sig):
    _veto(sig, "no")
    sub = SubmissionFactory.build(event=EventFactory(), state="accepted")
    with pytest.raises(SubmissionError, match="no"):
        create_submission(submission=sub, user=UserFactory())
    assert sub.pk is None


@pytest.mark.django_db
@pytest.mark.parametrize("n_tags", [0, 1], ids=["U066-BB-06", "U066-BB-08"])
def test_create_submission_tags(sig, n_tags):
    event = EventFactory()
    tags = [TagFactory(event=event) for _ in range(n_tags)]
    sub = SubmissionFactory.build(event=event, state="submitted")
    create_submission(submission=sub, user=UserFactory(), tags=tags)
    assert set(sub.tags.all()) == set(tags)


@pytest.mark.django_db
@pytest.mark.parametrize("n_speakers", [1, 2], ids=["U066-BB-07", "U066-BB-09"])
def test_create_submission_speakers(sig, n_speakers):
    users = [UserFactory() for _ in range(n_speakers)]
    sub = SubmissionFactory.build(event=EventFactory(), state="submitted")
    create_submission(submission=sub, user=UserFactory(), speakers=users)
    assert {r.speaker.user for r in sub.speaker_roles.all()} == set(users)
    assert not sub.logged_actions().filter(action_type="pretalx.submission.speakers.add").exists()


# ---------- set_submission_state (U049) ----------


@pytest.mark.django_db
def test_U049_BB_01(sig):
    sub = SubmissionFactory(state="accepted", pending_state="rejected")
    set_submission_state(sub, "accepted")
    sub.refresh_from_db()
    assert sub.pending_state is None
    sig[0].send_robust.assert_not_called()
    sig[1].send_robust.assert_not_called()
    sig[2].assert_not_called()
    assert _logs(sub) == []


@pytest.mark.django_db
def test_U049_BB_02(sig):
    sub = SubmissionFactory(state="draft")
    set_submission_state(sub, "submitted")
    sub.refresh_from_db()
    assert sub.state == "submitted"
    sig[0].send_robust.assert_not_called()
    sig[2].assert_not_called()
    assert _logs(sub) == []
    assert sig[1].send_robust.call_args.kwargs["old_state"] is None


@pytest.mark.django_db
def test_U049_BB_03(sig, mocker, django_capture_on_commit_callbacks):
    inval = mocker.patch.object(dom, "invalidate_unreleased_schedule_changes")
    orga = UserFactory()
    sub = SubmissionFactory(state="submitted", pending_state="accepted", is_featured=True)
    with django_capture_on_commit_callbacks(execute=True):
        set_submission_state(sub, "accepted", person=orga, orga=True, from_pending=True)
    sub.refresh_from_db()
    assert (sub.state, sub.pending_state, sub.is_featured) == ("accepted", None, True)
    log = sub.logged_actions().get(action_type="pretalx.submission.accept")
    assert log.person == orga and log.is_orga_action
    assert log.data == {"previous": "submitted", "from_pending": True}
    sig[2].assert_called_once_with(sub)
    assert inval.call_count == 1 and inval.call_args.args[0].pk == sub.event_id
    assert _has_wip_slot(sub)


@pytest.mark.django_db
def test_U049_BB_04(sig):
    sub = SubmissionFactory(state="submitted", is_featured=True)
    set_submission_state(sub, "rejected")
    sub.refresh_from_db()
    assert (sub.state, sub.is_featured) == ("rejected", False)
    assert sub.logged_actions().filter(action_type="pretalx.submission.reject").exists()
    sig[2].assert_called_once_with(sub)


@pytest.mark.django_db
def test_U049_BB_05(sig, mocker, django_capture_on_commit_callbacks):
    inval = mocker.patch.object(dom, "invalidate_unreleased_schedule_changes")
    sub = SubmissionFactory(state="accepted", is_featured=True)
    with django_capture_on_commit_callbacks(execute=True):
        set_submission_state(sub, "withdrawn")
    sub.refresh_from_db()
    assert sub.is_featured is False
    assert sub.logged_actions().filter(action_type="pretalx.submission.withdraw").exists()
    sig[2].assert_not_called()
    inval.assert_called_once()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "previous, new, action",
    [("confirmed", "accepted", "accept"), ("accepted", "confirmed", "confirm")],
    ids=["U049-BB-06", "U049-BB-07"],
)
def test_set_submission_state_no_mail(sig, previous, new, action):
    sub = SubmissionFactory(state=previous)
    set_submission_state(sub, new)
    sub.refresh_from_db()
    assert sub.state == new
    assert sub.logged_actions().filter(action_type=f"pretalx.submission.{action}").exists()
    sig[2].assert_not_called()


@pytest.mark.django_db
def test_U049_BB_08(sig):
    sub = SubmissionFactory(state="rejected")
    set_submission_state(sub, "submitted")
    sig[0].send_robust.assert_called_once()
    assert sub.logged_actions().filter(action_type="pretalx.submission.make_submitted").exists()
    sig[2].assert_not_called()


@pytest.mark.django_db
def test_U049_BB_09(sig):
    _veto(sig, "blocked")
    sub = SubmissionFactory(state="submitted")
    with pytest.raises(SubmissionError, match="blocked"):
        set_submission_state(sub, "accepted")
    assert Submission.all_objects.get(pk=sub.pk).state == "submitted"


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: KeyError 'draft' trong log_actions, state đã lưu trước khi lỗi", strict=True)
def test_U049_BB_10(sig):
    sub = SubmissionFactory(state="submitted")
    with pytest.raises(SubmissionError):
        set_submission_state(sub, "draft")


@pytest.mark.django_db
@pytest.mark.xfail(reason="NGHI LỖI: không kiểm tra new_state hợp lệ, state rác được lưu rồi KeyError", strict=True)
def test_U049_BB_11(sig):
    sub = SubmissionFactory(state="submitted")
    with pytest.raises(SubmissionError):
        set_submission_state(sub, "foo")


# ---------- set_pending_state (U254) ----------


@pytest.mark.django_db
def test_U254_BB_01():
    sub = SubmissionFactory(state="submitted")
    set_pending_state(sub, "accepted")
    assert Submission.all_objects.get(pk=sub.pk).pending_state == "accepted"
    assert _has_wip_slot(sub)


@pytest.mark.django_db
def test_U254_BB_02(mocker):
    spy = mocker.patch.object(dom, "update_talk_slots")
    sub = SubmissionFactory(state="submitted")
    set_pending_state(sub, None)
    assert Submission.all_objects.get(pk=sub.pk).pending_state is None
    spy.assert_not_called()


@pytest.mark.django_db
def test_U254_BB_03():
    sub = SubmissionFactory(state="submitted")
    with pytest.raises(SubmissionError, match="pending state cannot be the same as its current state"):
        set_pending_state(sub, "submitted")
    assert Submission.all_objects.get(pk=sub.pk).pending_state is None


# ---------- reorder_speakers (U146) ----------


def _roles(*names):
    sub = SubmissionFactory()
    roles = [
        SpeakerRoleFactory(submission=sub, position=i,
                           speaker=SpeakerFactory(event=sub.event, user__name=n))
        for i, n in enumerate(names)
    ]
    return sub, roles


def _pos(role):
    role.refresh_from_db()
    return role.position


def _reorder_log(sub):
    return sub.logged_actions().filter(action_type="pretalx.submission.speakers.reorder").first()


@pytest.mark.django_db
def test_U146_BB_01():
    sub, (r1, r2) = _roles("A", "B")
    orga = UserFactory()
    reorder_speakers(sub, role_ids=[str(r2.pk), str(r1.pk)], person=orga)
    assert (_pos(r2), _pos(r1)) == (0, 1)
    assert _reorder_log(sub).data["changes"]["speakers"] == {"old": "- A\n- B", "new": "- B\n- A"}


@pytest.mark.django_db
def test_U146_BB_02():
    sub, (r1, r2) = _roles("A", "B")
    reorder_speakers(sub, role_ids=[str(r1.pk), str(r2.pk)], orga=False, person=r1.speaker.user)
    assert (_pos(r1), _pos(r2)) == (0, 1)
    assert _reorder_log(sub) is None


@pytest.mark.django_db
def test_U146_BB_03():
    sub, (r1, r2, r3) = _roles("A", "B", "C")
    reorder_speakers(sub, role_ids=[str(r2.pk)], person=UserFactory())
    assert (_pos(r2), _pos(r1), _pos(r3)) == (0, 0, 2)
    assert _reorder_log(sub).data["changes"]["speakers"]["new"] == "- B"


@pytest.mark.django_db
def test_U146_BB_04():
    sub, (r1, r2) = _roles("A", "B")
    reorder_speakers(sub, role_ids=[str(r1.pk), str(r1.pk)], person=UserFactory())
    assert _pos(r1) == 1
    assert _reorder_log(sub).data["changes"]["speakers"]["new"] == "- A\n- A"


@pytest.mark.django_db
def test_U146_BB_05(mocker):
    sub, _ = _roles("A", "B")
    bulk = mocker.patch("pretalx.submission.models.SpeakerRole.objects.bulk_update")
    with pytest.raises(ValueError, match="Unknown speaker role: '99999'"):
        reorder_speakers(sub, role_ids=["99999"])
    bulk.assert_not_called()


@pytest.mark.django_db
def test_U146_BB_06():
    sub, (r1,) = _roles("A")
    with pytest.raises(ValueError, match=f"Unknown speaker role: {r1.pk}"):
        reorder_speakers(sub, role_ids=[r1.pk])


@pytest.mark.django_db
def test_U146_BB_07():
    sub, (r1, r2) = _roles("A", "B")
    reorder_speakers(sub, role_ids=[], person=UserFactory())
    assert (_pos(r1), _pos(r2)) == (0, 1)
    assert _reorder_log(sub).data["changes"]["speakers"]["new"] == ""


@pytest.mark.django_db
def test_U146_BB_08():
    sub, (r1,) = _roles("A")
    reorder_speakers(sub, role_ids=[str(r1.pk)])
    assert _pos(r1) == 0
    assert _reorder_log(sub) is None


@pytest.mark.django_db
def test_U146_BB_09():
    sub, (r1, r2, r3) = _roles("A", "B", "C")
    reorder_speakers(sub, role_ids=[str(r3.pk), str(r1.pk)], person=UserFactory())
    assert (_pos(r3), _pos(r1), _pos(r2)) == (0, 1, 1)
    assert _reorder_log(sub).data["changes"]["speakers"]["new"] == "- C\n- A"


# ---------- available_submission_types_for_submitter (U083) ----------


@pytest.fixture
def types_event(db):
    event = EventFactory()
    st1 = event.cfp.default_type
    return event, st1


def _cfp_deadline(event, deadline):
    event.cfp.deadline = deadline
    event.cfp.save()


def _call(event, **kwargs):
    with freeze_time(T):
        types, restricted = available_submission_types_for_submitter(event, **kwargs)
        return set(types), restricted


def test_U083_BB_01(types_event):
    event, st1 = types_event
    _cfp_deadline(event, None)
    SubmissionTypeFactory(event=event, requires_access_code=True)
    assert _call(event) == ({st1}, False)


def test_U083_BB_02(types_event):
    event, st1 = types_event
    _cfp_deadline(event, T + DAY)
    st2 = SubmissionTypeFactory(event=event, deadline=T - DAY)
    inst = SubmissionFactory.build(event=event, submission_type=st2)
    assert _call(event, instance=inst) == ({st1}, False)


def test_U083_BB_03(types_event):
    event, st1 = types_event
    _cfp_deadline(event, T + DAY)
    st1.deadline = T + DAY
    st1.save()
    st2 = SubmissionTypeFactory(event=event, deadline=T - DAY)
    inst = SubmissionFactory(event=event, submission_type=st2, state="submitted")
    with freeze_time(T):
        assert _call(event, instance=inst) == ({st1, st2}, False)


def test_U083_BB_04(types_event):
    event, st1 = types_event
    SubmissionTypeFactory(event=event)
    inst = SubmissionFactory(event=event, submission_type=st1, state="accepted")
    assert _call(event, instance=inst) == ({st1}, False)


def test_U083_BB_05(types_event):
    event, st1 = types_event
    _cfp_deadline(event, T - DAY)
    st2 = SubmissionTypeFactory(event=event)
    inst = SubmissionFactory(event=event, submission_type=st2, state="submitted")
    assert _call(event, instance=inst) == ({st2}, False)


def test_U083_BB_06(types_event):
    event, _ = types_event
    st3 = SubmissionTypeFactory(event=event, requires_access_code=True)
    ac = SubmitterAccessCodeFactory(event=event)
    ac.submission_types.add(st3)
    assert _call(event, access_code=ac) == ({st3}, True)


def test_U083_BB_07(types_event):
    event, st1 = types_event
    SubmissionTypeFactory(event=event, requires_access_code=True)
    ac = SubmitterAccessCodeFactory(event=event)
    assert _call(event, access_code=ac) == ({st1}, False)


@pytest.mark.parametrize(
    "cfp_deadline, st2_deadline, expect_st1",
    [
        (T - DAY, T + DAY, False),
        (T, T - SEC, True),
        (T - DAY, T, False),
        (T - SEC, T + DAY, False),
        (T + SEC, None, True),
        (T + DAY, T - SEC, True),
        (T + DAY, T + SEC, True),
    ],
    ids=["U083-BB-08", "U083-BB-09", "U083-BB-10", "U083-BB-11", "U083-BB-12", "U083-BB-13", "U083-BB-14"],
)
def test_available_types_deadlines(types_event, cfp_deadline, st2_deadline, expect_st1):
    event, st1 = types_event
    _cfp_deadline(event, cfp_deadline)
    expected = {st1} if expect_st1 else set()
    if st2_deadline is not None:
        st2 = SubmissionTypeFactory(event=event, deadline=st2_deadline)
        if st2_deadline >= T:
            expected.add(st2)
    assert _call(event) == (expected, False)
