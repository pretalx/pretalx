from decimal import Decimal
from types import SimpleNamespace

import pytest

from pretalx.orga.tables import submission as submission_tables
from pretalx.orga.tables.submission import ReviewTable, SubmissionValuesMixin

pytestmark = pytest.mark.unit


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


@pytest.mark.parametrize(
    ("user", "only_reviewer", "expected_limit"),
    (
        (None, False, False),
        (SimpleNamespace(pk=None), False, False),
        (SimpleNamespace(pk=1, has_perm=lambda perm, ev: True), False, False),
        (
            SimpleNamespace(
                pk=2,
                has_perm=lambda perm, ev: False,
                get_reviewer_tracks=lambda ev: ["Track A"],
            ),
            True,
            True,
        ),
    ),
)
def test_submission_values_mixin_get_filter_options(
    monkeypatch, user, only_reviewer, expected_limit
):
    class _BaseTable:
        @classmethod
        def get_filter_options(cls, event, usr):
            return {"base": True}

    class _DummyTable(SubmissionValuesMixin, _BaseTable):
        pass

    monkeypatch.setattr(
        submission_tables, "is_only_reviewer", lambda usr, ev: only_reviewer
    )
    event = SimpleNamespace(pk=10)

    options = _DummyTable.get_filter_options(event, user)

    assert options["base"] is True
    assert "can_view_speakers" in options
    if expected_limit:
        assert options["limit_tracks"] == ["Track A"]
    else:
        assert "limit_tracks" not in options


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


def test_review_table_init_defaults_without_event_or_user(monkeypatch):
    _patch_review_table_init(monkeypatch)

    table = ReviewTable()

    assert table.aggregate_method == "mean"
    assert table.can_see_all_reviews is False
    assert table.is_reviewer is False
    assert table.can_view_speakers is False
    assert table.can_accept_submissions is False
    assert table.independent_categories == []
    assert table.request_user is None
    assert set(table.exclude) == {"median_score", "mean_score", "user_score", "speakers", "tags"}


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
