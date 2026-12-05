"""V2-154 (remap_filters) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `filters` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace

from pretalx.common.receivers import remap_filters


def _maps(**overrides):
    maps = {
        "track_map": {},
        "submission_type_map": {},
        "tag_map": {},
        "question_map": {},
        "option_map": {},
    }
    maps.update(overrides)
    return maps


def test_v2_154_bb_06_boundary_zero_items():
    assert remap_filters({}, **_maps()) == {}


def test_v2_154_bb_07_boundary_one_item():
    maps = _maps(track_map={1: SimpleNamespace(pk=10)})
    assert remap_filters({"track": ["1"]}, **maps) == {"track": ["10"]}


def test_v2_154_bb_08_boundary_two_items():
    maps = _maps(
        track_map={1: SimpleNamespace(pk=10)},
        tag_map={2: SimpleNamespace(pk=20)},
    )
    assert remap_filters({"track": ["1"], "tags": ["2"]}, **maps) == {
        "track": ["10"],
        "tags": ["20"],
    }
