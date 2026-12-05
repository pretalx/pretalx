# U361 (SubmitterAccessCodeTable.render_maximum_uses) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import DragsortTable
from pretalx.orga.tables.cfp import SubmitterAccessCodeTable, TrackTable


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("maximum_uses", "expected"),
    (
        (5, 5),
        (0, "∞"),
        (None, "∞"),
    ),
)
def test_submitter_access_code_table_render_maximum_uses(maximum_uses, expected):
    table = SubmitterAccessCodeTable.__new__(SubmitterAccessCodeTable)
    record = SimpleNamespace(maximum_uses=maximum_uses)

    assert table.render_maximum_uses(record) == expected
