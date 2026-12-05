# U036 (ReviewTable._load_all_scores) — Bộ test Hộp trắng (C2)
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


def test_review_table_load_all_scores_empty_rows():
    table = ReviewTable.__new__(ReviewTable)
    table.rows = []

    table._load_all_scores()

    assert table._scores_cache == {}


@pytest.mark.parametrize(
    ("aggregate_method", "expected_score"),
    (
        ("mean", 3.0),
        ("median", 2.0),
    ),
)
def test_review_table_load_all_scores_can_see_all_reviews(
    monkeypatch, aggregate_method, expected_score
):
    table = ReviewTable.__new__(ReviewTable)
    table.rows = [SimpleNamespace(record=SimpleNamespace(pk=1))]
    table.independent_categories = [SimpleNamespace(pk=10)]
    table.can_see_all_reviews = True
    table.aggregate_method = aggregate_method

    reviews = [
        SimpleNamespace(
            submission_id=1,
            scores=SimpleNamespace(
                all=lambda: [
                    SimpleNamespace(category_id=10, value=1),
                    SimpleNamespace(category_id=99, value=100),
                ]
            ),
        ),
        SimpleNamespace(
            submission_id=1,
            scores=SimpleNamespace(
                all=lambda: [SimpleNamespace(category_id=10, value=2)]
            ),
        ),
        SimpleNamespace(
            submission_id=1,
            scores=SimpleNamespace(
                all=lambda: [SimpleNamespace(category_id=10, value=6)]
            ),
        ),
    ]
    monkeypatch.setattr(
        submission_tables.Review,
        "objects",
        SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(
                prefetch_related=lambda *a: reviews
            )
        ),
    )

    table._load_all_scores()

    assert table._scores_cache == {1: {10: expected_score}}


def test_review_table_load_all_scores_only_own_reviews(monkeypatch):
    table = ReviewTable.__new__(ReviewTable)
    table.rows = [SimpleNamespace(record=SimpleNamespace(pk=1))]
    table.independent_categories = [SimpleNamespace(pk=10)]
    table.can_see_all_reviews = False
    table.request_user = SimpleNamespace(pk=5)

    reviews = [
        SimpleNamespace(
            submission_id=1,
            user_id=5,
            scores=SimpleNamespace(
                all=lambda: [
                    SimpleNamespace(category_id=10, value=4),
                    SimpleNamespace(category_id=99, value=8),
                ]
            ),
        ),
        SimpleNamespace(
            submission_id=1,
            user_id=6,
            scores=SimpleNamespace(
                all=lambda: [SimpleNamespace(category_id=10, value=1)]
            ),
        ),
    ]
    monkeypatch.setattr(
        submission_tables.Review,
        "objects",
        SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(
                prefetch_related=lambda *a: reviews
            )
        ),
    )

    table._load_all_scores()

    assert table._scores_cache == {1: {10: 4}}
