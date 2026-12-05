from decimal import Decimal
from types import SimpleNamespace

from pretalx.submission.models.review import Review


def test_V2_198_BB_07_near_boundary_minus_0_01():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("-0.01"))) == "-0.01"


def test_V2_198_BB_08_boundary_zero():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("0.00"))) == "0"


def test_V2_198_BB_09_near_boundary_plus_0_01():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("0.01"))) == "0.01"


def test_V2_198_BB_10_near_boundary_0_99():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("0.99"))) == "0.99"


def test_V2_198_BB_11_boundary_one():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("1.00"))) == "1"


def test_V2_198_BB_12_near_boundary_1_01():
    assert Review.display_score.func(SimpleNamespace(score=Decimal("1.01"))) == "1.01"
