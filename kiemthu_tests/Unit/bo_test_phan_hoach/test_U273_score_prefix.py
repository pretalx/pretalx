# U273 (_score_prefix) — Bộ test Phân hoạch
from types import SimpleNamespace as NS
import pytest
from pretalx.common.receivers import _remap_filter, _score_prefix


def _call(param, values, **maps):
    base = {"track_map": {}, "submission_type_map": {}, "tag_map": {}, "question_map": {}, "option_map": {}}
    return _remap_filter(param, values, **{**base, **maps})


@pytest.mark.parametrize('name, expected', [('score_12', 'score_'), ('independent_score_3', 'independent_score_')], ids=['U273-BB-01', 'U273-BB-02'])
def test_score_prefix(name, expected):
    assert _score_prefix(name) == expected


def test_U273_BB_03():
    assert [_score_prefix("Score_1"), _score_prefix("")] == [None, None]
