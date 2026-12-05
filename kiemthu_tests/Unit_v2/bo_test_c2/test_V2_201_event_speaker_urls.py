from types import SimpleNamespace

from pretalx.agenda.html_export import event_speaker_urls


def _make_speaker(code):
    return SimpleNamespace(
        urls=SimpleNamespace(
            public=f"/event/speaker/{code}/",
            talks_ical=f"/event/speaker/{code}/talks.ics",
        )
    )


def test_c2_loop_zero_iterations():
    """Phủ nhánh L94->thoát hàm (0 lần lặp)."""
    event = SimpleNamespace(speakers=[])
    assert list(event_speaker_urls(event)) == []


def test_c2_loop_one_iteration():
    """Phủ nhánh L94->L95 (lặp 1 lần) và L94->thoát hàm."""
    event = SimpleNamespace(speakers=[_make_speaker("1")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/1/",
        "/event/speaker/1/talks.ics",
    ]


def test_c2_loop_two_iterations():
    """Phủ nhánh L94->L95 (lặp 2 lần) và L94->thoát hàm."""
    event = SimpleNamespace(speakers=[_make_speaker("1"), _make_speaker("2")])
    assert list(event_speaker_urls(event)) == [
        "/event/speaker/1/",
        "/event/speaker/1/talks.ics",
        "/event/speaker/2/",
        "/event/speaker/2/talks.ics",
    ]
