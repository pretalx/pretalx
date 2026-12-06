# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-132` (`PretalxSerializer.get_with_fallback`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 117–126)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_132_PretalxSerializer_get_with_fallback.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-132-WB-01 | `START → 1 → 2 → EXIT` | L123→L124 (Đúng) |
| P2 | V2-132-WB-02 | `START → 1 → 3 → 4 → EXIT` | L123→L125 (Sai); L125→L126 (Đúng) |
| P3 | V2-132-WB-03 | `START → 1 → 3 → EXIT` | L123→L125 (Sai); L125→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-132-WB-01 | P1 | `test_V2_132_C2_branch_L123_true` | s = SimpleNamespace(instance=SimpleNamespace(name='old')) | assert PretalxSerializer.get_with_fallback(s, {'name': 'new'}, 'name') == 'new' | L123→L124 (Đúng) | Pass |
| V2-132-WB-02 | P2 | `test_V2_132_C2_branch_L123_false_L125_true` | s = SimpleNamespace(instance=SimpleNamespace(name='old')) | assert PretalxSerializer.get_with_fallback(s, {}, 'name') == 'old' | L123→L125 (Sai); L125→L126 (Đúng) | Pass |
| V2-132-WB-03 | P3 | `test_V2_132_C2_branch_L123_false_L125_false` | s = SimpleNamespace(instance=None) | assert PretalxSerializer.get_with_fallback(s, {}, 'name') is None | L123→L125 (Sai); L125→thoát hàm (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_132_PretalxSerializer_get_with_fallback.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_132_PretalxSerializer_get_with_fallback.py
from types import SimpleNamespace

from pretalx.api.serializers.mixins import PretalxSerializer


def test_V2_132_C2_branch_L123_true():
    """Phủ nhánh L123->L124 (if key in data: Đúng)."""
    s = SimpleNamespace(instance=SimpleNamespace(name="old"))
    assert PretalxSerializer.get_with_fallback(s, {"name": "new"}, "name") == "new"


def test_V2_132_C2_branch_L123_false_L125_true():
    """Phủ nhánh L123->L125 (Sai) và L125->L126 (if self.instance: Đúng)."""
    s = SimpleNamespace(instance=SimpleNamespace(name="old"))
    assert PretalxSerializer.get_with_fallback(s, {}, "name") == "old"


def test_V2_132_C2_branch_L123_false_L125_false():
    """Phủ nhánh L123->L125 (Sai) và L125->thoát hàm (if self.instance: Sai)."""
    s = SimpleNamespace(instance=None)
    assert PretalxSerializer.get_with_fallback(s, {}, "name") is None
```
