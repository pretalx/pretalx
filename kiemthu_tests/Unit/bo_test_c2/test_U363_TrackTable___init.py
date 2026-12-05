# U363 (TrackTable.__init__) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables import DragsortTable
from pretalx.orga.tables.cfp import SubmitterAccessCodeTable, TrackTable


pytestmark = pytest.mark.unit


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
