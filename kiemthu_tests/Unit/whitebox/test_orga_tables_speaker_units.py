from types import SimpleNamespace

import pytest

from pretalx.common.tables import PretalxTable
from pretalx.orga.tables.speaker import SpeakerInformationTable, SpeakerTable

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("has_active_tracks", "expected_excluded"),
    (
        (True, []),
        (False, ["limit_tracks"]),
    ),
)
def test_speaker_information_table_init_limit_tracks_exclude(
    monkeypatch, has_active_tracks, expected_excluded
):
    def fake_super_init(self, *args, **kwargs):
        self.event = kwargs["event"]
        self.exclude = ()

    monkeypatch.setattr(PretalxTable, "__init__", fake_super_init)
    event = SimpleNamespace(has_active_tracks=has_active_tracks)

    table = SpeakerInformationTable(event=event)

    assert table.exclude == expected_excluded


@pytest.mark.parametrize(
    ("accepted_submission_count", "has_arrived", "expected"),
    (
        (0, True, None),
        (2, True, True),
        (1, False, False),
    ),
)
def test_speaker_table_value_has_arrived(
    accepted_submission_count, has_arrived, expected
):
    table = SpeakerTable.__new__(SpeakerTable)
    record = SimpleNamespace(
        accepted_submission_count=accepted_submission_count,
        has_arrived=has_arrived,
    )

    assert table.value_has_arrived(record) is expected


@pytest.mark.parametrize(
    ("is_managed", "expected"),
    (
        (True, "Managed"),
        (False, "Self-managed"),
    ),
)
def test_speaker_table_render_speaker_type(is_managed, expected):
    table = SpeakerTable.__new__(SpeakerTable)
    record = SimpleNamespace(is_managed=is_managed)

    assert str(table.render_speaker_type(record)) == expected
