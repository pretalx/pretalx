"""V2-154 (remap_filters) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): filters
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): **maps
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.common.receivers import remap_filters

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
