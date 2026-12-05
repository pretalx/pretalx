from types import SimpleNamespace

import pytest

from pretalx.common.exceptions import SubmissionError
from pretalx.submission.domain import submission as submission_domain
from pretalx.submission.enums import SubmissionStates

pytestmark = pytest.mark.unit


def _make_submission(
    *,
    state=SubmissionStates.SUBMITTED,
    pending_state=None,
    adding=False,
    image=None,
    access_code=None,
    is_featured=True,
    submission_type_id=1,
):
    logs = []
    saves = []
    processed = []
    tags_set = []
    sub = SimpleNamespace(
        pk=42,
        event=SimpleNamespace(cfp=SimpleNamespace(is_open=True, deadline=None)),
        state=state,
        pending_state=pending_state,
        _state=SimpleNamespace(adding=adding),
        image=image,
        access_code=access_code,
        is_featured=is_featured,
        submission_type_id=submission_type_id,
        save=lambda **kwargs: saves.append(kwargs),
        log_action=lambda action, **kwargs: logs.append((action, kwargs)),
        process_image=lambda field: processed.append(field),
        tags=SimpleNamespace(set=lambda t: tags_set.append(list(t))),
    )
    return sub, logs, saves, processed, tags_set


def test_create_submission_raises_on_before_signal_veto(monkeypatch):
    sub, _, _, _, _ = _make_submission(state=SubmissionStates.ACCEPTED, adding=True)
    monkeypatch.setattr(
        submission_domain,
        "before_submission_state_change",
        SimpleNamespace(
            send_robust=lambda *args, **kwargs: [(None, SubmissionError("veto"))]
        ),
    )

    with pytest.raises(SubmissionError, match="veto"):
        submission_domain.create_submission(submission=sub, user=SimpleNamespace())


def test_create_submission_full_side_effects(monkeypatch):
    calls = []
    access_code = SimpleNamespace(pk=9)
    sub, logs, saves, processed, tags_set = _make_submission(
        state=SubmissionStates.ACCEPTED,
        adding=True,
        image="img.png",
        access_code=access_code,
    )
    monkeypatch.setattr(
        submission_domain,
        "before_submission_state_change",
        SimpleNamespace(send_robust=lambda *args, **kwargs: [(None, "ok")]),
    )
    monkeypatch.setattr(
        submission_domain,
        "submission_state_change",
        SimpleNamespace(
            send_robust=lambda *args, **kwargs: calls.append(("state_change", kwargs))
        ),
    )
    monkeypatch.setattr(
        submission_domain,
        "update_talk_slots",
        lambda s: calls.append(("update_slots", s)),
    )
    monkeypatch.setattr(
        submission_domain,
        "add_speaker",
        lambda s, sp: calls.append(("add_speaker", sp)),
    )
    monkeypatch.setattr(
        submission_domain,
        "redeem_access_code",
        lambda c: calls.append(("redeem", c)),
    )
    monkeypatch.setattr(
        submission_domain,
        "apply_invite_addresses",
        lambda s, addrs, sender: calls.append(("invites", list(addrs))),
    )
    monkeypatch.setattr(
        submission_domain,
        "queue_initial_mails",
        lambda s, person: calls.append(("mails", person)),
    )

    user = SimpleNamespace(get_speaker=lambda ev: "speaker-profile")
    result = submission_domain.create_submission(
        submission=sub,
        user=user,
        orga=True,
        speakers=[user],
        tags=["t1"],
        invite_addresses=["a@example.com"],
        send_initial_mails=True,
    )

    assert result is sub
    assert saves == [{}]
    assert tags_set == [["t1"]]
    assert processed == ["image"]
    assert logs == [(".create", {"person": user, "orga": True})]
    assert ("add_speaker", "speaker-profile") in calls
    assert ("redeem", access_code) in calls
    assert ("invites", ["a@example.com"]) in calls
    assert ("mails", user) in calls


def test_create_submission_draft_minimal_path(monkeypatch):
    calls = []
    sub, logs, saves, processed, tags_set = _make_submission(
        state=SubmissionStates.DRAFT,
        adding=False,
        image=None,
        access_code=SimpleNamespace(pk=9),
    )
    monkeypatch.setattr(
        submission_domain,
        "submission_state_change",
        SimpleNamespace(send_robust=lambda *args, **kwargs: calls.append("state_change")),
    )
    monkeypatch.setattr(
        submission_domain,
        "update_talk_slots",
        lambda s: calls.append("update_slots"),
    )
    monkeypatch.setattr(
        submission_domain,
        "redeem_access_code",
        lambda c: calls.append("redeem"),
    )
    monkeypatch.setattr(
        submission_domain,
        "apply_invite_addresses",
        lambda s, addrs, sender: calls.append("invites"),
    )

    submission_domain.create_submission(
        submission=sub, user=SimpleNamespace(), send_initial_mails=False
    )

    assert saves == []
    assert tags_set == []
    assert processed == []
    assert calls == ["update_slots", "invites"]


def test_set_submission_state_noop_when_same_state(monkeypatch):
    sub, _, _, _, _ = _make_submission(state=SubmissionStates.SUBMITTED)
    pending_calls = []
    monkeypatch.setattr(
        submission_domain,
        "set_pending_state",
        lambda s, state: pending_calls.append((s, state)),
    )

    submission_domain.set_submission_state(sub, SubmissionStates.SUBMITTED)

    assert pending_calls == [(sub, None)]


def test_set_submission_state_raises_on_veto(monkeypatch):
    sub, _, _, _, _ = _make_submission(state=SubmissionStates.SUBMITTED)
    monkeypatch.setattr(
        submission_domain,
        "before_submission_state_change",
        SimpleNamespace(
            send_robust=lambda *args, **kwargs: [(None, SubmissionError("blocked"))]
        ),
    )

    with pytest.raises(SubmissionError, match="blocked"):
        submission_domain.set_submission_state(sub, SubmissionStates.ACCEPTED)


@pytest.mark.parametrize(
    ("previous", "new_state", "expect_featured_clear", "expect_on_commit", "expect_mail", "expect_log"),
    (
        (SubmissionStates.DRAFT, SubmissionStates.SUBMITTED, False, False, False, False),
        (SubmissionStates.SUBMITTED, SubmissionStates.ACCEPTED, False, True, True, True),
        (SubmissionStates.CONFIRMED, SubmissionStates.ACCEPTED, False, True, False, True),
        (SubmissionStates.ACCEPTED, SubmissionStates.REJECTED, True, True, True, True),
    ),
)
def test_set_submission_state_transitions(
    monkeypatch,
    previous,
    new_state,
    expect_featured_clear,
    expect_on_commit,
    expect_mail,
    expect_log,
):
    sub, logs, saves, _, _ = _make_submission(state=previous, pending_state=new_state)
    on_commits = []
    mails = []
    signals = []
    invalidated = []

    monkeypatch.setattr(
        submission_domain,
        "before_submission_state_change",
        SimpleNamespace(send_robust=lambda *args, **kwargs: []),
    )
    monkeypatch.setattr(
        submission_domain,
        "submission_state_change",
        SimpleNamespace(send_robust=lambda *args, **kwargs: signals.append(kwargs)),
    )
    monkeypatch.setattr(submission_domain, "update_talk_slots", lambda s: None)
    monkeypatch.setattr(
        submission_domain.transaction,
        "on_commit",
        lambda fn: on_commits.append(fn) or fn(),
    )
    monkeypatch.setattr(
        submission_domain,
        "invalidate_unreleased_schedule_changes",
        lambda ev: invalidated.append(ev),
    )
    monkeypatch.setattr(
        submission_domain, "send_state_mail", lambda s: mails.append(s)
    )

    submission_domain.set_submission_state(
        sub, new_state, person="p1", orga=True, from_pending=True
    )

    assert sub.state == new_state
    assert sub.pending_state is None
    if expect_featured_clear:
        assert sub.is_featured is False
        assert saves == [{"update_fields": ["state", "pending_state", "is_featured"]}]
    else:
        assert saves == [{"update_fields": ["state", "pending_state"]}]
    assert bool(on_commits) is expect_on_commit
    assert bool(invalidated) is expect_on_commit
    assert bool(mails) is expect_mail
    assert bool(logs) is expect_log
    expected_old = None if previous == SubmissionStates.DRAFT else previous
    assert signals[0]["old_state"] == expected_old


def test_set_pending_state_branches(monkeypatch):
    sub, _, saves, _, _ = _make_submission(
        state=SubmissionStates.SUBMITTED, pending_state=None
    )
    slot_calls = []
    monkeypatch.setattr(
        submission_domain, "update_talk_slots", lambda s: slot_calls.append(s)
    )

    with pytest.raises(SubmissionError):
        submission_domain.set_pending_state(sub, SubmissionStates.SUBMITTED)

    # Non-accepted pending state -> no update_talk_slots
    submission_domain.set_pending_state(sub, SubmissionStates.REJECTED)
    assert sub.pending_state == SubmissionStates.REJECTED
    assert slot_calls == []

    # Accepted pending state -> calls update_talk_slots
    submission_domain.set_pending_state(sub, SubmissionStates.ACCEPTED)
    assert sub.pending_state == SubmissionStates.ACCEPTED
    assert slot_calls == [sub]
    assert len(saves) == 2


def test_reorder_speakers_branches(monkeypatch):
    role1 = SimpleNamespace(
        pk=1, position=0, speaker=SimpleNamespace(get_display_name=lambda: "Alice")
    )
    role2 = SimpleNamespace(
        pk=2, position=1, speaker=SimpleNamespace(get_display_name=lambda: "Bob")
    )
    logs = []
    bulk_updates = []
    monkeypatch.setattr(
        submission_domain,
        "SpeakerRole",
        SimpleNamespace(
            objects=SimpleNamespace(
                bulk_update=lambda objs, fields: bulk_updates.append((list(objs), fields))
            )
        ),
    )

    sub = SimpleNamespace(
        speaker_roles=SimpleNamespace(select_related=lambda *a: [role1, role2]),
        log_action=lambda action, **kwargs: logs.append((action, kwargs)),
    )

    with pytest.raises(ValueError, match="Unknown speaker role"):
        submission_domain.reorder_speakers(sub, role_ids=["1", "999"])

    # Same order -> no log
    submission_domain.reorder_speakers(sub, role_ids=["1", "2"])
    assert logs == []
    assert len(bulk_updates) == 1

    # Reordered -> logs action
    submission_domain.reorder_speakers(sub, role_ids=["2", "1"], person="orga", orga=True)
    assert role2.position == 0
    assert role1.position == 1
    assert len(logs) == 1
    assert logs[0][0] == "pretalx.submission.speakers.reorder"


class _TypeQS:
    def __init__(self, pks=(1, 2)):
        self._pks = pks
        self.calls = []

    def filter(self, **kwargs):
        self.calls.append(("filter", kwargs))
        return self

    def exclude(self, **kwargs):
        self.calls.append(("exclude", kwargs))
        return self

    def values_list(self, *args, **kwargs):
        return self._pks

    def exists(self):
        return bool(self._pks)


def test_available_submission_types_for_submitter_locked_instance():
    sub_types = _TypeQS()
    event = SimpleNamespace(
        submission_types=sub_types,
        cfp=SimpleNamespace(is_open=False, deadline=None),
    )
    instance = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        state=SubmissionStates.SUBMITTED,
        submission_type_id=5,
    )

    result, restricted = submission_domain.available_submission_types_for_submitter(
        event, instance=instance
    )

    assert restricted is False
    assert sub_types.calls == [("filter", {"pk": 5})]
    assert result is sub_types


def test_available_submission_types_for_submitter_access_code_branches():
    sub_types = _TypeQS()
    event = SimpleNamespace(
        submission_types=sub_types,
        cfp=SimpleNamespace(is_open=True, deadline=None),
    )

    # Access code with restricted submission_types
    code_with_types = SimpleNamespace(submission_types=_TypeQS(pks=(10, 11)))
    _, restricted = submission_domain.available_submission_types_for_submitter(
        event, access_code=code_with_types
    )
    assert restricted is True
    assert ("filter", {"pk__in": {10, 11}}) in sub_types.calls

    # Access code without restricted submission_types
    sub_types.calls.clear()
    code_empty = SimpleNamespace(submission_types=_TypeQS(pks=()))
    _, restricted = submission_domain.available_submission_types_for_submitter(
        event, access_code=code_empty
    )
    assert restricted is False
    assert ("filter", {"requires_access_code": False}) in sub_types.calls


def test_available_submission_types_for_submitter_deadlines_and_instance(monkeypatch):
    from datetime import datetime, timedelta, timezone

    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(submission_domain, "now", lambda: anchor)

    # Open deadline (None) + instance -> excludes past deadlines, includes instance type
    sub_types = _TypeQS(pks=(3,))
    event = SimpleNamespace(
        submission_types=sub_types,
        cfp=SimpleNamespace(is_open=True, deadline=None),
    )
    instance = SimpleNamespace(
        _state=SimpleNamespace(adding=False),
        state=SubmissionStates.SUBMITTED,
        submission_type_id=9,
    )
    submission_domain.available_submission_types_for_submitter(event, instance=instance)
    assert ("exclude", {"deadline__lt": anchor}) in sub_types.calls
    assert ("filter", {"pk__in": {3, 9}}) in sub_types.calls

    # Past global deadline -> filters deadline__gte=_now
    sub_types_past = _TypeQS(pks=(4,))
    event_past = SimpleNamespace(
        submission_types=sub_types_past,
        cfp=SimpleNamespace(is_open=True, deadline=anchor - timedelta(days=1)),
    )
    submission_domain.available_submission_types_for_submitter(event_past)
    assert ("filter", {"deadline__gte": anchor}) in sub_types_past.calls
