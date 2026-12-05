from types import SimpleNamespace

import pytest

from pretalx.agenda.html_export import event_speaker_urls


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
