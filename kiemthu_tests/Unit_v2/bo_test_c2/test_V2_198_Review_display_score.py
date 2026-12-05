from decimal import Decimal
from types import SimpleNamespace

from pretalx.submission.models.review import Review


def test_c2_score_is_none():
    """Phủ nhánh L173->L174 (Đúng)."""
    assert Review.display_score.func(SimpleNamespace(score=None)) == "×"


def test_c2_score_is_integer_value():
    """Phủ nhánh L173->L175 (Sai) và L175->L176 (Đúng)."""
    assert Review.display_score.func(SimpleNamespace(score=Decimal("4.00"))) == "4"


def test_c2_score_is_fractional_value():
    """Phủ nhánh L173->L175 (Sai) và L175->L177 (Sai)."""
    assert Review.display_score.func(SimpleNamespace(score=Decimal("4.25"))) == "4.25"
