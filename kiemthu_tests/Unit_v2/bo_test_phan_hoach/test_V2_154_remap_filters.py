from types import SimpleNamespace

from pretalx.common.receivers import remap_filters


def _empty_maps(**overrides):
    maps = {
        "track_map": {},
        "submission_type_map": {},
        "tag_map": {},
        "question_map": {},
        "option_map": {},
    }
    maps.update(overrides)
    return maps


def test_v2_154_bb_01_empty_filters():
    assert remap_filters({}, **_empty_maps()) == {}


def test_v2_154_bb_02_remapped_entry_included():
    maps = _empty_maps(track_map={1: SimpleNamespace(pk=10)})
    assert remap_filters({"track": ["1"]}, **maps) == {"track": ["10"]}


def test_v2_154_bb_03_empty_remapped_values_dropped():
    assert remap_filters({"track": ["99"]}, **_empty_maps()) == {}


def test_v2_154_bb_04_none_remapped_param_dropped():
    assert remap_filters({"question_5": ["yes"]}, **_empty_maps()) == {}


def test_v2_154_bb_05_mixed_kept_and_dropped_entries():
    maps = _empty_maps(track_map={1: SimpleNamespace(pk=10)})
    result = remap_filters(
        {"track": ["1"], "tags": ["99"], "state": ["accepted"]},
        **maps,
    )
    assert result == {"track": ["10"], "state": ["accepted"]}
