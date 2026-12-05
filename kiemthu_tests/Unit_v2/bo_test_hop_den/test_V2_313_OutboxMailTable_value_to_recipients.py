"""V2-313 (OutboxMailTable.value_to_recipients) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): record.to_speakers.all(), record.to
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.orga.tables.mail import OutboxMailTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
