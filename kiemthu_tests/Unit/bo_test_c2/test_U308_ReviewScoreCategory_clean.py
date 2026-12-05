# U308 (ReviewScoreCategory.clean) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.submission.models import review as review_module
from pretalx.submission.models.review import ReviewScoreCategory


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("is_independent", "adding", "expected_calls"),
    (
        (False, False, 0),
        (True, True, 0),
        (True, False, 1),
    ),
)
def test_review_score_category_clean_branches(
    monkeypatch, is_independent, adding, expected_calls
):
    calls = []
    monkeypatch.setattr(
        review_module,
        "validate_non_independent_category_remains",
        lambda category: calls.append(category),
    )
    category = ReviewScoreCategory(is_independent=is_independent)
    category._state.adding = adding

    category.clean()

    assert len(calls) == expected_calls
    if expected_calls:
        assert calls[0] is category
