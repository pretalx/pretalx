# U273 (_score_prefix) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.receivers import _remap_filter, _score_prefix


pytestmark = pytest.mark.unit

def _maps():
    return {
        "track_map": {1: SimpleNamespace(pk=10)},
        "submission_type_map": {2: SimpleNamespace(pk=20)},
        "tag_map": {3: SimpleNamespace(pk=30)},
        "question_map": {4: SimpleNamespace(pk=40)},
        "option_map": {4: {100: SimpleNamespace(pk=400)}},
    }


@pytest.mark.parametrize(
    ("name", "expected"),
    (
        ("score_12", "score_"),
        ("independent_score_7", "independent_score_"),
        ("question_3", None),
        ("other", None),
    ),
)
def test_score_prefix_matches_known_prefixes(name, expected):
    assert _score_prefix(name) == expected
