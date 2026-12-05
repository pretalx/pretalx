# U175 (build_slot_vevent) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import icalendar
import pytest
from pretalx.schedule.domain import ical


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "overrides",
    (
        {"start": None},
        {"local_end": None},
        {"room": None},
        {"submission": None},
    ),
)
def test_build_slot_vevent_skips_incomplete_slot(overrides):
    slot_data = {
        "start": dt.datetime(2025, 1, 1, 10, 0),
        "local_end": dt.datetime(2025, 1, 1, 11, 0),
        "room": SimpleNamespace(name="Room A"),
        "submission": SimpleNamespace(title="Talk"),
    }
    slot_data.update(overrides)
    slot = SimpleNamespace(**slot_data)
    cal = icalendar.Calendar()

    ical.build_slot_vevent(slot, cal)

    assert len(cal.subcomponents) == 0


def test_build_slot_vevent_uses_defaults_and_adds_event(monkeypatch):
    event = SimpleNamespace(
        slug="conf",
        domain="https://conf.example.org",
        display_settings={"html_export_url": None},
    )
    submission = SimpleNamespace(
        title="Keynote\x00",
        display_speaker_names="Ada Lovelace",
        event=event,
        code="ABC123",
        abstract="Abstract\x07",
        urls=SimpleNamespace(
            public=SimpleNamespace(full=lambda: "https://conf.example.org/talk/ABC123")
        ),
    )
    slot = SimpleNamespace(
        event=event,
        start=dt.datetime(2025, 5, 1, 9, 0, tzinfo=dt.timezone.utc),
        local_start=dt.datetime(2025, 5, 1, 9, 0, tzinfo=dt.timezone.utc),
        local_end=dt.datetime(2025, 5, 1, 10, 0, tzinfo=dt.timezone.utc),
        room=SimpleNamespace(name="Main\x08 Hall"),
        submission=submission,
        id_suffix="-1",
    )
    cal = icalendar.Calendar()
    monkeypatch.setattr(ical, "get_netloc", lambda ev: "conf.example.org")

    ical.build_slot_vevent(slot, cal)

    assert len(cal.subcomponents) == 1
    vevent = cal.subcomponents[0]
    assert str(vevent["summary"]) == "Keynote - Ada Lovelace"
    assert str(vevent["location"]) == "Main Hall"
    assert str(vevent["description"]) == "Abstract"
    assert str(vevent["uid"]) == "pretalx-conf-ABC123-1@conf.example.org"
    assert str(vevent["url"]) == "https://conf.example.org/talk/ABC123"
    assert vevent["dtstamp"].dt is not None


def test_build_slot_vevent_uses_explicit_creation_time_and_netloc():
    event = SimpleNamespace(slug="conf", domain="https://conf.example.org")
    submission = SimpleNamespace(
        title="Talk",
        display_speaker_names="Grace Hopper",
        event=event,
        code="XYZ",
        abstract="Short",
        urls=SimpleNamespace(
            public=SimpleNamespace(full=lambda: "https://conf.example.org/talk/XYZ")
        ),
    )
    slot = SimpleNamespace(
        event=event,
        start=dt.datetime(2025, 5, 1, 11, 0, tzinfo=dt.timezone.utc),
        local_start=dt.datetime(2025, 5, 1, 11, 0, tzinfo=dt.timezone.utc),
        local_end=dt.datetime(2025, 5, 1, 12, 0, tzinfo=dt.timezone.utc),
        room=SimpleNamespace(name="Hall 2"),
        submission=submission,
        id_suffix="",
    )
    cal = icalendar.Calendar()
    created = dt.datetime(2025, 1, 1, 0, 0, tzinfo=dt.timezone.utc)

    ical.build_slot_vevent(slot, cal, creation_time=created, netloc="custom.example")

    vevent = cal.subcomponents[0]
    assert vevent["dtstamp"].dt == created
    assert str(vevent["uid"]) == "pretalx-conf-XYZ@custom.example"
