# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-154` (`remap_filters`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/receivers.py` (dòng 86–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_154_remap_filters.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-154-WB-01 | `START → 1 → 2 → 3 → 2 → 5 → EXIT` | L88→L89 (lặp); L88→L92 (thoát vòng lặp); L90→L88 (Sai) |
| P2 | V2-154-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → EXIT` | L88→L89 (lặp); L88→L92 (thoát vòng lặp); L90→L88 (Sai); L90→L91 (Đúng) |
| P3 | V2-154-WB-03 | `START → 1 → 2 → 5 → EXIT` | L88→L92 (thoát vòng lặp) |
| P4 | V2-154-WB-04 | `START → 1 → 2 → 3 → 4 → 2 → 5 → EXIT` | L88→L89 (lặp); L88→L92 (thoát vòng lặp); L90→L91 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-154-WB-01 | P1 | `test_c2_l90_false_falsy_new_param_and_empty_new_values` | Gọi `test_c2_l90_false_falsy_new_param_and_empty_new_values` | assert receivers.remap_filters({'drop_param': ['1'], 'drop_vals': ['2']}) == {} | L88→L89 (lặp); L88→L92 (thoát vòng lặp); L90→L88 (Sai) | Pass |
| V2-154-WB-02 | P2 | `test_c2_l88_multiple_iterations_mixed` | Gọi `test_c2_l88_multiple_iterations_mixed` | assert receivers.remap_filters({'keep': ['a'], 'skip': ['b']}) == {'kept': ['a_new']} | L88→L89 (lặp); L88→L92 (thoát vòng lặp); L90→L88 (Sai); L90→L91 (Đúng) | Pass |
| V2-154-WB-03 | P3 | `test_c2_l88_zero_iterations` | called = [] | assert receivers.remap_filters({}) == {}; assert called == [] | L88→L92 (thoát vòng lặp) | Pass |
| V2-154-WB-04 | P4 | `test_c2_l90_true_single_iteration` | Gọi `test_c2_l90_true_single_iteration` | assert receivers.remap_filters({'track': ['1']}, track_map={}) == {'new_track': ['42']} | L88→L89 (lặp); L88→L92 (thoát vòng lặp); L90→L91 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_154_remap_filters.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_154_remap_filters.py
from pretalx.common import receivers


def test_c2_l88_zero_iterations(monkeypatch):
    """Nhánh L88->L92 (thoát vòng lặp 0 lần): filters rỗng trả về {}."""
    called = []
    monkeypatch.setattr(
        receivers,
        "_remap_filter",
        lambda param, values, **maps: (called.append(param) or param, values),
    )
    assert receivers.remap_filters({}) == {}
    assert called == []


def test_c2_l90_true_single_iteration(monkeypatch):
    """Nhánh L88->L89 (lặp 1 lần) và L90->L91 (Đúng): new_param và new_values truthy."""
    monkeypatch.setattr(
        receivers,
        "_remap_filter",
        lambda param, values, **maps: (f"new_{param}", ["42"]),
    )
    assert receivers.remap_filters({"track": ["1"]}, track_map={}) == {
        "new_track": ["42"]
    }


def test_c2_l90_false_falsy_new_param_and_empty_new_values(monkeypatch):
    """Nhánh L88->L89 (lặp 2 lần) và L90->L88 (Sai): cả new_param=None và new_values=[]."""
    def fake_remap(param, values, **maps):
        if param == "drop_param":
            return None, ["1"]
        return param, []

    monkeypatch.setattr(receivers, "_remap_filter", fake_remap)
    assert receivers.remap_filters({"drop_param": ["1"], "drop_vals": ["2"]}) == {}


def test_c2_l88_multiple_iterations_mixed(monkeypatch):
    """Nhánh L88->L89 (lặp nhiều lần) phủ đồng thời L90->L91 (Đúng) và L90->L88 (Sai)."""
    def fake_remap(param, values, **maps):
        if param == "keep":
            return "kept", [f"{v}_new" for v in values]
        return None, []

    monkeypatch.setattr(receivers, "_remap_filter", fake_remap)
    assert receivers.remap_filters({"keep": ["a"], "skip": ["b"]}) == {
        "kept": ["a_new"]
    }
```
