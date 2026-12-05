"""V2-201 (event_speaker_urls) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `event.speakers` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.agenda.html_export import event_speaker_urls


def _make_speaker(code):
    return SimpleNamespace(
        urls=SimpleNamespace(
            public=f"/event/speaker/{code}/",
            talks_ical=f"/event/speaker/{code}/talks.ics",
        )
    )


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
