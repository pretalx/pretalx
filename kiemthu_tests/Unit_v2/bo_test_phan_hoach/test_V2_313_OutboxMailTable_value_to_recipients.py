"""V2-313 (OutboxMailTable.value_to_recipients) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `record.to_speakers.all()`, `record.to` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-313 (OutboxMailTable.value_to_recipients) — Bộ test Phân hoạch (Equivalence Partitioning)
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


def test_V2_313_BB_01_speakers_and_to():
    record = _make_record(["Alice", "Bob"], "cc@example.com")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == [
        "Alice",
        "Bob",
        "cc@example.com",
    ]


def test_V2_313_BB_02_speakers_without_to():
    record = _make_record(["Alice"], "")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == ["Alice"]


def test_V2_313_BB_03_only_to():
    record = _make_record([], "only@example.com")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == [
        "only@example.com"
    ]


def test_V2_313_BB_04_neither_speakers_nor_to():
    record = _make_record([], None)
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == []
