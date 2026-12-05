# U367 (ReviewTable._raw_score) — Bộ test Hộp trắng (C2)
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
    ("value", "expected"),
    (
        (None, None),
        (4.26, Decimal("4.3")),
    ),
)
def test_review_table_raw_score(value, expected):
    table = ReviewTable.__new__(ReviewTable)

    assert table._raw_score(value) == expected
