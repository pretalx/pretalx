# U365 (SpeakerTable.value_has_arrived) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import PretalxTable
from pretalx.orga.tables.speaker import SpeakerInformationTable, SpeakerTable


pytestmark = pytest.mark.unit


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
