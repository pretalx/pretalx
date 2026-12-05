# U133 (_remap_filter) — Bộ test Phân hoạch
from types import SimpleNamespace as NS
import pytest
from pretalx.common.receivers import _remap_filter, _score_prefix


def _call(param, values, **maps):
    base = {"track_map": {}, "submission_type_map": {}, "tag_map": {}, "question_map": {}, "option_map": {}}
    return _remap_filter(param, values, **{**base, **maps})


@pytest.mark.parametrize('param, values, maps, expected', [('track', [1, 2], {'track_map': {1: NS(pk=11)}}, ('track', ['11'])), ('submission_type', ['4'], {'submission_type_map': {4: NS(pk=40)}}, ('submission_type', ['40'])), ('tags', [7], {'tag_map': {7: NS(pk=70)}}, ('tags', ['70'])), ('question_5', ['7', '9', 'yes'], {'question_map': {5: NS(pk=50)}, 'option_map': {5: {7: NS(pk=70)}}}, ('question_50', ['70', 'yes'])), ('question_5', [1, 'yes'], {'question_map': {5: NS(pk=50)}}, ('question_50', ['1', 'yes'])), ('state', ['accepted'], {}, ('state', ['accepted'])), ('question_5', ['x'], {}, (None, []))], ids=['U133-BB-01', 'U133-BB-02', 'U133-BB-03', 'U133-BB-04', 'U133-BB-05', 'U133-BB-06', 'U133-BB-08'])
def test_remap_filter(param, values, maps, expected):
    assert _call(param, values, **maps) == expected


def test_U133_BB_07():
    qmap = {"question_map": {5: NS(pk=50)}}
    assert [_call("question_abc", ["x"], **qmap), _call("question_", ["x"], **qmap)] == [(None, []), (None, [])]
