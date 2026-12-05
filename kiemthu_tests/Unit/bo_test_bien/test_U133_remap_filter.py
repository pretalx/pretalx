# U133 (_remap_filter) — Bộ test Biên & Cận biên


from types import SimpleNamespace as NS


import pytest


from pretalx.common.receivers import _remap_filter, _score_prefix


def _call(param, values, **maps):
    base = {"track_map": {}, "submission_type_map": {}, "tag_map": {}, "question_map": {}, "option_map": {}}
    return _remap_filter(param, values, **{**base, **maps})


@pytest.mark.parametrize('param, values, maps, expected', [('track', [], {}, ('track', [])), ('track', [1], {'track_map': {1: NS(pk=11)}}, ('track', ['11']))], ids=['U133-BB-09', 'U133-BB-10'])
def test_remap_filter(param, values, maps, expected):
    assert _call(param, values, **maps) == expected
