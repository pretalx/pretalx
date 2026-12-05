# U273 (_score_prefix) — Bộ test Biên & Cận biên


from types import SimpleNamespace as NS


import pytest


from pretalx.common.receivers import _remap_filter, _score_prefix


def _call(param, values, **maps):
    base = {"track_map": {}, "submission_type_map": {}, "tag_map": {}, "question_map": {}, "option_map": {}}
    return _remap_filter(param, values, **{**base, **maps})


@pytest.mark.parametrize('name, expected', [('score_', 'score_'), ('score', None), ('score_1', 'score_')], ids=['U273-BB-04', 'U273-BB-05', 'U273-BB-06'])
def test_score_prefix(name, expected):
    assert _score_prefix(name) == expected
