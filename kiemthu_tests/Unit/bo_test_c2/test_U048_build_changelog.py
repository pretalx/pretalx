# U048 (build_changelog) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.schedule.domain import changelog


pytestmark = pytest.mark.unit

class _DummySubmissionQuery(list):
    def with_sorted_speakers(self):
        return self


def test_build_changelog_returns_empty_when_no_schedules(monkeypatch):
    monkeypatch.setattr(changelog, "published_schedules", lambda event: [])
    event = SimpleNamespace(slug="conf")

    assert changelog.build_changelog(event) == []


def test_build_changelog_hydrates_schedules_without_limit(monkeypatch):
    s1 = SimpleNamespace(pk=1)
    s2 = SimpleNamespace(pk=2)
    event = SimpleNamespace(slug="conf")

    room1 = SimpleNamespace(pk=10, name="Main")
    sub1 = SimpleNamespace(pk=100, event=None)
    slot1 = SimpleNamespace(pk=1000, schedule_id=1, room_id=10, submission_id=100)

    monkeypatch.setattr(changelog, "published_schedules", lambda ev: [s1, s2])
    monkeypatch.setattr(changelog.TalkSlot.objects, "filter", lambda **kw: [slot1])
    monkeypatch.setattr(changelog.Room.objects, "filter", lambda **kw: [room1])
    monkeypatch.setattr(
        changelog.Submission.all_objects,
        "filter",
        lambda **kw: _DummySubmissionQuery([sub1]),
    )

    result = changelog.build_changelog(event)

    assert result == [s1, s2]
    assert s1.previous_schedule is s2
    assert s2.previous_schedule is None
    assert s1.scheduled_talks == [slot1]
    assert s2.scheduled_talks == []
    assert slot1.room is room1
    assert slot1.submission is sub1
    assert slot1.schedule is s1
    assert sub1.event is event


def test_build_changelog_applies_limit_while_keeping_previous_schedule(monkeypatch):
    s1 = SimpleNamespace(pk=1)
    s2 = SimpleNamespace(pk=2)
    s3 = SimpleNamespace(pk=3)
    event = SimpleNamespace(slug="conf")

    monkeypatch.setattr(changelog, "published_schedules", lambda ev: [s1, s2, s3])
    monkeypatch.setattr(changelog.TalkSlot.objects, "filter", lambda **kw: [])
    monkeypatch.setattr(changelog.Room.objects, "filter", lambda **kw: [])
    monkeypatch.setattr(
        changelog.Submission.all_objects,
        "filter",
        lambda **kw: _DummySubmissionQuery(),
    )

    result = changelog.build_changelog(event, limit=1)

    assert result == [s1]
    assert s1.previous_schedule is s2
    assert s1.scheduled_talks == []
