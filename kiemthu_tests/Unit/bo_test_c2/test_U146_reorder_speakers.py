# U146 (reorder_speakers) — Bộ test Hộp trắng (C2)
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
