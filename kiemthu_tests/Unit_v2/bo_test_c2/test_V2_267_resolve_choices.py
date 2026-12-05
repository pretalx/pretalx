# V2-267 (resolve_choices) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.common.templatetags.history import resolve_choices


pytestmark = pytest.mark.unit


def test_V2_267_c2_sequence_branch():
    choices = {"a": "Alpha", "b": "Beta"}
    assert resolve_choices(choices, []) == ""
    assert resolve_choices(choices, ["a"]) == "Alpha"
    assert resolve_choices(choices, ("a", "missing", "b")) == "Alpha, missing, Beta"


def test_V2_267_c2_scalar_branch():
    choices = {"a": "Alpha"}
    assert resolve_choices(choices, "a") == "Alpha"
    assert resolve_choices(choices, "z") == "z"
