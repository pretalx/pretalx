"""V2-201 (event_speaker_urls) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.speakers
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.agenda.html_export import event_speaker_urls

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_speaker(code):
    return SimpleNamespace(
        urls=SimpleNamespace(
            public=f"/event/speaker/{code}/",
            talks_ical=f"/event/speaker/{code}/talks.ics",
        )
    )

def test_V2_201_BB_01_empty_speakers():
    event = SimpleNamespace(speakers=[])
    assert list(event_speaker_urls(event)) == []

def test_V2_201_BB_02_multiple_speakers():
    event = SimpleNamespace(speakers=[_make_speaker("A"), _make_speaker("B")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/A/",
        "/event/speaker/A/talks.ics",
        "/event/speaker/B/",
        "/event/speaker/B/talks.ics",
    ]

def test_V2_201_BB_03_non_iterable_speakers_raises():
    event = SimpleNamespace(speakers=None)
    with pytest.raises(TypeError):
        list(event_speaker_urls(event))

def test_V2_201_BB_04_speaker_missing_urls_raises():
    event = SimpleNamespace(speakers=[SimpleNamespace()])
    with pytest.raises(AttributeError):
        list(event_speaker_urls(event))

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_201_BB_05_boundary_zero_speakers():
    event = SimpleNamespace(speakers=[])
    assert list(event_speaker_urls(event)) == []

def test_V2_201_BB_06_near_boundary_one_speaker():
    event = SimpleNamespace(speakers=[_make_speaker("S1")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/S1/",
        "/event/speaker/S1/talks.ics",
    ]

def test_V2_201_BB_07_near_boundary_two_speakers():
    event = SimpleNamespace(speakers=[_make_speaker("S1"), _make_speaker("S2")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/S1/",
        "/event/speaker/S1/talks.ics",
        "/event/speaker/S2/",
        "/event/speaker/S2/talks.ics",
    ]
