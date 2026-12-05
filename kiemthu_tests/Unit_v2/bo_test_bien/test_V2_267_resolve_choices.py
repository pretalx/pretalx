# V2-267 (resolve_choices) — Bộ test Biên & Cận biên
import pytest
from pretalx.common.templatetags.history import resolve_choices


pytestmark = pytest.mark.unit


def test_V2_267_BB_06():
    assert resolve_choices({"a": "A"}, []) == ""


def test_V2_267_BB_07():
    assert resolve_choices({"a": "A"}, ["a"]) == "A"


def test_V2_267_BB_08():
    assert resolve_choices({"a": "A", "b": "B"}, ["a", "b"]) == "A, B"
