# U364 (SpeakerInformationTable.__init__) — Bộ test Hộp trắng (C2)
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
