from types import SimpleNamespace as NS

import pytest

from pretalx.common.receivers import _remap_filter, _score_prefix


@pytest.mark.parametrize(
    "name, expected",
    [("score_12", "score_"), ("independent_score_3", "independent_score_"), ("score_", "score_"), ("score", None), ("score_1", "score_")],
    ids=["U273-BB-01", "U273-BB-02", "U273-BB-04", "U273-BB-05", "U273-BB-06"],
)
def test_score_prefix(name, expected):
    assert _score_prefix(name) == expected


def test_U273_BB_03():
    assert [_score_prefix("Score_1"), _score_prefix("")] == [None, None]


def _call(param, values, **maps):
    base = {"track_map": {}, "submission_type_map": {}, "tag_map": {}, "question_map": {}, "option_map": {}}
    return _remap_filter(param, values, **{**base, **maps})


@pytest.mark.parametrize(
    "param, values, maps, expected",
    [
        ("track", [1, 2], {"track_map": {1: NS(pk=11)}}, ("track", ["11"])),
        ("submission_type", ["4"], {"submission_type_map": {4: NS(pk=40)}}, ("submission_type", ["40"])),
        ("tags", [7], {"tag_map": {7: NS(pk=70)}}, ("tags", ["70"])),
        (
            "question_5",
            ["7", "9", "yes"],
            {"question_map": {5: NS(pk=50)}, "option_map": {5: {7: NS(pk=70)}}},
            ("question_50", ["70", "yes"]),
        ),
        ("question_5", [1, "yes"], {"question_map": {5: NS(pk=50)}}, ("question_50", ["1", "yes"])),
        ("state", ["accepted"], {}, ("state", ["accepted"])),
        ("question_5", ["x"], {}, (None, [])),
        ("track", [], {}, ("track", [])),
        ("track", [1], {"track_map": {1: NS(pk=11)}}, ("track", ["11"])),
    ],
    ids=["U133-BB-01", "U133-BB-02", "U133-BB-03", "U133-BB-04", "U133-BB-05", "U133-BB-06", "U133-BB-08", "U133-BB-09", "U133-BB-10"],
)
def test_remap_filter(param, values, maps, expected):
    assert _call(param, values, **maps) == expected


def test_U133_BB_07():
    qmap = {"question_map": {5: NS(pk=50)}}
    assert [_call("question_abc", ["x"], **qmap), _call("question_", ["x"], **qmap)] == [(None, []), (None, [])]
