# U366 (SpeakerTable.render_speaker_type) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import PretalxTable
from pretalx.orga.tables.speaker import SpeakerInformationTable, SpeakerTable


pytestmark = pytest.mark.unit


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
