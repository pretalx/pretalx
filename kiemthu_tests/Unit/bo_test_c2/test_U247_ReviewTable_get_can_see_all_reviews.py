# U247 (ReviewTable.get_can_see_all_reviews) — Bộ test Hộp trắng (C2)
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
    ("event", "user", "expected"),
    (
        (None, SimpleNamespace(pk=1), False),
        (SimpleNamespace(pk=1), None, False),
        (SimpleNamespace(pk=1), SimpleNamespace(pk=None), False),
        (
            SimpleNamespace(pk=1),
            SimpleNamespace(pk=2, has_perm=lambda perm, ev: True),
            True,
        ),
        (
            SimpleNamespace(pk=1),
            SimpleNamespace(pk=2, has_perm=lambda perm, ev: False),
            False,
        ),
    ),
)
def test_review_table_get_can_see_all_reviews(event, user, expected):
    assert ReviewTable.get_can_see_all_reviews(event, user) is expected
