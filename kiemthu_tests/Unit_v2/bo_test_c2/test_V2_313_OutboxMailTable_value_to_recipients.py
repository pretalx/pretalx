# V2-313 (OutboxMailTable.value_to_recipients) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.orga.tables.mail import OutboxMailTable

pytestmark = pytest.mark.unit


def _make_record(speaker_names, to):
    speakers = [
        SimpleNamespace(get_display_name=lambda n=name: n) for name in speaker_names
    ]
    return SimpleNamespace(
        to_speakers=SimpleNamespace(all=lambda: speakers),
        to=to,
    )


def test_V2_313_C2_branch_L173_true_has_to():
    """Phủ nhánh L173->L174 (Đúng): record.to không rỗng."""
    record = _make_record(["Alice"], "extra@example.com")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == [
        "Alice",
        "extra@example.com",
    ]


def test_V2_313_C2_branch_L173_false_empty_to():
    """Phủ nhánh L173->L175 (Sai): record.to rỗng."""
    record = _make_record(["Alice", "Bob"], "")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == [
        "Alice",
        "Bob",
    ]
