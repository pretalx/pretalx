# V2-064 (SubmissionTable.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.orga.tables.submission import SubmissionTable

pytestmark = pytest.mark.unit


def _make_table(
    monkeypatch,
    *,
    can_view_speakers=None,
    has_speaker_perm=True,
    has_update_permission=True,
    event=None,
):
    def fake_super_init(self, *args, **kwargs):
        self.exclude = ()
        self.has_update_permission = has_update_permission
        self.event = event
        self.has_event_permission = lambda perm: has_speaker_perm

    monkeypatch.setattr(
        SubmissionTable.__bases__[0], "__init__", fake_super_init, raising=False
    )
    return SubmissionTable(can_view_speakers=can_view_speakers)


def test_c2_all_false_branches(monkeypatch):
    # L352->L356 (F), L359->L361 (F), L361->L363 (F), L363->L365 (F), L365->exit (F)
    event = SimpleNamespace(get_feature_flag=lambda name: True)
    table = _make_table(
        monkeypatch,
        can_view_speakers=True,
        has_update_permission=True,
        event=event,
    )
    assert table.can_view_speakers is True
    assert table.exclude == []


def test_c2_all_true_branches(monkeypatch):
    # L352->L353 (T), L359->L360 (T), L361->L362 (T), L363->L364 (T), L365->L366 (T)
    table = _make_table(
        monkeypatch,
        can_view_speakers=None,
        has_speaker_perm=False,
        has_update_permission=False,
        event=None,
    )
    assert table.can_view_speakers is False
    assert table.exclude == [
        "speakers",
        "speaker_ids",
        "is_featured",
        "actions",
        "internal_notes",
        "speaker_emails",
        "requires_signup",
        "attendee_signup_count",
    ]
