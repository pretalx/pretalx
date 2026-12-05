# U362 (SubmitterAccessCodeTable.value_submission_types) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import DragsortTable
from pretalx.orga.tables.cfp import SubmitterAccessCodeTable, TrackTable


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("submission_types", "expected"),
    (
        ([SimpleNamespace(name="Talk"), SimpleNamespace(name="Workshop")], ["Talk", "Workshop"]),
        ([], []),
    ),
)
def test_submitter_access_code_table_value_submission_types(submission_types, expected):
    table = SubmitterAccessCodeTable.__new__(SubmitterAccessCodeTable)
    record = SimpleNamespace(submission_types=SimpleNamespace(all=lambda: submission_types))

    assert table.value_submission_types(record) == expected
