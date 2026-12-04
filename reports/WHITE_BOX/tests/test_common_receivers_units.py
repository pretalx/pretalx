from types import SimpleNamespace

import pytest

from pretalx.common.receivers import _remap_filter, _score_prefix

pytestmark = pytest.mark.unit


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


def _maps():
    return {
        "track_map": {1: SimpleNamespace(pk=10)},
        "submission_type_map": {2: SimpleNamespace(pk=20)},
        "tag_map": {3: SimpleNamespace(pk=30)},
        "question_map": {4: SimpleNamespace(pk=40)},
        "option_map": {4: {100: SimpleNamespace(pk=400)}},
    }


@pytest.mark.parametrize(
    ("param", "values", "expected"),
    (
        ("track", [1, "bad", 99], ("track", ["10"])),
        ("submission_type", [2], ("submission_type", ["20"])),
        ("tags", [3], ("tags", ["30"])),
        ("question_999", ["1"], (None, [])),
        ("question_4", ["100", "text-val", "999"], ("question_40", ["400", "text-val"])),
        ("state", ["accepted", "confirmed"], ("state", ["accepted", "confirmed"])),
    ),
)
def test_remap_filter_handles_all_filter_types(param, values, expected):
    assert _remap_filter(param, values, **_maps()) == expected


def test_remap_filter_question_without_options_returns_raw_values():
    maps = _maps()
    maps["option_map"] = {}

    assert _remap_filter("question_4", [100, "abc"], **maps) == (
        "question_40",
        ["100", "abc"],
    )
