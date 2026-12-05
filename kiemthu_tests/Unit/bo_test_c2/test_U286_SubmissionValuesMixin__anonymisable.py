# U286 (SubmissionValuesMixin._anonymisable) — Bộ test Hộp trắng (C2)
from decimal import Decimal
from types import SimpleNamespace
import pytest
from pretalx.orga.tables import submission as submission_tables
from pretalx.orga.tables.submission import ReviewTable, SubmissionValuesMixin


pytestmark = pytest.mark.unit

def _patch_review_table_init(monkeypatch):
    def fake_super_init(self, *args, **kwargs):
        self.exclude = list(kwargs.get("exclude", []))
        self.for_export = kwargs.get("for_export", False)
        self.filterset = kwargs.get("filterset", None)
        self.extra_columns = kwargs.get("extra_columns", [])

    monkeypatch.setattr(SubmissionValuesMixin, "__init__", fake_super_init)
    monkeypatch.setattr(
        submission_tables, "render_to_string", lambda template, ctx: "<th>Actions</th>"
    )


@pytest.mark.parametrize(
    ("can_view_speakers", "is_anonymised", "expected"),
    (
        (True, True, "raw-title"),
        (False, False, "raw-title"),
        (False, True, "anon-title"),
    ),
)
def test_submission_values_mixin_anonymisable(
    can_view_speakers, is_anonymised, expected
):
    table = SubmissionValuesMixin.__new__(SubmissionValuesMixin)
    table.can_view_speakers = can_view_speakers
    record = SimpleNamespace(
        is_anonymised=is_anonymised,
        title="raw-title",
        get_anonymised=lambda attr: f"anon-{attr}",
    )

    assert table._anonymisable(record, "title") == expected
