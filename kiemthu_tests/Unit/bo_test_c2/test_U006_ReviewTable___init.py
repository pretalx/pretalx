# U006 (ReviewTable.__init__) — Bộ test Hộp trắng (C2)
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


def test_review_table_init_resolves_from_event_and_user(monkeypatch):
    _patch_review_table_init(monkeypatch)
    monkeypatch.setattr(
        submission_tables.Review,
        "objects",
        SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(exists=lambda: True)
        ),
    )
    categories = [SimpleNamespace(pk=10, name="Clarity")]
    event = SimpleNamespace(
        review_settings={"aggregate_method": "median"},
        score_categories=SimpleNamespace(filter=lambda **kw: categories),
        submissions=SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(exists=lambda: True)
        ),
    )
    user = SimpleNamespace(
        pk=5,
        has_perm=lambda perm, ev: perm != "submission.create_review",
    )

    table = ReviewTable(event=event, user=user)

    assert table.aggregate_method == "median"
    assert table.can_see_all_reviews is True
    assert table.is_reviewer is True
    assert table.can_view_speakers is True
    assert table.can_accept_submissions is True
    assert table.independent_categories == categories
    assert table.request_user is user
    assert [name for name, _ in table.extra_columns] == [
        "independent_score_10",
        "actions",
    ]
    assert "mean_score" in table.exclude
    assert "median_score" not in table.exclude
    assert "user_score" not in table.exclude
    assert "speakers" not in table.exclude
    assert "tags" in table.exclude


def test_review_table_init_explicit_flags_and_tags_exclude_branches(monkeypatch):
    _patch_review_table_init(monkeypatch)
    request_user = SimpleNamespace(pk=99)

    table_mean = ReviewTable(
        can_see_all_reviews=True,
        is_reviewer=True,
        can_view_speakers=True,
        can_accept_submissions=False,
        independent_categories=[],
        aggregate_method="mean",
        request_user=request_user,
        for_export=True,
    )
    assert table_mean.request_user is request_user
    assert "median_score" in table_mean.exclude
    assert "tags" not in table_mean.exclude

    table_filterset_set = ReviewTable(
        can_see_all_reviews=False,
        is_reviewer=False,
        can_view_speakers=False,
        can_accept_submissions=False,
        independent_categories=[],
        aggregate_method="mean",
        filterset=SimpleNamespace(is_set=lambda name: True),
    )
    assert "tags" not in table_filterset_set.exclude

    table_tags_already_excluded = ReviewTable(
        can_see_all_reviews=False,
        is_reviewer=False,
        can_view_speakers=False,
        can_accept_submissions=False,
        independent_categories=[],
        aggregate_method="mean",
        exclude=["tags"],
        filterset=SimpleNamespace(is_set=lambda name: False),
    )
    assert table_tags_already_excluded.exclude.count("tags") == 1
