"""V2-313 (OutboxMailTable.value_to_recipients) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `record.to_speakers.all()`, `record.to` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-313 (OutboxMailTable.value_to_recipients) — Bộ test Giá trị biên & Cận biên (BVA)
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


def test_V2_313_BB_05_boundary_zero_speakers_empty_to():
    record = _make_record([], "")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == []


def test_V2_313_BB_06_near_boundary_one_speaker_empty_to():
    record = _make_record(["Alice"], "")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == ["Alice"]


def test_V2_313_BB_07_near_boundary_zero_speakers_one_char_to():
    record = _make_record([], "a")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == ["a"]


def test_V2_313_BB_08_near_boundary_two_speakers_one_char_to():
    record = _make_record(["Alice", "Bob"], "a")
    assert OutboxMailTable.value_to_recipients(SimpleNamespace(), record) == [
        "Alice",
        "Bob",
        "a",
    ]
