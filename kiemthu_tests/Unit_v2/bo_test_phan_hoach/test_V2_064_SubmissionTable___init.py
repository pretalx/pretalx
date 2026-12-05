"""V2-064 (SubmissionTable.__init__) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: can_view_speakers, self.has_update_permission, self.event & attendee_signup flag (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-064 (SubmissionTable.__init__) — Bộ test Phân hoạch (Equivalence Partitioning)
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
    initial_exclude=(),
):
    def fake_super_init(self, *args, **kwargs):
        self.exclude = tuple(initial_exclude)
        self.has_update_permission = has_update_permission
        self.event = event
        self.has_event_permission = lambda perm: has_speaker_perm

    monkeypatch.setattr(
        SubmissionTable.__bases__[0], "__init__", fake_super_init, raising=False
    )
    return SubmissionTable(can_view_speakers=can_view_speakers)


def _event_with_signup(enabled: bool):
    return SimpleNamespace(get_feature_flag=lambda name: enabled if name == "attendee_signup" else False)


def test_v2_064_bb_01_all_permissions_and_signup_enabled(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=True,
        has_update_permission=True,
        event=_event_with_signup(True),
    )
    assert table.can_view_speakers is True
    assert table.exclude == []


def test_v2_064_bb_02_cannot_view_speakers(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=False,
        has_update_permission=True,
        event=_event_with_signup(True),
    )
    assert table.can_view_speakers is False
    assert table.exclude == ["speakers", "speaker_ids", "speaker_emails"]


def test_v2_064_bb_03_no_update_permission(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=True,
        has_update_permission=False,
        event=_event_with_signup(True),
    )
    assert table.exclude == [
        "is_featured",
        "actions",
        "internal_notes",
        "speaker_emails",
    ]


def test_v2_064_bb_04_none_can_view_speakers_and_signup_disabled(monkeypatch):
    table = _make_table(
        monkeypatch,
        can_view_speakers=None,
        has_speaker_perm=True,
        has_update_permission=True,
        event=_event_with_signup(False),
        initial_exclude=("base",),
    )
    assert table.can_view_speakers is True
    assert table.exclude == ["base", "requires_signup", "attendee_signup_count"]


def test_v2_064_bb_05_no_permissions_and_no_event(monkeypatch):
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
