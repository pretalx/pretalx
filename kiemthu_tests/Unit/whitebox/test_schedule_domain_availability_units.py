from types import SimpleNamespace

import pytest

from pretalx.schedule.domain import availability as availability_domain

pytestmark = pytest.mark.unit


class _DummyQuery:
    def __init__(self, items):
        self._items = items
        self.filter_kwargs = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        return self

    def with_sorted_speakers(self):
        return self

    def __iter__(self):
        return iter(self._items)


def _speaker(pk):
    return SimpleNamespace(pk=pk)


def _talk(pk, speakers):
    return SimpleNamespace(
        id=pk,
        submission=SimpleNamespace(sorted_speakers=speakers),
    )


def test_merged_speaker_availabilities_empty_talks(monkeypatch):
    avails_query = _DummyQuery([])
    talks_query = _DummyQuery([])
    schedule = SimpleNamespace(
        event=SimpleNamespace(valid_availabilities=avails_query),
        talks=talks_query,
    )

    result = availability_domain.merged_speaker_availabilities(schedule)

    assert result == {}
    assert avails_query.filter_kwargs == {"person__isnull": False}
    assert talks_query.filter_kwargs == {"submission__isnull": False}


def test_merged_speaker_availabilities_handles_zero_one_and_multiple_speakers(
    monkeypatch,
):
    a1 = SimpleNamespace(person_id=1, name="a1")
    a2 = SimpleNamespace(person_id=2, name="a2")
    a3 = SimpleNamespace(person_id=2, name="a3")
    avails_query = _DummyQuery([a1, a2, a3])

    t_none = _talk(10, [_speaker(99)])
    t_one = _talk(11, [_speaker(1), _speaker(99)])
    t_many = _talk(12, [_speaker(1), _speaker(2)])
    talks_query = _DummyQuery([t_none, t_one, t_many])

    schedule = SimpleNamespace(
        event=SimpleNamespace(valid_availabilities=avails_query),
        talks=talks_query,
    )

    monkeypatch.setattr(
        availability_domain.Availability,
        "union",
        staticmethod(lambda items: ["union", *items]),
    )
    monkeypatch.setattr(
        availability_domain.Availability,
        "intersection",
        staticmethod(lambda *sets: ["intersection", *sets]),
    )

    result = availability_domain.merged_speaker_availabilities(schedule)

    assert result == {
        10: [],
        11: ["union", a1],
        12: ["intersection", [a1], [a2, a3]],
    }
