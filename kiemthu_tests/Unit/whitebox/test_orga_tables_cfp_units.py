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


@pytest.mark.parametrize(
    ("attendee_signup", "expected_excluded"),
    (
        (True, []),
        (False, ["attendee_signup_required"]),
    ),
)
def test_track_table_init_attendee_signup_exclude(
    monkeypatch, attendee_signup, expected_excluded
):
    def fake_super_init(self, *args, **kwargs):
        self.event = kwargs["event"]
        self.exclude = ()

    monkeypatch.setattr(DragsortTable, "__init__", fake_super_init)
    event = SimpleNamespace(get_feature_flag=lambda flag: attendee_signup)

    table = TrackTable(event=event)

    assert table.exclude == expected_excluded
