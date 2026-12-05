# U066 (create_submission) — Bộ test Hộp trắng (C2)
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
